"""Parameter scans hydrochlorothiazide."""

from typing import Any, ClassVar, Literal, TypedDict, override

import numpy as np
import pandas as pd
from sbmlsim import Q
from sbmlsim.engine import import_core
from sbmlsim.plot.chart import Chart, ChartAxis, ChartPlot
from sbmlsim.result import ScanResult
from sbmlsim.result.scan import (
    point_band,
    point_timecourse,
    scan_dimensions,
    start_values,
)
from sbmlsim.simulation import (
    Dimension,
    Scan,
    Simulation,
)
from sbmlsim.units import Quantity

from pkdb_models.models.hctz import MODEL
from pkdb_models.models.hctz.experiments.base_experiment import (
    HCTZSimulationExperiment,
)
from pkdb_models.models.hctz.hctz_pk import summarize


def visible_part(name: str, lightest: float = 0.25) -> tuple[float, float]:
    """Get the part of a colormap without its lightest part.

    The light end of a sequential colormap is almost white, a curve of the
    point of the scan at that end (the renal function 2, the dose of 1 mg)
    does not show on the white axes.

    Args:
        name: the name of the colormap, a colour scale of sbmlsim-core.
        lightest: the fraction of the colormap left out at its light end.

    Returns:
        The start and the end of the visible part, from 0 to 1.
    """
    ends = import_core().color_scale(name, 0.0, 1.0, [0.0, 1.0])
    low, high = (sum(int(c[k : k + 2], 16) for k in (1, 3, 5)) for c in ends)
    return (lightest, 1.0) if low > high else (0.0, 1.0 - lightest)


class ScanSpec(TypedDict):
    """Definition of a single parameter scan."""

    parameter: str
    default: float
    range: np.ndarray
    scale: Literal["linear", "log"]
    colormap: str
    units: str
    label: str


