# Release notes

## Release notes for hctz-model 0.15.3

Made from pkdb_models b5b423281d with pkpdsim 0.58.0.

App: <https://matthiaskoenig.github.io/hctz-model/hctz_app.html>

The changes since 0.15.2.

### Core libraries

pkpdsim 0.56.0 → 0.58.0 (latest 5 of 10):

- **Requires sbmlsim 0.66.0 and sbmlsim-core 0.64.0.**
- **`PKPDReleaseSettings` requires `data_license`**, the field of sbmlsim's `ReleaseSettings` without a default: `License.CC_BY_4_0` or `License.CC_BY_SA_4_0` of `sbmlsim.licenses` for a package whose data have a license of their own, `None` for none.
- **The default app names the licenses of the release** (`PKPDModel.default_app` passes `Project.default_app_licenses()`, the data license among them) instead of the fixed `Models: CC BY-SA 4.0` and `Source code: MIT`; a model without release settings names no license.
- **The anatomical figure draws the builds of the model** (`anatomy_figure(..., sexes=...)`, which `create_archive` passes, and the interactive figure): a model of one build shows its body alone, which carries both columns of labels, the blood sample and the intravenous dose, and the cards of the interactive figure give the reference volumes of the drawn builds only.
- The examples of the cardiovascular system and of the lobes of the liver are exported again with sbmlsim-core 0.64.0: the runtime is the one of 0.64.0, the models and the trajectories are unchanged and the provenance names the new releases.

sbmlsim 0.63.0 → 0.66.0 (latest 5 of 67):

- **Requires sbmlsim-core 0.64.0** (`sbmlsim-core>=0.64.0`, from 0.63.0): 0.63.0 lets the memories of wasm32 grow to 4 GiB, 0.63.1 queues a band of many draws instead of refusing it (up to 256 draws), and 0.64.0 reads `panelbundle/4` and answers `panel/2`.
- **The payload of a panel is `panel/2`** (`sbmlsim.panel.CONTRACT`, from `panel/1`), with the field `bands` next to `curves` and `data`, always written.
- **The exported bundle is `panelbundle/4`** (from `panelbundle/3`): every linear form of a change carries the field `when`, the condition of the knobs under which it applies (`null` when it always applies).
- **sbmlsim-web 0.11.4 is vendored** (from 0.11.1), which reads `panel/2` and no other version, so a web app written by an older sbmlsim must be written again by the factory.
- **The spec hashes of the service change**, since the contract of the payload is part of the hash of a request: a stored `GET /api/sim/{spec_hash}` of 0.65 is no longer found.

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.56.0 | 0.58.0 |
| `pkpdutils` | 2.0.1 | 2.0.2 |
| `sbmlsim` | 0.63.0 | 0.66.0 |
| `sbmlsim-core` | 0.58.0 | 0.64.0 |

2 other packages changed.

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.56.0 | 0.58.0 |
| `pkpdutils` | 2.0.1 | 2.0.2 |
| `pkpdutils-core` | 0.7.1 | 0.8.0 |
| `pymetadata-core` | 0.4.0 | 0.5.0 |
| `sbmlsim` | 0.63.0 | 0.66.0 |
| `sbmlsim-core` | 0.58.0 | 0.64.0 |

</details>

### Data

No changes.

### Analysis

#### Models

- `hctz_body.xml`: changed, with the same species, reactions and parameter values
- `hctz_body_flat.xml`: changed, with the same species, reactions and parameter values
- `hctz_fluid.xml`: changed, with the same species, reactions and parameter values

#### Experiments

No changes.

#### Fits

No changes.

## Release notes for hctz-model 0.15.2

Made from pkdb_models d80e12e629 with pkpdsim 0.56.0.

App: <https://matthiaskoenig.github.io/hctz-model/hctz_app.html>

The changes since 0.15.1.

### Core libraries

pkpdsim 0.55.0 → 0.56.0 (latest 5 of 6):

- **Requires sbmlsim 0.63.0 and sbmlsim-core 0.58.0.**
- **`default_fit_settings` sets no `variable_step_size`**, which sbmlsim 0.63.0 removed (every fit runs in sbmlsim-core, whose integrator always takes variable steps).
- **`pkpdsim.sbml.domains` no longer re-exports the reader of sbmlsim**: import `Domain`, `Values`, `DOMAIN`, `VALUE_SET_URL`, `domain_of` and `domains` from `sbmlsim.domains`.
- **The credibility extensions read only records in the current format.**
- **The knob of the reservoir sets the volume at the start of a kidney** (`setup_knobs`, `setup_figure`, `write_setup`).

sbmlsim 0.62.0 → 0.63.0 (latest 5 of 23):

- **PEtab**: a problem whose extension `sbmlsim` is not `EXTENSION_VERSION` 0.8.0 is refused (`extension_of`), and the readers of the extensions before it are gone; the settings of the extension 0.8.0 have no `variable_step_size`.
- **Credibility records of pkpdsim 0.17 to 0.19**: `CredibilityAssessment.from_json` requires every field and raises `RecordError` naming the one a record lacks; a battery of a record needs the labels and factors of its checks and its `sections`, a scorecard baseline its `uncertainty_robust` and `failed_checks`.
- **Scorecards**: `compare` refuses a scorecard which lacks a column of the core (e.g. `failed_checks` or `uncertainty_robust` of an older version), naming them; `verify scorecard` reports it as a usage error.
- **The release manifest of pkpdsim 0.19** (no `framework`) is refused.
- **Design records** require their `generator`, which every design and propagation writes now (`sbmlsim-core`, also the propagation, whose record named none); a record of 0.56 or earlier is refused when it is read.

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.55.0 | 0.56.0 |
| `sbmlsim` | 0.62.0 | 0.63.0 |
| `sbmlsim-core` | 0.56.0 | 0.58.0 |

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.55.0 | 0.56.0 |
| `sbmlsim` | 0.62.0 | 0.63.0 |
| `sbmlsim-core` | 0.56.0 | 0.58.0 |

</details>

### Data

No changes.

### Analysis

#### Models

- `hctz_body.xml`: changed, with the same species, reactions and parameter values
- `hctz_body_flat.xml`: changed, with the same species, reactions and parameter values
- `hctz_fluid.xml`: changed, with the same species, reactions and parameter values

#### Experiments

No changes.

#### Fits

No changes.

## Release notes for hctz-model 0.15.1

Made from pkdb_models e512435af7 with pkpdsim 0.55.0.

App: <https://matthiaskoenig.github.io/hctz-model/hctz_app.html>

The changes since 0.15.0.

### Core libraries

pkpdsim 0.50.1 → 0.55.0 (latest 5 of 38):

- **The modules which only re-exported the kit are removed**: `pkpdsim.pbpk.values` (import `Value`, `Formula`, `ModelParameter`, `Q`, `fitted`, `derived`, `model_choice`, `as_value`, `number`, `unit_text`, `CHOICE`, `SID`, `FrozenMap`, `check_*` and `equal_by_value` from `pkpdsim.sbml.values`, and `Domain`, `BOOLEAN`, `FRACTION`, `NONNEGATIVE`, `REAL` and `integers` from `pkpdsim.sbml.domains`) and `pkpdsim.perfusion.units` (import `OrganUnits` from `pkpdsim.sbml.units`).
- **The re-exports of the kit names in the library modules are removed**; import them from the kit:
- **The aliases are removed**: `PU` (use `pkpdsim.sbml.units.OrganUnits`) and `CoreObjects` of `pkpdsim.perfusion.core` and `pkpdsim.perfusion` (use `pkpdsim.sbml.objects.SbmlObjects`).
- `tests/test_sbml.py` now guards the cut: no module of a library re-exports a name of the kit, the removed modules are gone and an object of the kit has one name.
- The credibility records of the tests are migrated to the current format of sbmlsim: `toy.json`, `toy-uncertainty.json`, `toy-extensions.json` and `battery-drug.json` replace the records `*-0.19.json` of pkpdsim 0.19, with the same verdicts and evidence.

sbmlsim 0.60.0 → 0.62.0 (latest 5 of 44):

