"""The pipeline of the HCTZ model: its complete analysis from the adopted fits.

`run_pipeline pkdb_models.models.hctz` runs the steps side by side, each a
command of pkpdsim in a process of its own, and writes the output of every
step, its time, its CPU time and its peak memory into a folder of the run below
`results/pipeline/` (`pkpdsim.pipeline`):

    run_pipeline pkdb_models.models.hctz --list
    run_pipeline pkdb_models.models.hctz
    run_pipeline pkdb_models.models.hctz --cores 12 --skip fit_PK,fit_PD
    run_pipeline pkdb_models.models.hctz --from credibility -r /tmp/hctz
    run_pipeline pkdb_models.models.hctz --jobs 1

The analysis starts from the adopted fits (`fits` of the model object) and the
SBML the factory built from them:

1. the 28 simulation experiments,
2. the experiments over 100 draws of the fitted parameters (the bands),
3. the sensitivity analyses (`sensitivity/sensitivity_analysis.py`, sampling and
   the polynomial chaos expansion over the control and the renal impairment),
4. the assessment of the contexts of use over 128 draws of the fitted
   parameters (`credibility.py`),
5. the visual predictive check with the variability of the subjects,
6. the refits of the PK and the PD problem with the recipe of the adopted fits
   (48 runs of least squares from samples of the bounds, seed 1234, the
   profile likelihood and the Fisher information), which reproduce the
   adopted records; adopting a refit is a decision of the modeller and no
   step (`run_fit --adopt`, then `fits` of the model object and the factory),
7. the factory rebuilds the models into the results and compares them with the
   ones of the package,
8. the fit problems as PEtab v2 (`run_petab`): per fit problem the training
   problem, the data the fit optimizes, and the validation problem, the
   validation data at the values of the adopted fit, each with a README of
   what it holds, what it leaves out and what PEtab does not express, into
   `results/petab/<subset>/training` and `.../validation`.

Every step writes below `{results}` (the results of the model, `-r` moves
them) and reads only the package (the adopted fits and the SBML), so no step
runs `after` another and the steps run side by side, the longest first, each
on the cores it is given (`cores`, `{cores}` of its arguments and the CPUs its
processes see) within the cores of the run (`--cores`, every CPU available by
default): the runs of a fit and the scans of its profiles and the points of a
sensitivity design run in pools of `{cores}` processes, the experiments in the
pool of the model (a worker per four experiments, at most the cores of the
step; a pool of every CPU is slower for them, since an experiment runs
serially in its worker), and the assessment of the credibility in a pool of
the cores of the step. The cores are chosen for 20 CPUs from the cores the
steps used alone (`cores` of `timings.tsv`, 2026-11-26), the memory is the
peak of the processes of a step rounded up (`peak_rss_gb` of the steps side
by side, 2026-11-27: the run over the draws 7.3 GB, the predictive check
3.7 GB, every other step 2 GB or less); `--jobs 1` runs one step at a time.
"""

from pkpdsim.pipeline import Pipeline, Step

#: the runs of least squares and the seed of a refit, the recipe of the adopted
#: fits
FIT_RUNS = "48"
FIT_SEED = "1234"

PIPELINE = Pipeline(
    description="The complete analysis of the HCTZ model from its adopted fits.",
    steps=(
        *(
            Step(
                f"fit_{subset}",
                "run_fit",
                (
                    "--subset",
                    subset,
                    "--runs",
                    FIT_RUNS,
                    "--seed",
                    FIT_SEED,
                    "--cores",
                    "{cores}",
                    "-o",
                    "{results}/fit",
                ),
                description=f"the refit of {subset} with its identifiability",
                cores=cores,
                memory_gb=1,
            )
            for subset, cores in (("PK", 10), ("PD", 6))
        ),
        Step(
            "vpc",
            "run_credibility",
            (
                "--variability",
                "--no-verification",
                "-o",
                "{results}/credibility_variability",
            ),
            description="the visual predictive check with the variability, "
            "verified by the step credibility",
            cores=6,
            memory_gb=4,
        ),
        Step(
            "credibility",
            "run_credibility",
            ("--uncertainty", "-o", "{results}/credibility"),
            description="the contexts of use over 128 draws of the fitted parameters",
            cores=4,
            memory_gb=1,
        ),
        Step(
            "uncertainty",
            "run_simulation",
            (
                "--action",
                "simulate",
                "--experiments",
                "all",
                "--uncertainty",
                "-r",
                "{results}",
            ),
            description="the experiments over 100 draws of the fitted parameters",
            cores=4,
            memory_gb=8,
        ),
        Step(
            "sensitivity",
            "run_sensitivity",
            ("--workers", "{cores}", "-o", "{results}/sensitivity"),
            description="the sampling and chaos sensitivity analyses",
            cores=4,
            memory_gb=1,
        ),
        Step(
            "simulate",
            "run_simulation",
            (
                "--action",
                "simulate",
                "--experiments",
                "all",
                "-r",
                "{results}",
            ),
            description="the simulation experiments",
            cores=3,
            memory_gb=2,
        ),
        Step(
            "factory",
            "run_simulation",
            ("--action", "factory", "--rebuild", "-r", "{results}"),
            description="the factory rebuilds the models of the package",
            cores=1,
            memory_gb=1,
        ),
        Step(
            "petab",
            "run_petab",
            ("-o", "{results}/petab"),
            description="the training and the validation problems of the fits "
            "as PEtab v2",
            cores=1,
            memory_gb=1,
        ),
    ),
)
