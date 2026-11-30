"""Simulation experiment DoseDependencyExperiment."""

from typing import ClassVar, override

from sbmlsim import Q
from sbmlsim.plot import BandStyle, Figure
from sbmlsim.simulation import Simulation

from pkdb_models.models.hctz import MODEL
from pkdb_models.models.hctz.experiments.base_experiment import (
    HCTZSimulationExperiment,
)


class DoseDependencyExperiment(HCTZSimulationExperiment):
    """Dose dependency of HCTZ: single oral and intravenous doses, multiple oral doses."""

    #: the doses [mg], the placebo first
    doses: ClassVar[list[float]] = [0, 100, 50, 25, 12.5]
    #: the colours of the doses; over the draws (`--uncertainty`) a band is
    #: filled in the colour of its curve, the placebo has a style of its own
    colors: ClassVar[dict[float, str]] = {
        0: "black",
        12.5: "tab:blue",
        25: "tab:orange",
        50: "tab:red",
        100: "tab:green",
    }
    #: the band of the placebo over the draws, the spread of the drug-free
    #: baseline: a light grey under the black median, drawn first (`order`),
    #: so that the bands of the doses lie over it
    placebo_band: ClassVar[BandStyle] = BandStyle(fill="0.75", alpha=0.4)
    routes: ClassVar[list[str]] = ["iv", "po"]
    applications: ClassVar[list[str]] = ["single", "multi"]

    @override
    def simulations(self) -> dict[str, Simulation]:
        simulations = {}
        changes = {
            # "KI__HCTZUP_k": Q(0.68, "1/min")
        }

        for application in self.applications:
            for route in self.routes:
                if route == "iv" and application == "multi":
                    continue

                for dose in self.doses:
                    if application == "single":
                        simulations[
                            self.to_sid(f"hctz_{application}_{route}_{dose}")
                        ] = Simulation(
                            time_unit="hr",
                            end=5 * 24,
                            preinit_changes={
                                **self.default_changes(),
                                **changes,
                                f"{route.upper()}DOSE_hctz": Q(dose, "mg"),
                            },
                        )
                    elif application == "multi":
                        # 9 doses, every 24 hours, followed for 5 days after the
                        # last dose
                        dose_times = [24 * k for k in range(9)]
                        simulations[
                            self.to_sid(f"hctz_{application}_{route}_{dose}")
                        ] = Simulation(
                            time_unit="hr",
                            end=8 * 24 + 5 * 24,
                            preinit_changes={
                                **self.default_changes(),
                                **changes,
                                f"{route.upper()}DOSE_hctz": Q(dose, "mg"),
                            },
                            changes=[
                                self.add_doses(
                                    dose_times[1:],
                                    {f"{route.upper()}DOSE_hctz": Q(dose, "mg")},
                                )
                            ],
                        )

        return self.equilibrated_all(simulations)

    @override
    def figures(self) -> dict[str, Figure]:

        # pharmacokinetics/pharmacodynamics
        sids: list[tuple[str | None, str | None, int]] = [
            ("time", "Carm_hctz", 0),
            ("time", "FLUID__ECF", 1),
            ("time", "[FLUID__na]", 2),  # sodium ECF
            ("time", "[FLUID__cl]", 3),  # chloride ECF
            ("time", "Aurine_hctz", 4),
            ("time", "FLUID__diuresis", 5),
            ("time", "FLUID__NA_EXCRETION", 6),
            ("time", "FLUID__CL_EXCRETION", 7),
            ("time", "Afeces_hctz", 8),
            ("time", "FLUID__H2O_UPTAKE", 9),
            ("time", "FLUID__NA_UPTAKE", 10),
            ("time", "FLUID__CL_UPTAKE", 11),
            # ("Aurine_hctz", "FLUID__diuresis", 12),
            # ("Aurine_hctz", "FLUID__NA_EXCRETION", 13),
            # ("Aurine_hctz", "FLUID__CL_EXCRETION", 14),
            # (None, None, 15),
            ("time", "FLUID__bp_systolic", 12),
            ("time", "FLUID__bp_diastolic", 13),
            ("Carm_hctz", "FLUID__bp_systolic", 14),
            ("Carm_hctz", "FLUID__bp_diastolic", 15),
        ]

        figures: dict[str, Figure] = {}

        for application in self.applications:
            for route in self.routes:
                if route == "iv" and application == "multi":
                    continue

                fig = Figure(
                    experiment=self,
                    sid=self.to_sid(f"Fig_hctz_{application}_{route}"),
                    num_rows=4,
                    num_cols=4,
                    settings={"legend_scope": "row"},
                    name=f"HCTZ {application} dose {route.upper()}",
                )
                plots = fig.create_plots(legend=True)
                for xid, yid, ksid in sids:
                    if xid is None or yid is None:
                        # empty panel, no data is plotted on it
                        plots[ksid].xaxis = None
                        plots[ksid].yaxis = None
                        continue

                    plots[ksid].set_xaxis(label=self.labels[xid], unit=self.units[xid])
                    plots[ksid].set_yaxis(label=self.labels[yid], unit=self.units[yid])
                    for dose in self.doses:
                        placebo = dose == 0
                        label = "Placebo" if placebo else f"HCTZ {dose} mg"

                        # simulations
                        plots[ksid].add_data(
                            task=self.to_sid(f"task_hctz_{application}_{route}_{dose}"),
                            xid=xid,
                            yid=yid,
                            label=label,
                            color=self.colors[dose],
                            band=self.placebo_band if placebo else None,
                            order=-1 if placebo else None,
                        )

                figures[self.to_sid(f"Fig_hctz_{application}_{route}")] = fig

        return figures


if __name__ == "__main__":
    MODEL.run_experiments(
        DoseDependencyExperiment, output_dir=DoseDependencyExperiment.__name__
    )