- **`AppPage.scan`** (`sbmlsim.panel.PageScan`): the knobs of a page a reader scans, one at a time, each `PageScan(knob, values=(), points=None, on=False)`: its values as declared, `points` over the range of a range knob (`Knob.values`), or neither for the stops of the knob (the choices of a choice knob, the named stops of a range knob); two to `MAX_SCAN_VALUES` (16) values, each once, at most one scan of a page `on`, the one it opens with.
- **Checked at startup** (`_check_scans` of `sbmlsim.serve.runner`), in every variant the app is served in: the knob is a knob of a part of the page, the values resolve from it and are values of it in every part which declares it, and no panel of the steps of the integrator, which runs no grid, is scanned.
- **The app route answers every scan with its values** (`pages[].scan`, `PageScanPayload`: `knob`, `values`, `on`), so a shell reads the values and never the rule which gave them; the static bundle carries them in the answers of the app.
- **A grid of values.**
- **A map panel runs a grid.**

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.50.1 | 0.55.0 |
| `sbmlsim` | 0.60.0 | 0.62.0 |
| `sbmlsim-core` | 0.54.0 | 0.56.0 |

1 other package changed.

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `libroadrunner` | 2.12.0.dev724 | - |
| `pkpdsim` | 0.50.1 | 0.55.0 |
| `sbmlsim` | 0.60.0 | 0.62.0 |
| `sbmlsim-core` | 0.54.0 | 0.56.0 |

</details>

### Data

No changes.

### Analysis

#### Models

- `hctz_body.xml`: changed, with the same species, reactions and parameter values
- `hctz_body_flat.xml`: changed, with the same species, reactions and parameter values
- `hctz_fluid.xml`: changed, with the same species, reactions and parameter values

#### Experiments

No changes.

#### Fits

No changes.

## Release notes for hctz-model 0.15.0

Made from pkdb_models 00f9e9d06c with pkpdsim 0.50.1.

App: <https://matthiaskoenig.github.io/hctz-model/hctz_app.html>

The changes since 0.14.3.

### Core libraries

pkpdsim 0.49.5 → 0.50.1 (latest 5 of 10):

- `sbmlsim>=0.60.0`: a fit mapping whose count differs per row weights every data point with the count of its own row (`FitSettings.count_weighting`, `row` by default); the stored settings of every earlier fit are read with the rule of 0.59, `smallest`, so an adopted fit, its report and its assessment do not change.
- `sbmlsim-core>=0.54.0`: a chained fold resumes each segment from the state at the end of the one before and equals the request from the start.
- **`draw_lobule` draws the bands as one element of polygons coloured by value** (`ChartPlot.polygons`) instead of a polygon element per zone with a colour computed in python.
- **`draw_lobule(..., pickable=True)`** lets a page pick a zone by a click or a key, which names the id of its zone (`figure.update` of the JavaScript host of sbmlsim-core recolours a drawn lobule by new values without a new layout).
- **`pkpdsim.zonation.lobule_geometry(n, points=None)`** gives the lobule as data, a frozen `LobuleGeometry` of the rings of the polygon of every zone (periportal first, the twelve wedges of its band), their ids (`ids.zone(k)`), the outline of the hexagon and the points of the portal triads; `LobuleGeometry.to_dict()` is its JSON.

sbmlsim 0.59.7 → 0.60.0 (latest 5 of 13):