class HCTZParameterScan(HCTZSimulationExperiment):
    """Scan the effect of parameters on pharmacokinetics.

    In a run over the draws of the fitted parameters (`run_simulation
    pkdb_models.models.hctz --uncertainty`) every point of a scan is simulated
    for every draw; the figures draw the median of the draws with the band of
    their quantiles, the timecourses per point of the scan and the
    pharmacokinetic and pharmacodynamic parameters over the scanned parameter.
    """

    font: ClassVar[dict[str, Any]] = {"weight": "bold", "size": 20}
    tick_font_size = 17

    # the renal scan down to 0.1 eliminates within the horizon: the terminal
    # half-life at renal function 0.1 is 98 hr (20 hr at 1), at 240 hr 12 % of
    # the dose is still in the body and 17 % of the AUC extrapolated, at 720 hr
    # 0.4 % and 0.6 %
    tend = 720
    #: the end of the timecourses of the figures [hr]: the scan is simulated
    #: to `tend` for the pharmacokinetic parameters, the figures show the
    #: initial phase, 6 days with a tick per day
    tend_plot = 144
    #: the output times of a run over the draws [hr], a grid which the draws
    #: share for their bands: every 0.02 hr in the first day (absorption and
    #: maximum), every 0.5 hr after it. A grid of 15000 steps over 720 hr for
    #: every draw of every point would need about 30 GB. The AUC and Cmax of the two grids differ by less than 0.01 %, the
    #: half-life by less than 1 % (the NCA chooses other points of the
    #: terminal phase), see test_hctz
    times_uncertainty: ClassVar[tuple[float, ...]] = tuple(
        np.unique(
            np.concatenate([np.linspace(0, 24, 1201), np.linspace(24, 720, 1393)])
        ).tolist()
    )
    #: the variables of the figures and of the pharmacokinetic parameters
    selections = (
        "time",
        "Carm_hctz",
        "Aurine_hctz",
        "Afeces_hctz",
        "FLUID__NA_EXCRETION",
        "FLUID__CL_EXCRETION",
        "FLUID__diuresis",
        "FLUID__ECF",
        "FLUID__bp_systolic",
        "FLUID__bp_diastolic",
        "PODOSE_hctz",
        "f_renal_function",
        "CP_severity",
        "HF_severity",
    )
    #: the oral doses of the scans [mg]: a placebo and 25 mg
    doses_hctz: ClassVar[dict[str, int]] = {"placebo": 0, "hctz25": 25}
    #: the blood pressures, whose effect is the change against the matched
    #: placebo: the pressure without HCTZ is that of the drug-free steady state
    #: of the condition (`equilibrated_all`), higher in impaired renal function
    #: (135 mmHg at the severe renal impairment), the effect of HCTZ is the
    #: change from it
    bp_effects: ClassVar[tuple[str, ...]] = (
        "FLUID__bp_systolic",
        "FLUID__bp_diastolic",
    )

    num_points = 10
    #: the opacity of the bands of the draws of the fitted parameters
    band_alpha = 0.15
    scan_map: ClassVar[dict[str, ScanSpec]] = {
        "renal_scan": {
            "parameter": "f_renal_function",
            # "range": np.linspace(0.1, 1.9, num=num_points),
            "default": 1.0,
            # 0.1 to 2 of the supported renal function 0.05 to 2
            # (`renal_function_range`), a GFR of 12.5 to 250 ml/min of the
            # reference individual; at 2 the GFR is 0.19 of the renal blood
            # flow (0.33 of the renal plasma flow with a hematocrit of 0.43)
            "range": np.sort(
                np.append(np.logspace(-1, np.log10(2), num=num_points), [1.0])
            ),
            "scale": "log",
            "colormap": "greens_r",
            "units": "dimensionless",
            "label": "renal function [-]",
        },
        # HCTZ has no hepatic clearance: the Child-Pugh classes change the
        # physiology (the shunts, the blood flows, the GFR), and the exposure
        # changes only through the kidney
        "hepatic_scan": {
            "parameter": "CP_severity",
            "default": 0.0,
            # healthy and the Child-Pugh classes A, B, C (1, 2, 3), 10 points
            # as the old scan of f_cirrhosis
            "range": np.linspace(0, 3, 10),
            "scale": "linear",
            "colormap": "blues",
            "units": "dimensionless",
            "label": "Child-Pugh severity [-]",
        },
        "cardiac_scan": {
            "parameter": "HF_severity",
            "default": 0.0,
            # healthy and the NYHA classes I to IV (1 to 4), 13 points, no
            # coarser than the 11 of the old scan of f_cardiac_function
            "range": np.linspace(0, 4, 13),
            "scale": "linear",
            "colormap": "reds",
            "units": "dimensionless",
            "label": "heart failure severity [-]",
        },
        "dose_scan": {
            "parameter": "PODOSE_hctz",
            "default": 25,
            "range": np.sort(
                # np.append(np.linspace(1, 100, num=num_points), [10])
                [1, 2.5, 5, 12.5, 25, 30, 40, 50, 75, 100, 200]
            ),  # [10^-1=0.1, 10^1=10]
            # "range": np.sort(
            #     np.append(np.logspace(1, 2, num=num_points), [50])
            # ),  # [10^-1=0.1, 10^1=10]
            "scale": "linear",
            "colormap": "purples",
            "units": "mg",
            "label": "HCTZ dose [mg]",
        },
    }

    def scan_id(self, scan_key: str, dose_key: str = "hctz25") -> str:
        """Get the id of the simulation of a scan with a dose.

        The dose scan scans the dose, it is one simulation `scan_hctz_dose_scan`
        whatever the dose.
        """
        if self.scan_map[scan_key]["parameter"] == "PODOSE_hctz":
            return f"scan_hctz_{scan_key}"
        return f"scan_{dose_key}_{scan_key}"

    @override
    def simulations(self) -> dict[str, Scan]:
        scans = {}

        for dose_key, dose_hctz in self.doses_hctz.items():
            for scan_key, scan_data in self.scan_map.items():
                sim_key = self.scan_id(scan_key, dose_key)
                if sim_key in scans:
                    continue
                # every point starts from the drug-free steady state of its
                # condition (`equilibrated_all`); the dose is given at the
                # start, where the dimension of the dose scan replaces it
                preinit_changes = {
                    **self.default_changes(),
                    "PODOSE_hctz": Q(dose_hctz, "mg"),
                }
                # the steps of the integrator, the times of the grid in a run
                # over the draws
                scans[sim_key] = Scan(
                    simulation=Simulation(
                        time_unit="hr",
                        end=self.tend,
                        preinit_changes=preinit_changes,
                        times=None
                        if self.uncertainty is None
                        else self.times_uncertainty,
                    ),
                    dimensions=[
                        Dimension(
                            "dim_scan",
                            values={
                                scan_data["parameter"]: Q(
                                    scan_data["range"], scan_data["units"]
                                )
                            },
                        ),
                    ],
                )

        return self.equilibrated_all(scans)

    def _scan_dimension(self, res: ScanResult) -> str:
        """Get the dimension of the scan, without the draws."""
        (dim,) = scan_dimensions(res, self.across())
        return dim

    def _scanned(self, res: ScanResult, parameter_id: str) -> Quantity:
        """Get the values of the scanned parameter at the points of the scan."""
        values = start_values(res, parameter_id)
        across = self.across()
        if across is not None:
            values = values.isel({across: 0})
        return Q(values.values, res.units[parameter_id])

    def _timecourse(
        self,
        plot: ChartPlot,
        res: ScanResult,
        sid: str,
        point: dict[str, int],
        color: str,
    ) -> tuple[Quantity, Quantity]:
        """Get the timecourse of a point of a scan, drawing the band of its draws.

        The timecourse ends at `tend_plot`, so that the axes scale to the
        initial phase.

        Returns:
            The time and the values, the median of the draws in a run over
            them.
        """
        run = self.uncertainty
        if run is None:
            time, values = point_timecourse(res, sid, **point)
        else:
            time, lower, values, upper = point_band(
                res, sid, across=run.id, quantiles=run.quantiles, **point
            )
        time_plot = Q(time, res.units["time"]).to(self.units["time"]).magnitude
        shown = time_plot <= self.tend_plot
        if run is not None:
            plot.band(
                time_plot[shown],
                Q(lower[shown], res.units[sid]).to(self.units[sid]).magnitude,
                Q(upper[shown], res.units[sid]).to(self.units[sid]).magnitude,
                color=color,
                fill_opacity=self.band_alpha,
                line="none",
            )
        return (
            Q(time_plot[shown], self.units["time"]),
            Q(values[shown], res.units[sid]).to(self.units[sid]),
        )

    def _summary(
        self, df: pd.DataFrame, key: str, unit: str, target: str
    ) -> tuple[Quantity, Quantity | None, Quantity | None]:
        """Get a parameter at the points of a scan, the median and the band of the draws.

        Returns:
            The values (the median of the draws in a run over them), and the
            lower and the upper quantile, `None` without draws.
        """
        run = self.uncertainty
        if run is None:
            return Q(df[key].to_numpy(dtype=float), unit).to(target), None, None
        summary = summarize(df, key, run.quantiles)
        return tuple(  # ty: ignore[invalid-explicit-return]
            Q(summary[column].to_numpy(), unit).to(target)
            for column in ["median", "lower", "upper"]
        )

    def _placebo(self, scan_key: str) -> tuple[ScanResult, int | None]:
        """Get the untreated simulation matched to the points of a scan.

        A scan with a placebo has it at the same points. The dose scan has
        none, its points are the healthy state of the model: its placebo is
        the point of the default renal function of the placebo of the renal
        scan, whose other changes are those of the dose scan.

        Returns:
            The result of the placebo and the position of its point along the
            dimension of its scan, `None` for the points of the scan.
        """
        if self.scan_id(scan_key, "placebo") != self.scan_id(scan_key):
            return self.results[f"task_{self.scan_id(scan_key, 'placebo')}"], None
        renal = self.scan_map["renal_scan"]
        res = self.results[f"task_{self.scan_id('renal_scan', 'placebo')}"]
        values = self._scanned(res, renal["parameter"]).magnitude
        (index,) = np.flatnonzero(np.isclose(values, renal["default"]))
        return res, int(index)

    def _bp_change(self, scan_key: str, sid: str) -> pd.DataFrame:
        """Get the largest decrease of a blood pressure against the matched placebo.

        The minimum over the time of the pressure with 25 mg HCTZ minus the
        pressure without, at every point of the scan and every draw of the
        fitted parameters (a run over the draws has the same draws in every
        scan).

        Returns:
            One row per simulation with its position (`point`, and `draw` with
            draws), the change `min` and its unit.
        """
        res = self.results[f"task_{self.scan_id(scan_key)}"]
        placebo, placebo_point = self._placebo(scan_key)
        across = self.across()
        dim = self._scan_dimension(res)
        (placebo_dim,) = scan_dimensions(placebo, across)
        draws: list[int | None] = (
            [None] if across is None else list(range(res.ds.sizes[across]))
        )
        rows = []
        for point in range(res.ds.sizes[dim]):
            for draw in draws:
                at = {} if across is None or draw is None else {across: draw}
                time, values = point_timecourse(res, sid, **{dim: point}, **at)
                time_placebo, values_placebo = point_timecourse(
                    placebo,
                    sid,
                    **{placebo_dim: point if placebo_point is None else placebo_point},
                    **at,
                )
                untreated = np.interp(time, time_placebo, values_placebo)
                rows.append(
                    {
                        "point": point,
                        **({} if draw is None else {"draw": draw}),
                        "sid": sid,
                        "min": float(np.min(values - untreated)),
                        "unit": str(res.units[sid]),
                    }
                )
        return pd.DataFrame(rows)

    @override
    def figures_mpl(self) -> dict[str, Chart]:
        """Get the figures of the scans, charts of sbmlsim.

        The timecourses have their lines and color bars in the sequential
        colormaps of the scans, the parameters over the scans are black.
        """
        # calculate pharmacokinetic parameters
        self.pk_dfs = self.calculate_hctz_pk()
        self.pd_dfs = self.calculate_hctz_pd()

        return {
            **self._figures_mpl_timecourses(),
            **self._figures_mpl_pharmacokinetics(),
            **self._figures_mpl_pharmacodynamics(),
        }

    def _figures_mpl_timecourses(self) -> dict[str, Chart]:
        """Get the timecourses of the outputs at the points of every scan.

        A point is drawn in the color of its value on the colormap of the scan
        (without its lightest part), the default point in black on top; the
        color bar of the scan is inside the first panel, upper right, with a
        mark at the default, as matplotlib had it.
        """
        sids = [
            "Carm_hctz",
            "Aurine_hctz",
            "Afeces_hctz",
            "FLUID__NA_EXCRETION",
            "FLUID__CL_EXCRETION",
            "FLUID__diuresis",
            "FLUID__ECF",
            "FLUID__bp_systolic",
            "FLUID__bp_diastolic",
        ]
        columns = 6
        figures = {}
        for scan_key, scan_data in self.scan_map.items():
            rmin, rmax = scan_data["range"][0], scan_data["range"][-1]
            log = scan_data["scale"] == "log"
            start, end = visible_part(scan_data["colormap"])

            res = self.results[f"task_{self.scan_id(scan_key)}"]
            scandim = self._scan_dimension(res)
            par_vec = self._scanned(res, scan_data["parameter"]).magnitude
            default = np.isclose(scan_data["default"], par_vec)
            colors = [
                "black" if is_default else color
                for is_default, color in zip(
                    default,
                    import_core().color_scale(
                        scan_data["colormap"],
                        float(rmin),
                        float(rmax),
                        [float(v) for v in par_vec],
                        log=log,
                        start=start,
                        end=end,
                    ),
                    strict=True,
                )
            ]

            chart = Chart(
                6 * 72 * columns,
                6 * 72 * 2,
                rows=2,
                columns=columns,
                fonts={
                    "label": self.font["size"],
                    "label_weight": self.font["weight"],
                    "tick": self.tick_font_size,
                },
            )
            for ksid, sid in enumerate(sids):
                plot = chart.plot(
                    ksid // columns,
                    ksid % columns,
                    x=ChartAxis(
                        label=f"{self.label_time} [{self.units['time']}]",
                        min=0.0,
                        max=float(self.tend_plot),
                        ticks=list(np.arange(0, self.tend_plot + 1, 24)),
                    ),
                    y=ChartAxis(
                        label=f"{self.labels[sid]} "
                        f"[{self.units[sid].replace('dimensionless', '-')}]"
                    ),
                    legend=False,
                )
                default_curve = None
                for k_par, color in enumerate(colors):
                    t_vec, c_vec = self._timecourse(
                        plot, res, sid, {scandim: k_par}, color
                    )
                    if default[k_par]:
                        default_curve = (t_vec, c_vec)
                    plot.curve(t_vec.magnitude, c_vec.magnitude, color=color)
                # the default point in black on top of the others
                if default_curve is not None:
                    t_vec, c_vec = default_curve
                    plot.curve(t_vec.magnitude, c_vec.magnitude, color="black")
                if ksid == 0:
                    ticks = sorted({float(rmin), float(rmax), scan_data["default"]})
                    plot.colorbar(
                        scan_data["colormap"],
                        float(rmin),
                        float(rmax),
                        label=scan_data["label"],
                        log=log,
                        start=start,
                        end=end,
                        ticks=ticks,
                        tick_labels=[f"{t:g}" for t in ticks],
                        marks=[scan_data["default"]],
                        placement="inset",
                    )

            figures[f"timecourse__pk__{scan_key}"] = chart

        return figures

    def _figures_mpl_pharmacokinetics(self) -> dict[str, Chart]:
        """Visualize dependency of pharmacokinetics parameters."""
        figures = {}
        # the pharmacokinetic parameters of hctz, black
        pk_keys = ["auc_inf_obs", "lambda_z", "thalf"]
        substance = "hctz"
        color = "black"

        for scan_key, scan_data in self.scan_map.items():
            chart = self._scan_chart(len(pk_keys))
            sim_key = self.scan_id(scan_key)
            res = self.results[f"task_{sim_key}"]
            df = self.pk_dfs[sim_key]
            df = df[df.substance == substance]
            x = self._scanned(res, scan_data["parameter"])
            # the points whose analysis has a warning (the flags of the NCA, a
            # truncation at the limit of quantification aside), in a run over
            # the draws the analysis of any draw
            flagged = df["nca_flags"].map(
                lambda flags: any(
                    flag not in {"", "BLQ_TRUNCATED"} for flag in str(flags).split(", ")
                )
            )
            warning = flagged.groupby(df["point"]).any().to_numpy()

            for k, pk_key in enumerate(pk_keys):
                plot = chart.plot(
                    0,
                    k,
                    x=ChartAxis(label=scan_data["label"], scale=scan_data["scale"]),
                    y=ChartAxis(
                        label=f"{self.pk_labels[pk_key]} [{self.pk_units[pk_key]}]",
                        min=0.0,
                    ),
                )
                plot.rule(
                    scan_data["default"],
                    orientation="vertical",
                    color="grey",
                    line="dashed",
                    width=1.5,
                )
                y, y_lower, y_upper = self._summary(
                    df,
                    pk_key,
                    df[f"{pk_key}_unit"].values[0],
                    self.pk_units[pk_key],
                )
                self._draw_scan_curve(
                    plot, x, y, y_lower, y_upper, color=color, label=substance
                )
                if warning.any():
                    plot.curve(
                        x.magnitude[warning],
                        y.magnitude[warning],
                        line="none",
                        marker="circle",
                        size=9.0,
                        color="tab:red",
                        label="NCA warning",
                        legend="NCA warning",
                    )

            figures[f"pk_{scan_key}"] = chart
        return figures

    def _figures_mpl_pharmacodynamics(self) -> dict[str, Chart]:
        """Visualize dependency of pharmacodynamic parameters."""
        figures = {}

        parameters = {
            "FLUID__NA_EXCRETION": "max",
            "FLUID__CL_EXCRETION": "max",
            "FLUID__diuresis": "max",
            "FLUID__bp_systolic": "min",
            "FLUID__bp_diastolic": "min",
        }

        for scan_key, scan_data in self.scan_map.items():
            chart = self._scan_chart(len(parameters))
            for k, (sid, pd_key) in enumerate(parameters.items()):
                plot = chart.plot(
                    0,
                    k,
                    title="change against placebo" if sid in self.bp_effects else None,
                    x=ChartAxis(label=scan_data["label"], scale=scan_data["scale"]),
                    y=ChartAxis(
                        label=f"{pd_key} {self.labels[sid]} "
                        f"[{self.units[sid].replace('dimensionless', '-')}]"
                    ),
                )
                plot.rule(
                    scan_data["default"],
                    orientation="vertical",
                    color="grey",
                    line="dashed",
                    width=1.5,
                )

                if sid in self.bp_effects:
                    # the change against the matched placebo
                    plot.rule(0.0, color="darkgray", line="dashed", width=1.5)
                    self._plot_pd(
                        plot,
                        scan_key,
                        self._bp_change(scan_key, sid),
                        pd_key,
                        sid,
                        "hctz",
                    )
                else:
                    for dose_key in self.doses_hctz:
                        sim_key = self.scan_id(scan_key, dose_key)
                        if dose_key == "placebo" and sim_key == self.scan_id(scan_key):
                            # the dose scan has no placebo
                            continue
                        self._plot_pd(
                            plot,
                            scan_key,
                            self.pd_dfs[sim_key][sid],
                            pd_key,
                            sid,
                            "hctz" if dose_key == "hctz25" else "placebo",
                        )

            figures[f"pd_{scan_key}"] = chart
        return figures

    def _scan_chart(self, columns: int) -> Chart:
        """Get a chart of a row of panels of parameters over a scan, 6 x 5 in each.

        Every panel has its legend inside, where it covers the least data.
        """
        return Chart(
            6 * 72 * columns,
            5 * 72,
            columns=columns,
            fonts={
                "title": self.font["size"],
                "title_weight": self.font["weight"],
                "label": self.font["size"],
                "label_weight": self.font["weight"],
                "tick": self.tick_font_size,
                "legend": self.legend_font_size,
            },
        )

    def _draw_scan_curve(
        self,
        plot: ChartPlot,
        x: Quantity,
        y: Quantity,
        y_lower: Quantity | None,
        y_upper: Quantity | None,
        *,
        color: str,
        label: str,
        line: Literal["solid", "dashed"] = "solid",
    ) -> None:
        """Draw a parameter over the points of a scan, with the band of the draws."""
        if y_lower is not None and y_upper is not None:
            plot.band(
                x.magnitude,
                y_lower.magnitude,
                y_upper.magnitude,
                color=color,
                fill_opacity=self.band_alpha,
                line="none",
            )
        plot.curve(
            x.magnitude,
            y.magnitude,
            line=line,
            width=2.0,
            marker="circle",
            size=9.0,
            color=color,
            marker_edge="black",
            marker_edge_width=2.0,
            marker_fill="white",
            label=label,
            legend=label,
        )

    def _plot_pd(
        self,
        plot: ChartPlot,
        scan_key: str,
        df: pd.DataFrame,
        pd_key: str,
        sid: str,
        label: str,
    ) -> None:
        """Plot a pharmacodynamic parameter over the points of a scan."""
        res = self.results[f"task_{self.scan_id(scan_key)}"]
        x = self._scanned(res, self.scan_map[scan_key]["parameter"])
        y, y_lower, y_upper = self._summary(
            df, pd_key, df["unit"].values[0], self.units[sid]
        )
        self._draw_scan_curve(
            plot,
            x,
            y,
            y_lower,
            y_upper,
            color="black" if label == "hctz" else "darkgray",
            label=label,
            line="solid" if label == "hctz" else "dashed",
        )


if __name__ == "__main__":
    MODEL.run_experiments(HCTZParameterScan, output_dir=HCTZParameterScan.__name__)