- **Map panels, regions of knobs and live figures** (#787, #788).
- **The browser app draws them** (#788).
- **Per-row count weights.**
- **The citation of a model without a DOI.**
- **Requires sbmlsim-core 0.54.0.**

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.49.5 | 0.50.1 |
| `sbmlsim` | 0.59.7 | 0.60.0 |
| `sbmlsim-core` | 0.51.1 | 0.54.0 |

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.49.5 | 0.50.1 |
| `sbmlsim` | 0.59.7 | 0.60.0 |
| `sbmlsim-core` | 0.51.1 | 0.54.0 |

</details>

### Data

No changes.

### Analysis

#### Models

- `hctz_body.xml`: changed, with the same species, reactions and parameter values
- `hctz_body_flat.xml`: changed, with the same species, reactions and parameter values
- `hctz_fluid.xml`: changed, with the same species, reactions and parameter values

#### Experiments

No changes.

#### Fits

No changes.

## Release notes for hctz-model 0.14.3

Made from pkdb_models 67d5abed63 with pkpdsim 0.49.5.

App: <https://matthiaskoenig.github.io/hctz-model/hctz_app.html>

The changes since 0.14.2.

### Core libraries

pkpdsim 0.49.4 → 0.49.5:

- `sbmlsim>=0.59.7`: the web app of a model ships sbmlsim-web 0.7.11.

sbmlsim 0.59.5 → 0.59.7:

- sbmlsim-web 0.7.11 in the web app of a model and the service of the panels ([#777](https://github.com/matthiaskoenig/sbmlsim/pull/777)).
- sbmlsim-web 0.7.10 in the web app of a model and the service of the panels ([#774](https://github.com/matthiaskoenig/sbmlsim/pull/774)).
- The page of the web app no longer gives the block of the component notices a size and colour of its own, so in the Information view of an app it reads at the size of the note of the versions above it, and in a page of panels at the size of the footer it sits in ([#773](https://github.com/matthiaskoenig/sbmlsim/issues/773), [#774](https://github.com/matthiaskoenig/sbmlsim/pull/774)).

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.49.4 | 0.49.5 |
| `sbmlsim` | 0.59.5 | 0.59.7 |

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.49.4 | 0.49.5 |
| `sbmlsim` | 0.59.5 | 0.59.7 |

</details>

### Data

No changes.

### Analysis

#### Models

- `hctz_body.xml`: changed, with the same species, reactions and parameter values
- `hctz_body_flat.xml`: changed, with the same species, reactions and parameter values
- `hctz_fluid.xml`: changed, with the same species, reactions and parameter values

#### Experiments

No changes.

#### Fits

No changes.

## Release notes for hctz-model 0.14.2

Made from pkdb_models 10b3e18d87 with pkpdsim 0.49.4.

App: <https://matthiaskoenig.github.io/hctz-model/hctz_app.html>

The changes since 0.14.1.

### Core libraries

pkpdsim 0.49.3 → 0.49.4:

- **The panels of a body figure are drawn in the house units** ([matthiaskoenig/sbmlsim#767](https://github.com/matthiaskoenig/sbmlsim/issues/767)).
- `sbmlsim>=0.59.5`: `panels_from_figure` takes the unit a readout is drawn in, a panel names a unit in the short form of pint as the static figures do (`time [h]`, `μM`), and the web app of a model ships sbmlsim-web 0.7.9, whose whole-body page keeps its settings card still on a pick, draws the plots of the figure as every other plot of the app and names no versions in its footer.

sbmlsim 0.59.4 → 0.59.5:

- A result of the service of the panels names a unit in the short form of pint, the form the axes of the static figures of sbmlsim name it in: `hr` is `h`, `uM` and `µM` are `μM`, `mmole/liter` is `mmol/l`, a unit id of a model is its expression ([#767](https://github.com/matthiaskoenig/sbmlsim/issues/767), [#768](https://github.com/matthiaskoenig/sbmlsim/pull/768)).
- `sbmlsim.panel_figure.panels_from_figure(..., unit=)` takes the unit the curve of a readout is drawn in, given the readout of the sidecar, so a model package draws the panels of its figure in its house units (µM, µmol) instead of the mmole/liter of the model ([#767](https://github.com/matthiaskoenig/sbmlsim/issues/767), [#768](https://github.com/matthiaskoenig/sbmlsim/pull/768)).
- sbmlsim-web 0.7.9 in the web app of a model and the service of the panels ([#769](https://github.com/matthiaskoenig/sbmlsim/pull/769)).

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.49.3 | 0.49.4 |
| `sbmlsim` | 0.59.4 | 0.59.5 |

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.49.3 | 0.49.4 |
| `sbmlsim` | 0.59.4 | 0.59.5 |

</details>

### Data

No changes.

### Analysis

#### Models

- `hctz_body.xml`: changed, with the same species, reactions and parameter values
- `hctz_body_flat.xml`: changed, with the same species, reactions and parameter values
- `hctz_fluid.xml`: changed, with the same species, reactions and parameter values

#### Experiments

No changes.

#### Fits

No changes.

## Release notes for hctz-model 0.14.1

Made from pkdb_models 3d4e35f106 with pkpdsim 0.49.3.

App: <https://matthiaskoenig.github.io/hctz-model/hctz_app.html>

The changes since 0.14.0.

### Core libraries

pkpdsim 0.49.2 → 0.49.3:

- `sbmlsim>=0.59.4`: the web app of a model ships sbmlsim-web 0.7.8.

sbmlsim 0.59.3 → 0.59.4:

- sbmlsim-web 0.7.8 in the web app of a model and the service of the panels ([#764](https://github.com/matthiaskoenig/sbmlsim/pull/764)).

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.49.2 | 0.49.3 |
| `sbmlsim` | 0.59.3 | 0.59.4 |

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.49.2 | 0.49.3 |
| `sbmlsim` | 0.59.3 | 0.59.4 |

</details>

### Data

No changes.

### Analysis

#### Models

- `hctz_body.xml`: changed, with the same species, reactions and parameter values
- `hctz_body_flat.xml`: changed, with the same species, reactions and parameter values
- `hctz_fluid.xml`: changed, with the same species, reactions and parameter values

#### Experiments

No changes.

#### Fits

No changes.

## Release notes for hctz-model 0.14.0

Made from pkdb_models 322cebf4f2 with pkpdsim 0.49.2.

App: <https://matthiaskoenig.github.io/hctz-model/hctz_app.html>

The changes since 0.13.0.

### Core libraries

pkpdsim 0.49.1 → 0.49.2:

- `sbmlsim>=0.59.3`: a band of a run over the draws takes its style from its curve (`BandStyle(alpha=None, fill=None)` of `sbmlsim.plot`, `Plot.add_data(band=)`) together with the order of the curve, the areas of a band and of a `ShadedArea` are drawn beneath every curve and median of their plot, and the opacity of a band without a style of its own is `FigureSettings.band_alpha`, 0.2 by default (0.3 before).
- `sbmlsim-core>=0.51.1`: an event whose trigger is true at the time of a change fires after the change with the steps of the integrator as the output, a segment shorter than 1e-145 is not integrated and an event within the resolution before the end of a segment belongs to that end.

sbmlsim 0.59.1 → 0.59.3 (latest 5 of 18):

- **A band has a fill colour and an opacity of its own.**
- **The bands of a run over the draws take their style from the curve.**
- **The areas of a plot lie beneath every line.**
- A legend of a row (`legend_scope="row"`) lists an entry drawn in the colour the renderer gives it once, not once per plot.
- The experiment a run of experiments runs in the parent beside its pool draws its PNGs on its share of the CPUs, not on every CPU.

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.49.1 | 0.49.2 |
| `sbmlsim` | 0.59.1 | 0.59.3 |
| `sbmlsim-core` | 0.49.1 | 0.51.1 |

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.49.1 | 0.49.2 |
| `sbmlsim` | 0.59.1 | 0.59.3 |
| `sbmlsim-core` | 0.49.1 | 0.51.1 |

</details>

### Data

No changes.

### Analysis

#### Models

- `hctz_body.xml`: changed, with the same species, reactions and parameter values
- `hctz_body_flat.xml`: changed, with the same species, reactions and parameter values
- `hctz_fluid.xml`: changed, with the same species, reactions and parameter values

#### Experiments

No changes.

#### Fits

No changes.

## Release notes for hctz-model 0.13.0

Made from pkdb_models bff57d2667 with pkpdsim 0.49.1.

App: <https://matthiaskoenig.github.io/hctz-model/hctz_app.html>

The changes since 0.12.0.

### Core libraries

pkpdsim 0.48.0 → 0.49.1:

- **The unit of a temperature in degree Celsius is `delta_degC`** (#296): `OrganUnits.degC` (`PU.degC`) was the unit definition `degC` with the definition kelvin, a kelvin step whose number is the temperature in degree Celsius.
- **The kidney outflow check reads its individuals on the model of the engine core** (#295): the validity of the kidney outflow read the start values of every individual with the references of sbmlsim on `loaded_model`, a roadrunner compile of the flat model at O0.
- **`run_fit` imports `SamplingType` from `sbmlsim.fit.options`**, where sbmlsim 0.59.0 keeps it (`sbmlsim.fit.sampling` is gone).
- **The browser examples** (cardiovascular, lobes) are exported again with the runtime of sbmlsim-core 0.49.0, their provenance names sbmlsim 0.59.0 and sbmlsim-core 0.49.0.
- The optima of a fit agree with those of scipy within the tolerance of the optimizer, not bitwise, and a differential evolution draws other populations than before (see the release notes of sbmlsim 0.59.0).

sbmlsim 0.58.0 → 0.59.1 (latest 5 of 42):

- **A unit of pint which a model defines again is no unit of the host.**
- **Two units are the same unit within a relative tolerance.**
- **Normalized residuals of data of a negative mean.**
- **A fit whose start values do not integrate.**
- **A dimensionless unit with a factor.**

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.48.0 | 0.49.1 |
| `sbmlsim` | 0.58.0 | 0.59.1 |
| `sbmlsim-core` | 0.46.0 | 0.49.1 |

59 other packages changed.

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `aiofile` | 3.12.3 | - |
| `aiohappyeyeballs` | 2.7.1 | - |
| `aiohttp` | 3.14.5 | - |
| `aiohttp-retry` | 2.9.1 | - |
| `aiosignal` | 1.4.0 | - |
| `annotated-doc` | 0.0.7 | - |
| `beartype` | 0.23.1 | - |
| `cachetools` | 8.0.2 | - |
| `caio` | 0.12.10 | - |
| `cffi` | 2.1.1 | - |
| `cryptography` | 50.0.2 | - |
| `cyclopts` | 5.5.3 | - |
| `dnspython` | 2.9.2 | - |
| `docstring-parser` | 0.18.0 | - |
| `durationpy` | 0.12 | - |
| `email-validator` | 2.4.0 | - |
| `exceptiongroup` | 1.3.2 | - |
| `fastapi` | 0.165.0 | - |
| `fastmcp` | 4.2.6 | - |
| `fastmcp-slim` | 4.2.6 | - |
| `frozenlist` | 1.8.0 | - |
| `griffelib` | 2.4.1 | - |
| `hera` | 7.2.0 | - |
| `httpcore` | 1.0.9 | - |
| `httpx` | 0.29.0 | - |
| `joserfc` | 1.8.0 | - |
| `jsonref` | 1.1.0 | - |
| `jsonschema-path` | 0.5.0 | - |
| `kubernetes` | 37.0.3 | - |
| `mcp` | 2.3.0 | - |
| `mcp-types` | 2.3.0 | - |
| `multidict` | 7.2.1 | - |
| `oauthlib` | 4.0.1 | - |
| `openapi-pydantic` | 0.6.0 | - |
| `opentelemetry-api` | 1.45.2 | - |
| `pathable` | 0.6.0 | - |
| `pkpdsim` | 0.48.0 | 0.49.1 |
| `propcache` | 0.5.4 | - |
| `py-key-value-aio` | 0.5.0 | - |
| `pycparser` | 3.12 | - |
| `pydantic-settings` | 2.16.3 | - |
| `pyjwt` | 2.15.1 | - |
| `pyperclip` | 1.11.0 | - |
| `python-dotenv` | 1.2.4 | - |
| `python-multipart` | 0.0.34 | - |
| `pywin32` | 312 | - |
| `requests-oauthlib` | 2.0.0 | - |
| `rich-rst` | 2.2.0 | - |
| `sbmlsim` | 0.58.0 | 0.59.1 |
| `sbmlsim-core` | 0.46.0 | 0.49.1 |
| `shellingham` | 1.5.4 | - |
| `simrun` | 0.3.2 | 0.7.0 |
| `sse-starlette` | 3.7.1 | - |
| `starlette` | 1.10.0 | - |
| `tomlkit` | 0.15.3 | - |
| `typer` | 0.29.3 | - |
| `uncalled-for` | 0.6.2 | - |
| `uvicorn` | 0.54.0 | - |
| `watchfiles` | 1.3.0 | - |
| `websocket-client` | 1.9.2 | - |
| `websockets` | 17.4 | - |
| `yarl` | 1.25.1 | - |

</details>

### Data

No changes.

### Analysis

#### Models

- `hctz_body.xml`: changed, with the same species, reactions and parameter values
- `hctz_body_flat.xml`: changed, with the same species, reactions and parameter values
- `hctz_fluid.xml`: changed, with the same species, reactions and parameter values

#### Experiments

No changes.

#### Fits

No changes.

## Release notes for hctz-model 0.12.0

Made from pkdb_models 84ebd85869 with pkpdsim 0.48.0.

App: <https://matthiaskoenig.github.io/hctz-model/hctz_app.html>

The changes since 0.11.0.

### Core libraries

pkpdsim 0.31.0 → 0.48.0 (latest 5 of 88):

- **The workflow of simrun of a model repository** (#291): a release built with `pkpd_release` has `specs/analysis.yaml`, a task `sbmlsim.<kind>` per spec of `specs/` (the models, the simulations, the simulations over the draws of the adopted fits, the reports of the adopted fits, the credibility), and the dependency group `simrun` of its project, so a clone runs every analysis with `uv run --group simrun simrun submit specs/analysis.yaml --source model=.
- **The browser examples** (cardiovascular, lobes) are exported again, their provenance names sbmlsim 0.58.0.
- **sbmlsim 0.57.0 and sbmlsim-core 0.46.0** (#289): the distributions, the domains, the designs of a scan, the sensitivity analysis, the chaos expansion and the propagation of uncertainty are the Rust of sbmlsim-core.
- **The values of an individual from the references of sbmlsim** (#289): `individual_values` (and `healthy_gfr`, which reads the GFR with it) takes the values after the pre-initialization from `sbmlsim.simulation.sampling.references` for every engine.
- **`import pkpdsim.pbpk` loads the bindings of sbmlsim-core**: sbmlsim 0.57.0 checks a domain in sbmlsim-core when it is created, so the constants of `pkpdsim.sbml.domains` (`FRACTION`) import `sbmlsim_core` (a few milliseconds); the import still loads no simulator of sbmlsim, roadrunner, COPASI or AMICI, which the test of the import checks.

sbmlsim 0.34.0 → 0.58.0 (latest 5 of 211):

- **The workflow of the analyses of a release** (#736).
- **The group `simrun` of a release project.**
- **The docs of a release.**
- **The CI of a release plans the workflow.**
- **Docs.**

sbmlutils 0.17.2 → 0.19.1 (latest 5 of 24):

- An `Uncertainty` is no longer hinted to carry an `sboTerm`, like its `UncertParameter` and `UncertSpan` children: SBO has no term for an uncertainty, a confidence interval, a standard error or a distribution, and the `type` of the children says what the uncertainty states.
- An `InitialAssignment`, an `AssignmentRule` and a `RateRule` are not hinted to carry a `name` or an `sboTerm`: they are identified by the symbol they set, which carries both.
- A `Deletion` is not hinted to carry a `name` or an `sboTerm`, like a replaced element: it is identified by the element of the submodel it references.
- Import `OdeSystem` from `sbmlsim_core`.
- The deprecated `sbmlutils.converters.ode` namespace retains its six public aliases and `system`/`formats` imports.

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `libroadrunner` | 2.12.0.dev700 | 2.12.0.dev724 |
| `numpy` | 2.5.4 | 2.5.5 |
| `pandas` | 3.1.0 | 3.1.1 |
| `pkpdsim` | 0.31.0 | 0.48.0 |
| `pkpdutils` | 1.7.0 | 2.0.1 |
| `pymetadata` | 0.8.3 | 0.9.2 |
| `sbmlsim` | 0.34.0 | 0.58.0 |
| `sbmlsim-core` | 0.13.0 | 0.46.0 |
| `sbmlutils` | 0.17.2 | 0.19.1 |
| `typst` | 0.15.0 | 0.15.2 |

93 other packages changed.

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `aiofile` | - | 3.12.3 |
| `aiohappyeyeballs` | - | 2.7.1 |
| `aiohttp` | - | 3.14.5 |
| `aiohttp-retry` | - | 2.9.1 |
| `aiosignal` | - | 1.4.0 |
| `annotated-doc` | - | 0.0.7 |
| `beartype` | - | 0.23.1 |
| `cachetools` | - | 8.0.2 |
| `caio` | - | 0.12.10 |
| `certifi` | 2026.10.23 | 2026.11.20 |
| `cffi` | - | 2.1.1 |
| `charset-normalizer` | 3.5.2 | 3.5.3 |
| `click` | 8.5.0 | 8.5.1 |
| `cloudpickle` | 3.1.2 | 3.1.3 |
| `cryptography` | - | 50.0.2 |
| `cycler` | 0.12.1 | - |
| `cyclopts` | - | 5.5.3 |
| `deepmerge` | 4.0.0 | - |
| `dill` | 0.4.1 | - |
| `dnspython` | - | 2.9.2 |
| `docstring-parser` | - | 0.18.0 |
| `durationpy` | - | 0.12 |
| `email-validator` | - | 2.4.0 |
| `exceptiongroup` | - | 1.3.2 |
| `fastapi` | - | 0.165.0 |
| `fastmcp` | - | 4.2.6 |
| `fastmcp-slim` | - | 4.2.6 |
| `fonttools` | 4.68.0 | - |
| `frozenlist` | - | 1.8.0 |
| `griffelib` | - | 2.4.1 |
| `h5netcdf` | 1.8.2 | 1.8.3 |
| `hera` | - | 7.2.0 |
| `httpcore` | - | 1.0.9 |
| `httpcore2` | 2.16.0 | 2.16.2 |
| `httpx` | - | 0.29.0 |
| `httpx2` | 2.16.0 | 2.16.2 |
| `joserfc` | - | 1.8.0 |
| `jsonref` | - | 1.1.0 |
| `jsonschema-path` | - | 0.5.0 |
| `kiwisolver` | 1.5.1 | - |
| `kubernetes` | - | 37.0.3 |
| `libroadrunner` | 2.12.0.dev700 | 2.12.0.dev724 |
| `markdown` | 3.11.2 | 3.11.3 |
| `markdown-it-py` | 4.2.0 | 4.3.0 |
| `matplotlib` | 3.11.2 | - |
| `mcp` | - | 2.3.0 |
| `mcp-types` | - | 2.3.0 |
| `multidict` | - | 7.2.1 |
| `multiprocess` | 0.70.19 | - |
| `narwhals` | 2.28.0 | 2.29.0 |
| `numpy` | 2.5.4 | 2.5.5 |
| `oauthlib` | - | 4.0.1 |
| `openapi-pydantic` | - | 0.6.0 |
| `opentelemetry-api` | - | 1.45.2 |
| `packaging` | 26.3 | 26.4 |
| `pandas` | 3.1.0 | 3.1.1 |
| `pathable` | - | 0.6.0 |
| `pkdb` | 0.12.19 | 0.12.20 |
| `pkpdsim` | 0.31.0 | 0.48.0 |
| `pkpdutils` | 1.7.0 | 2.0.1 |
| `pkpdutils-core` | 0.6.0 | 0.7.1 |
| `platformdirs` | 4.14.3 | 4.14.8 |
| `propcache` | - | 0.5.4 |
| `py-key-value-aio` | - | 0.5.0 |
| `pycparser` | - | 3.12 |
| `pydantic` | 2.14.2 | 2.14.4 |
| `pydantic-core` | 2.50.2 | 2.50.5 |
| `pydantic-settings` | - | 2.16.3 |
| `pyjwt` | - | 2.15.1 |
| `pymdown-extensions` | 12.3 | 13.1.2 |
| `pymetadata` | 0.8.3 | 0.9.2 |
| `pymetadata-core` | - | 0.4.0 |
| `pyparsing` | 3.3.3 | - |
| `pyperclip` | - | 1.11.0 |
| `python-dotenv` | - | 1.2.4 |
| `python-multipart` | - | 0.0.34 |
| `pywin32` | - | 312 |
| `pyyaml` | 6.0.3 | 6.0.4 |
| `requests-oauthlib` | - | 2.0.0 |
| `rich-rst` | - | 2.2.0 |
| `salib` | 1.6.0 | - |
| `sbmlode` | 0.3.2 | - |
| `sbmlsim` | 0.34.0 | 0.58.0 |
| `sbmlsim-core` | 0.13.0 | 0.46.0 |
| `sbmlutils` | 0.17.2 | 0.19.1 |
| `seaborn` | 0.13.2 | - |
| `shellingham` | - | 1.5.4 |
| `simrun` | - | 0.3.2 |
| `sse-starlette` | - | 3.7.1 |
| `starlette` | - | 1.10.0 |
| `threadpoolctl` | 3.7.0 | 3.8.0 |
| `tomlkit` | - | 0.15.3 |
| `typer` | - | 0.29.3 |
| `typing-inspection` | 0.4.4 | 0.4.5 |
| `typst` | 0.15.0 | 0.15.2 |
| `uncalled-for` | - | 0.6.2 |
| `uvicorn` | - | 0.54.0 |
| `watchfiles` | - | 1.3.0 |
| `websocket-client` | - | 1.9.2 |
| `websockets` | - | 17.4 |
| `yarl` | - | 1.25.1 |
| `zensical` | 0.0.74 | 0.1.3 |
| `zensical-ui` | 0.0.41 | 0.0.43 |

</details>

### Data

No changes.

### Analysis

#### Models

- `hctz_body.xml`: changed values `Ka_dis_hctz` 1.46649 → 1.52258, `Kp_hctz` 1.36016 → 1.37478, `ftissue_hctz` 0.0317693 → 0.0296173, `ka_hctz` 0.307841 → 0.304821
- `hctz_body_flat.xml`: changed values `FLUID__E50_hctz_nacl` 7.47395e-05 → 7.44909e-05, `FLUID__Emax_hctz_cl` 0.511521 → 0.510123, `FLUID__Emax_hctz_na` 1.82023 → 1.81903, `FLUID__f_ECF_start` 0.999841 → 0.999841, `FLUID__k_cl` 0.0037605 → 0.00376562, `FLUID__k_na` 0.000658006 → 0.00065803, `KI__HCTZUP_k` 0.362349 → 0.362307, `Ka_dis_hctz` 1.46649 → 1.52258, `Kp_hctz` 1.36016 → 1.37478, `MU__kps_hctz` 0.0215555 → 0.0217902, `ftissue_hctz` 0.0317693 → 0.0296173, `ka_hctz` 0.307841 → 0.304821
- `hctz_fluid.xml`: changed values `E50_hctz_nacl` 7.47395e-05 → 7.44909e-05, `Emax_hctz_cl` 0.511521 → 0.510123, `Emax_hctz_na` 1.82023 → 1.81903, `f_ECF_start` 0.999841 → 0.999841, `k_cl` 0.0037605 → 0.00376562, `k_na` 0.000658006 → 0.00065803

#### Experiments

No changes.

#### Fits

- `PD`: `PD_20261110_084942__d8038` → `PD_20261125_184142__0bd7f`, moved `FLUID__E50_hctz_nacl` 7.47395e-05 → 7.44909e-05, `FLUID__Emax_hctz_cl` 0.511521 → 0.510123, `FLUID__Emax_hctz_na` 1.82023 → 1.81903, `FLUID__k_cl` 0.0037605 → 0.00376562, `FLUID__k_na` 0.000658006 → 0.00065803
- `PK`: `PK_20261110_080555__bb639` → `PK_20261125_173251__e3e47`, moved `KI__HCTZUP_k` 0.362349 → 0.362307, `Ka_dis_hctz` 1.46649 → 1.52258, `Kp_hctz` 1.36016 → 1.37478, `MU__kps_hctz` 0.0215555 → 0.0217902, `ftissue_hctz` 0.0317693 → 0.0296173, `ka_hctz` 0.307841 → 0.304821

## Release notes for hctz-model 0.11.0

Made from pkdb_models 1044679e44 with pkpdsim 0.31.0.

App: <https://matthiaskoenig.github.io/hctz-model/hctz_app.html>

The changes since 0.10.0.

### Core libraries

pkpdsim 0.11.0 → 0.31.0 (latest 5 of 198):

- **The readouts of a model figure** ([#216](https://github.com/matthiaskoenig/pkpdsim/pull/216), [#218](https://github.com/matthiaskoenig/pkpdsim/pull/218)).
- **The whole-body cardiovascular circulation** ([#208](https://github.com/matthiaskoenig/pkpdsim/issues/208)).
- **Liver lobe simulations** ([#209](https://github.com/matthiaskoenig/pkpdsim/issues/209)).
- **The interactive examples of the circulation and the lobes in the documentation**.
- **A concentration readout of the sidecar names the selection which gives a concentration** ([#219](https://github.com/matthiaskoenig/pkpdsim/pull/219)).

sbmlsim 0.13.0 → 0.34.0 (latest 5 of 167):

- **The panels of a figure take the knobs of their page** ([#587](https://github.com/matthiaskoenig/sbmlsim/pull/587)).
- **A page driven by a figure is a dashboard** ([#586](https://github.com/matthiaskoenig/sbmlsim/pull/586)).
- **The page of an app is as wide as the screen, a page of panels keeps its reading width** ([#586](https://github.com/matthiaskoenig/sbmlsim/pull/586)).
- **The notices of the components are read where a reader looks for them** ([#586](https://github.com/matthiaskoenig/sbmlsim/pull/586)).
- **A frozen run never pushes a legend entry out of its plot** ([#586](https://github.com/matthiaskoenig/sbmlsim/pull/586), [sbmlsim-web #13](https://github.com/matthiaskoenig/sbmlsim-web/pull/13)).

sbmlutils 0.17.0 → 0.17.2 (latest 5 of 12):

- `flatten_sbml` and `flatten_sbml_doc` no longer validate the comp model unless asked.
- a document with errors from reading it is refused before the flattening, and an error which libsbml's converter only logs, e.g. a replaced element, port or deletion it cannot resolve, now fails the flattening instead of being dropped in silence (#522)
- `ValidationOptions(comp_flat_model=False)` skips the check of the flat model when a comp document is validated: libsbml flattens a copy of a comp document and checks the flat model (`CompFlatModelNotValid`), which a workflow that flattens the model and validates the flat model anyway does twice.
- the rest of the validation time of a comp model with many model definitions is libsbml checking every model definition in a copy of the whole document, which is quadratic in their number, reported as [sbmlteam/libsbml#505](https://github.com/sbmlteam/libsbml/issues/505)
- `requests>=2.33.0` instead of `requests>=2.32.4`: requests before 2.33.0 extracts a file of a zip archive in `extract_zipped_paths` to a predictable path in the temporary directory and reuses a file which already exists there (GHSA-gc5v-m9x4-r6x2, CVE-2026-25645).

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `libroadrunner` | 2.11.0 | 2.12.0.dev700 |
| `numpy` | 2.5.3 | 2.5.4 |
| `pandas` | 3.0.6 | 3.1.0 |
| `petab` | 0.9.0 | 0.10.0 |
| `pillow` | 12.3.0 | 13.0.0 |
| `pint` | 0.26.1 | 0.26.2 |
| `pkpdsim` | 0.11.0 | 0.31.0 |
| `pkpdutils` | 1.3.0 | 1.7.0 |
| `pymetadata` | 0.8.1 | 0.8.3 |
| `sbmlode` | 0.3.0 | 0.3.2 |
| `sbmlsim` | 0.13.0 | 0.34.0 |
| `sbmlutils` | 0.17.0 | 0.17.2 |

38 other packages changed.

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `antimony` | 3.1.3 | 3.3.0 |
| `anyio` | - | 4.16.0 |
| `backoff` | 2.2.1 | - |
| `certifi` | 2026.10.19 | 2026.10.23 |
| `chardet` | 7.6.0 | - |
| `colorbrewer` | 0.3 | - |
| `colour` | 0.1.5 | - |
| `decorator` | 5.3.1 | - |
| `deepmerge` | 3.0.1 | 4.0.0 |
| `fastexcel` | - | 0.21.0 |
| `fonttools` | 4.66.1 | 4.68.0 |
| `h11` | - | 0.16.0 |
| `h5netcdf` | 1.8.1 | 1.8.2 |
| `hdf5plugin` | - | 7.1.0 |
| `httpcore2` | - | 2.16.0 |
| `httpx2` | - | 2.16.0 |
| `httpx2-jsfetch` | - | 1.0 |
| `igraph` | 1.0.0 | - |
| `libroadrunner` | 2.11.0 | 2.12.0.dev700 |
| `markdown` | 3.11 | 3.11.2 |
| `narwhals` | 2.26.0 | 2.28.0 |
| `networkx` | 3.7 | - |
| `numpy` | 2.5.3 | 2.5.4 |
| `pandas` | 3.0.6 | 3.1.0 |
| `petab` | 0.9.0 | 0.10.0 |
| `pillow` | 12.3.0 | 13.0.0 |
| `pint` | 0.26.1 | 0.26.2 |
| `pkdb` | - | 0.12.19 |
| `pkpdsim` | 0.11.0 | 0.31.0 |
| `pkpdutils` | 1.3.0 | 1.7.0 |
| `pkpdutils-core` | - | 0.6.0 |
| `platformdirs` | 4.12.4 | 4.14.3 |
| `polars` | - | 1.44.2 |
| `polars-runtime-32` | - | 1.44.2 |
| `py4cytoscape` | 1.13.0 | - |
| `pydantic` | 2.14.1 | 2.14.2 |
| `pydantic-core` | 2.50.1 | 2.50.2 |
| `pymdown-extensions` | 12.1 | 12.3 |
| `pymetadata` | 0.8.1 | 0.8.3 |
| `python-dateutil` | 2.9.0.post0 | 4.0.0 |
| `sbmlode` | 0.3.0 | 0.3.2 |
| `sbmlsim` | 0.13.0 | 0.34.0 |
| `sbmlsim-core` | - | 0.13.0 |
| `sbmlutils` | 0.17.0 | 0.17.2 |
| `six` | 1.17.0 | - |
| `texttable` | 1.7.0 | - |
| `truststore` | - | 0.10.5 |
| `tzdata` | 2026.5 | 2026.6 |
| `zensical` | 0.0.70 | 0.0.74 |
| `zensical-ui` | - | 0.0.41 |

</details>

### Data

- Changed: `aliskiren/Vaidyanathan2006`, `canagliflozin/Devineni2014`, `enalapril/Niopas2004`, `hydrochlorothiazide/Anderson1961`, `hydrochlorothiazide/Azumaya1990`, `hydrochlorothiazide/Barbhaiya1982`, `hydrochlorothiazide/Barbhaiya1982a`, `hydrochlorothiazide/Beermann1976`, `hydrochlorothiazide/Beermann1977a`, `hydrochlorothiazide/Beermann1979`, `hydrochlorothiazide/Dussol2005`, `hydrochlorothiazide/Ernst2006`, `hydrochlorothiazide/Giudicelli1987`, `hydrochlorothiazide/Heise2015`, `hydrochlorothiazide/Howes1991`, `hydrochlorothiazide/Hsiao2015`, `hydrochlorothiazide/Hunninghake1986`, `hydrochlorothiazide/Januszewicz1959`, `hydrochlorothiazide/Jeon2012`, `hydrochlorothiazide/Jordo1979`, `hydrochlorothiazide/Knauf1995`, `hydrochlorothiazide/Niemeyer1983`, `hydrochlorothiazide/Nilsen1989`, `hydrochlorothiazide/Patel1984`, `hydrochlorothiazide/Ripley2000`, `hydrochlorothiazide/Weir1998`, `hydrochlorothiazide/Williams1982`, `lisinopril/Koytchev2004`

### Analysis

#### Models

- `hctz_body.xml`: added 1 species, 1 reaction, 221 parameters; removed 17 species, 26 reactions, 58 parameters; changed values `BW` 75 → 73, `BW_ref` 75 → 73, `HEIGHT` 170 → 176, `Ka_dis_hctz` 1.30141 → 1.46649, `Kp_hctz` 2.36426 → 1.36016, `ftissue_hctz` 0.0637161 → 0.0317693
- `hctz_body_flat.xml`: added 59 species, 107 reactions, 324 parameters; removed 17 species, 31 reactions, 66 parameters; changed values `BW` 75 → 73, `BW_ref` 75 → 73, `HEIGHT` 170 → 176, `Ka_dis_hctz` 1.30141 → 1.46649, `Kp_hctz` 2.36426 → 1.36016, `ftissue_hctz` 0.0637161 → 0.0317693
- `hctz_fluid.xml`: added 7 parameters; removed 1 species; changed values `E50_hctz_nacl` 8.61825e-05 → 7.47395e-05, `Emax_hctz_cl` 0.45749 → 0.511521, `Emax_hctz_na` 1.72545 → 1.82023, `k_cl` 0.00370717 → 0.0037605, `k_na` 0.00067665 → 0.000658006
- `hctz_intestine.xml`: removed
- `hctz_kidney.xml`: removed

#### Experiments

No changes.

#### Fits

- `PD`: `PD_20261017_030352__10c1d` → `PD_20261110_084942__d8038`, moved `E50_hctz_nacl` 8.61825e-05 → none, `Emax_hctz_cl` 0.45749 → none, `Emax_hctz_na` 1.72545 → none, `FLUID__E50_hctz_nacl` none → 7.47395e-05, `FLUID__Emax_hctz_cl` none → 0.511521, `FLUID__Emax_hctz_na` none → 1.82023, `FLUID__k_cl` none → 0.0037605, `FLUID__k_na` none → 0.000658006, `k_cl` 0.00370717 → none, `k_na` 0.00067665 → none
- `PK`: `PK_20261017_025702__4167a` → `PK_20261110_080555__bb639`, moved `GU__HCTZABS_k` 0.00507166 → none, `KI__HCTZEX_f` 3.23773 → none, `KI__HCTZUP_k` none → 0.362349, `Ka_dis_hctz` 1.30141 → 1.46649, `Kp_hctz` 2.36426 → 1.36016, `MU__kps_hctz` none → 0.0215555, `ftissue_hctz` 0.0637161 → 0.0317693, `ka_hctz` none → 0.307841

## Release notes for hctz-model 0.10.0

Made from pkdb_models 3a0b49144b with pkpdsim 0.11.0.

The changes since 0.9.2.

### Core libraries

pkpdsim 0.9.4 → 0.11.0 (latest 5 of 20):

- pkpdsim requires `sbmlsim>=0.13.0,<0.14` (was `>=0.12.0,<0.13`), and the lock of the development environment has sbmlsim 0.13.0 ([release notes of 0.12.1](https://github.com/matthiaskoenig/sbmlsim/releases/tag/0.12.1), [of 0.13.0](https://github.com/matthiaskoenig/sbmlsim/releases/tag/0.13.0)).
- **The experiments of a run run in a pool of processes.**
- **The start and the end of every point of a scan.**
- **Bands of draws with their own time points.**
- **The non-compartmental analysis of a scan at once.**

sbmlsim 0.10.0 → 0.13.0 (latest 5 of 42):

- **The experiments of a run run in a pool of worker processes** ([#387](https://github.com/matthiaskoenig/sbmlsim/pull/387)).
- **A figure of the serializer is saved without a second drawing** ([#388](https://github.com/matthiaskoenig/sbmlsim/pull/388)).
- **Formulas are parsed without importing the package petab** ([#389](https://github.com/matthiaskoenig/sbmlsim/pull/389)).
- **The points of a PK observable are analysed in padded groups** ([#390](https://github.com/matthiaskoenig/sbmlsim/pull/390)).
- **The derived units of a model are matched without `areIdentical` of libsbml** ([#383](https://github.com/matthiaskoenig/sbmlsim/pull/383)).

sbmlutils 0.16.0 → 0.17.0 (latest 5 of 24):

- `certifi>=2026.10.19` is a dependency: sbmlutils reaches the network through requests, which verifies with the CA bundle of certifi, and certifi 2026.10.19 removes the distrusted emSign root (GHSA-6q48-6c7w-9gw2) (#510)
- continuous integration, the documentation and the release are built with uv 0.13.4, whose bundled CA store removes the emSign root (GHSA-hq85-5cpj-mr62) (#510)
- model creation returns immutable, grouped construction diagnostics separately from the final validation; the opt-in `strict=True` rejects reported input losses, failed checked libSBML operations and undeclared targets of rules and initial assignments before writing, preserving an existing output file; the default continues to create missing target parameters; `ConstructionError` exposes the findings, annotation resources retained verbatim are informational (#509)
- the SBML parser reports grouped known round-trip losses through `Model.preservation_diagnostics`; factory results carry them independently from the construction and validation findings, also after merging models; the opt-in `strict_preservation=True` of parsing or model creation raises `PreservationError`, and a strict write rejects known source losses before touching its destination; default parsing and writing remain permissive (#509)
- `FactoryResult.validation` exposes the validation result of the final file, after annotations; `create_model(raise_on_error=True)` raises on validation errors while leaving the file available for diagnosis (#509)

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `libroadrunner` | 2.10.0 | 2.11.0 |
| `pkpdsim` | 0.9.4 | 0.11.0 |
| `sbmlsim` | 0.10.0 | 0.13.0 |
| `sbmlutils` | 0.16.0 | 0.17.0 |

6 other packages changed.

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `certifi` | 2026.7.22 | 2026.10.19 |
| `libroadrunner` | 2.10.0 | 2.11.0 |
| `libsbgnpy` | 0.7.0 | - |
| `pkpdsim` | 0.9.4 | 0.11.0 |
| `plotly` | 7.1.0 | - |
| `pydantic` | 2.14.0 | 2.14.1 |
| `pydantic-core` | 2.50.0 | 2.50.1 |
| `sbmlsim` | 0.10.0 | 0.13.0 |
| `sbmlutils` | 0.16.0 | 0.17.0 |
| `xsdata` | 26.2 | - |

</details>

### Data

- Added: `enalapril/Niopas2004`
- Removed: `enalapril/Niopas2011`

### Analysis

#### Models

- `hctz_body.xml`: changed, with the same species, reactions and parameter values
- `hctz_body_flat.xml`: changed, with the same species, reactions and parameter values
- `hctz_fluid.xml`: changed, with the same species, reactions and parameter values
- `hctz_intestine.xml`: changed, with the same species, reactions and parameter values
- `hctz_kidney.xml`: changed, with the same species, reactions and parameter values

#### Experiments

- Added: `Niopas2004`
- Removed: `Niopas2011`

#### Fits

No changes.

## Release notes for hctz-model 0.9.2

Made from pkdb_models 8653b01de0 with pkpdsim 0.9.4.

The changes since 0.9.1.

### Core libraries

pkpdsim 0.9.2 → 0.9.4:

- `PKPDSimulationExperiment` does not declare `Mr`, the molecular weights of the substances.
- A curve over the values of a dimension of its scan (`x = <dimension>.<target>`, e.g. the net sodium at 12 hr over the scanned renal function of HCTZ Knauf1995 Fig3) becomes the band of the quantiles of the draws with the median, as a curve over the time.
- A curve over another variable of its task, which differs between the draws (e.g. the blood pressure over the HCTZ concentration of the dose dependency), has no common x for the quantiles of a band.

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.9.2 | 0.9.4 |

1 other package changed.

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.9.2 | 0.9.4 |
| `zensical` | 0.0.69 | 0.0.70 |

</details>

### Data

No changes.

### Analysis

#### Models

- `hctz_body.xml`: changed, with the same species, reactions and parameter values
- `hctz_body_flat.xml`: changed, with the same species, reactions and parameter values
- `hctz_fluid.xml`: changed, with the same species, reactions and parameter values
- `hctz_intestine.xml`: changed, with the same species, reactions and parameter values
- `hctz_kidney.xml`: changed, with the same species, reactions and parameter values

#### Experiments

No changes.

#### Fits

No changes.

## Release notes for hctz-model 0.9.1

Made from pkdb_models 1bdb95b16f with pkpdsim 0.9.2.

The changes since 0.9.0.

### Core libraries

pkpdsim 0.9.1 → 0.9.2:

- The CI workflow of a release puts `libpython` on the library search path before the dependencies are installed.

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.9.1 | 0.9.2 |

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `pkpdsim` | 0.9.1 | 0.9.2 |

</details>

### Data

No changes.

### Analysis

#### Models

- `hctz_body.xml`: changed, with the same species, reactions and parameter values
- `hctz_body_flat.xml`: changed, with the same species, reactions and parameter values
- `hctz_fluid.xml`: changed, with the same species, reactions and parameter values
- `hctz_intestine.xml`: changed, with the same species, reactions and parameter values
- `hctz_kidney.xml`: changed, with the same species, reactions and parameter values

#### Experiments

No changes.

#### Fits

No changes.

## Release notes for hctz-model 0.9.0

Made from pkdb_models d5a099d3c5 with pkpdsim 0.9.1.

The changes since 0.7.1.

### Core libraries

pkpdsim 0.9.1: not used by the previous release.

sbmlsim 0.4.0 → 0.10.0 (latest 5 of 386):

- **Fit reports write the methods, the provenance and the references as HTML, Typst/PDF and LaTeX** ([#336](https://github.com/matthiaskoenig/sbmlsim/issues/336), [#342](https://github.com/matthiaskoenig/sbmlsim/pull/342)).
- **The building blocks of the reports** are public: `sbmlsim.report.document` and its renderers (sections, paragraphs with inline math, code, citations, equations, tables which break across pages, figures; HTML, Typst and LaTeX), `sbmlsim.report.references` (the bundled `references.bib` and the IEEE style `references.csl` of the CSL project, CC BY-SA 3.0, adapted to print the version note: the license of the package is `MIT AND CC-BY-SA-3.0`), `sbmlsim.fit.methods` (the methods text written from the settings, the optimizer, the analyses and the provenance; only what the fit used appears, an unknown setting raises `UnsupportedSetting`) and `sbmlsim.fit.report_document` (the tables of the results and the figures).
- **Callers describe their fits**: `FitParameter.description`, `FitDefinition.description` and `ReportContext` (title, description, descriptions of the parameters, notes), which `report_cli(context=...)` takes, and `report_from_records`, the report of stored fit records; `FisherInformation.from_dict`.
- **The provenance of a fit hashes the data files without the python files and the caches**, with checksum keys which do not depend on the platform (the provenance commit of the branch of #337 which #337 did not contain).
- **Fit results carry their provenance** ([#334](https://github.com/matthiaskoenig/sbmlsim/issues/334), [#337](https://github.com/matthiaskoenig/sbmlsim/pull/337)).

sbmlutils 0.9.6 → 0.16.0 (latest 5 of 236):

- `Interpolation.drive` drives a parameter, species or compartment of an existing model with the interpolated data, in place; x is the time or a quantity of the model, `targets` maps a column to the element it drives (#16, #500)
- `Interpolation.drive_comp` drives a model through a comp model which references the original, or embeds it with `embed=True`; flattened it simulates as the model driven in place (#16, #500)
- `Interpolation.assignment_rules` gives the interpolation as assignment rules of a model definition (#16, #500)
- linear and cubic spline interpolation hold the first value before and the last value after the data, instead of `0.0` (#16, #500)
- data which cannot be interpolated raises a `ValueError` instead of a warning: fewer than 2 columns or data points (3 for the cubic spline), column names which are not strings or repeat, a first column which is not an SBML id, a column which is not numeric, a missing or infinite value, x which repeats (#16, #500)

### Libraries

| Package | Previous | New |
| --- | --- | --- |
| `libsbgnpy` | - | 0.7.0 |
| `pkpdsim` | - | 0.9.1 |
| `pkpdutils` | - | 1.3.0 |
| `plotly` | 6.5.1 | 7.1.0 |
| `pymetadata` | 0.5.10 | 0.8.1 |
| `sbmlode` | - | 0.3.0 |
| `sbmlsim` | 0.4.0 | 0.10.0 |
| `sbmlutils` | 0.9.6 | 0.16.0 |
| `scikit-learn` | 1.8.0 | 1.9.1 |
| `typst` | 0.14.5 | 0.15.0 |

110 other packages changed.

<details>
<summary>All changed packages</summary>

| Package | Previous | New |
| --- | --- | --- |
| `altair` | 6.0.0 | - |
| `annotated-doc` | 0.0.4 | - |
| `annotated-types` | 0.7.0 | 0.8.0 |
| `antimony` | 3.1.1 | 3.1.3 |
| `anyio` | 4.12.1 | - |
| `asttokens` | 3.0.1 | - |
| `attrs` | 25.4.0 | 26.1.0 |
| `bottleneck` | 1.6.0 | - |
| `certifi` | 2026.1.4 | 2026.7.22 |
| `chardet` | 5.2.0 | 7.6.0 |
| `charset-normalizer` | 3.4.4 | 3.5.2 |
| `click` | 8.3.1 | 8.5.0 |
| `cloudpickle` | - | 3.1.2 |
| `coloredlogs` | 15.0.1 | - |
| `contourpy` | 1.3.3 | 1.4.0 |
| `decorator` | 5.2.1 | 5.3.1 |
| `deepmerge` | - | 3.0.1 |
| `depinfo` | 2.2.0 | - |
| `dill` | 0.4.0 | 0.4.1 |
| `elementpath` | 5.1.0 | - |
| `executing` | 2.2.1 | - |
| `fastapi` | 0.128.0 | - |
| `fastobo` | 0.14.1 | - |
| `fonttools` | 4.61.1 | 4.66.1 |
| `google-auth` | 2.47.0 | - |
| `google-auth-oauthlib` | 1.2.2 | - |
| `gspread` | 5.12.4 | - |
| `gspread-pandas` | 3.3.0 | - |
| `h11` | 0.16.0 | - |
| `h5netcdf` | - | 1.8.1 |
| `h5py` | - | 3.16.0 |
| `humanfriendly` | 10.0 | - |
| `idna` | 3.11 | 3.20 |
| `ipython` | 9.9.0 | - |
| `ipython-pygments-lexers` | 1.1.1 | - |
| `jedi` | 0.19.2 | - |
| `joblib` | 1.5.3 | 1.6.0 |
| `kiwisolver` | 1.4.9 | 1.5.1 |
| `latex2mathml` | - | 3.81.1 |
| `libroadrunner` | 2.9.2 | 2.10.0 |
| `libsbgnpy` | - | 0.7.0 |
| `lxml` | 6.0.2 | 6.1.3 |
| `markdown` | - | 3.11 |
| `markdown-it-py` | 4.0.0 | 4.2.0 |
| `markupsafe` | 3.0.3 | 3.0.4 |
| `matplotlib` | 3.10.8 | 3.11.2 |
| `matplotlib-inline` | 0.2.1 | - |
| `multiprocess` | 0.70.18 | 0.70.19 |
| `narwhals` | 2.15.0 | 2.26.0 |
| `networkx` | 3.6.1 | 3.7 |
| `numpy` | 2.4.1 | 2.5.3 |
| `oauthlib` | 3.3.1 | - |
| `packaging` | 25.0 | 26.3 |
| `pandas` | 2.3.3 | 3.0.6 |
| `parso` | 0.8.5 | - |
| `pathspec` | - | 1.1.1 |
| `patsy` | 1.0.2 | - |
| `petab` | 0.8.1 | 0.9.0 |
| `pexpect` | 4.9.0 | - |
| `pillow` | 12.1.0 | 12.3.0 |
| `pint` | 0.25.2 | 0.26.1 |
| `pkdb-analysis` | 0.3.1 | - |
| `pkpdsim` | - | 0.9.1 |
| `pkpdutils` | - | 1.3.0 |
| `platformdirs` | 4.5.1 | 4.12.4 |
| `plotly` | 6.5.1 | 7.1.0 |
| `prompt-toolkit` | 3.0.52 | - |
| `pronto` | 2.7.2 | - |
| `psutil` | 7.2.1 | - |
| `ptyprocess` | 0.7.0 | - |
| `pure-eval` | 0.2.3 | - |
| `py4cytoscape` | 1.12.0 | 1.13.0 |
| `pyasn1` | 0.6.1 | - |
| `pyasn1-modules` | 0.4.2 | - |
| `pydantic` | 2.12.5 | 2.14.0 |
| `pydantic-core` | 2.41.5 | 2.50.0 |
| `pydoe` | 0.3.8 | - |
| `pygments` | 2.19.2 | 2.21.0 |
| `pymdown-extensions` | - | 12.1 |
| `pymetadata` | 0.5.10 | 0.8.1 |
| `pyparsing` | 3.3.1 | 3.3.3 |
| `pyreadline3` | 3.5.4 | - |
| `python-libnuml` | 1.1.7 | - |
| `python-libsbml` | 5.21.0 | 5.21.2 |
| `python-libsedml` | 2.0.33 | - |
| `python-multipart` | 0.0.21 | - |
| `pytz` | 2025.2 | - |
| `requests` | 2.32.5 | 2.34.2 |
| `requests-oauthlib` | 2.0.0 | - |
| `rich` | 14.2.0 | 15.0.0 |
| `rpds-py` | 0.30.0 | 2026.9.1 |
| `rsa` | 4.9.1 | - |
| `salib` | 1.5.2 | 1.6.0 |
| `sbmlmath` | - | 0.4.1 |
| `sbmlode` | - | 0.3.0 |
| `sbmlsim` | 0.4.0 | 0.10.0 |
| `sbmlutils` | 0.9.6 | 0.16.0 |
| `scikit-learn` | 1.8.0 | 1.9.1 |
| `scipy` | 1.17.0 | 1.18.1 |
| `setproctitle` | 1.3.7 | - |
| `setuptools` | 80.9.0 | - |
| `stack-data` | 0.6.3 | - |
| `starlette` | 0.50.0 | - |
| `statsmodels` | 0.14.6 | - |
| `threadpoolctl` | 3.6.0 | 3.7.0 |
| `tomli` | - | 2.5.0 |
| `traitlets` | 5.14.3 | - |
| `typing-extensions` | 4.15.0 | 4.16.0 |
| `typing-inspection` | 0.4.2 | 0.4.4 |
| `typst` | 0.14.5 | 0.15.0 |
| `tzdata` | 2025.3 | 2026.5 |
| `urllib3` | 2.6.3 | 2.8.0 |
| `uvicorn` | 0.40.0 | - |
| `wcwidth` | 0.2.14 | - |
| `xarray` | 2025.12.0 | 2026.9.0 |
| `xlsxwriter` | 3.2.9 | - |
| `xmlschema` | 4.3.0 | - |
| `xmltodict` | 1.0.2 | 1.0.4 |
| `xsdata` | - | 26.2 |
| `zensical` | - | 0.0.69 |

</details>

### Data

- Added: `hydrochlorothiazide/Ernst2006`
- Removed: `hydrochlorothiazide/Beerman1976`
- Changed: `hydrochlorothiazide/Anderson1961`, `hydrochlorothiazide/Azumaya1990`, `hydrochlorothiazide/Barbhaiya1982`, `hydrochlorothiazide/Beermann1976`, `hydrochlorothiazide/Beermann1977a`, `hydrochlorothiazide/Dussol2005`, `hydrochlorothiazide/Hunninghake1986`, `hydrochlorothiazide/Januszewicz1959`, `hydrochlorothiazide/Jeon2012`, `hydrochlorothiazide/Jordo1979`, `hydrochlorothiazide/Knauf1995`, `hydrochlorothiazide/Nilsen1989`, `hydrochlorothiazide/Patel1984`, `hydrochlorothiazide/Ripley2000`, `hydrochlorothiazide/Weir1998`, `hydrochlorothiazide/Williams1982`

### Analysis

#### Models

- `hctz_body.xml`: added 5 parameters; removed 6 parameters; changed values `E50_hctz_nacl` 0.000157686 → 8.61825e-05, `Emax_hctz_cl` 1.0073 → 0.45749, `Emax_hctz_na` 1.85461 → 1.72545, `Ka_dis_hctz` 0.351813 → 1.30141, `Kp_hctz` 0.999728 → 2.36426, `f_GFR_Qki` 151 → 76.3105, `ftissue_hctz` 0.246144 → 0.0637161, `k_cl` 0.00300248 → 0.00370717, `k_na` 0.000645997 → 0.00067665
- `hctz_body_flat.xml`: added 1 reaction, 7 parameters; removed 1 species, 1 reaction, 8 parameters; changed values `E50_hctz_nacl` 0.000157686 → 8.61825e-05, `Emax_hctz_cl` 1.0073 → 0.45749, `Emax_hctz_na` 1.85461 → 1.72545, `GU__F_hctz_abs` 0.612131 → 0.7, `GU__HCTZABS_k` 0.0204138 → 0.00507166, `Ka_dis_hctz` 0.351813 → 1.30141, `Kp_hctz` 0.999728 → 2.36426, `f_GFR_Qki` 151 → 76.3105, `ftissue_hctz` 0.246144 → 0.0637161, `k_cl` 0.00300248 → 0.00370717, `k_na` 0.000645997 → 0.00067665
- `hctz_fluid.xml`: added 3 parameters; removed 1 parameter; changed values `E50_hctz_nacl` 0.000157686 → 8.61825e-05, `Emax_hctz_cl` 1.0073 → 0.45749, `Emax_hctz_na` 1.85461 → 1.72545, `k_cl` 0.00300248 → 0.00370717, `k_na` 0.000645997 → 0.00067665
- `hctz_intestine.xml`: added 1 reaction, 2 parameters; removed 1 species, 1 reaction; changed values `F_hctz_abs` 0.612131 → 0.7, `HCTZABS_k` 0.0204138 → 0.00507166
- `hctz_kidney.xml`: added 1 parameter; removed 2 parameters

#### Experiments

- Added: `BloodPressureExperiment`

#### Fits

- `PD`: `PD_20261017_030352__10c1d`, no fit record in the previous release
- `PK`: `PK_20261017_025702__4167a`, no fit record in the previous release

## Release notes for hctz-model v0.7.1

We are pleased to release a new version of the hctz-model including the following changes:

- consistent color assignment in figures
- fixes for running code

Your hctz-model team

## Release notes for hctz-model v0.7.0

We are pleased to release a new version of the hctz-model including the 
following changes:

- model changes for preprint
- updated parameter optimization

Your hctz-model team

## Release notes for hctz-model v0.6.0

We are pleased to release a new version of the hctz-model including the 
following changes:

- major model improvements

Your hctz-model team

## Release notes for hctz-model v0.5.1

We are pleased to release a new version of the hctz-model including the 
following changes:

- initial model release
- fixed dois

Your hctz-model team

## Release notes for hctz-model v0.5.0

We are pleased to release a new version of the hctz-model including the 
following changes:

- initial model release

Your hctz-model team

