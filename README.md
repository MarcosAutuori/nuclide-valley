# Nuclide Valley

A scientific and educational project to create a three-dimensional topographic representation of nuclear stability based on nuclide half-lives.

## Objective

- Horizontal X-axis: mass number (A).
- Horizontal Y-axis: atomic number (Z).
- Height: a monotonically decreasing logarithmic transformation of nuclear half-life.
- Stable nuclides and those with half-lives comparable to or greater than the age of the Universe: zero height.
- Nuclides with the shortest half-lives: maximum height.
- Blender modeling will focus exclusively on the half-life valley.

## Development Workflow

1. Collect raw data and preserve its provenance.
2. Normalize and validate nuclear data.
3. Calculate heights and geometric parameters.
4. Build and test meshes using Blender running in Google Colab.
5. Optimize and document the results.

Initial sources: [IAEA LiveChart](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=all) and [NNDC NuDat](https://www.nndc.bnl.gov/nudat3/).

## CSV Conventions

- Encoding: UTF-8.
- Field separator: comma.
- Decimal separator: period (US English convention).
- Text delimiter: double quotation marks.
- Scientific notation: `2.5e-12`.
- Missing data: empty fields.
- Column names: English.

## IAEA LiveChart Data Collection

### Source and provenance

- **Provider:** International Atomic Energy Agency (IAEA), Nuclear Data Section (NDS), Vienna, Austria.
- **Database:** [LiveChart of Nuclides](https://www-nds.iaea.org/relnsd/vcharthtml/VChartHTML.html).
- **Access method:** [LiveChart Data Download API, version 1](https://nds.iaea.org/relnsd/vcharthtml/api_v0_guide.html).
- **Original file:** [`data/raw/livechart.csv`](data/raw/livechart.csv).
- **Source-recorded extraction date:** 2023-10-18, as recorded in every row of the file's `Extraction_date` column. This is not the date the file was added to the repository.

LiveChart is an IAEA interface to evaluated nuclear structure and decay data. Its API documentation identifies ENSDF as a principal source and lists an April 2022 ENSDF snapshot, as well as complementary evaluations including AME2020, NUBASE2020, RIPL and other nuclear-property datasets. The publication cut-off dates and evaluation authors in the CSV provide additional per-record provenance.

### Retrieval method

The dataset corresponds to the following HTTP GET request:

[Download all ground-state records as CSV](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=all)

```text
https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=all
```

- `fields=ground_states`: requests nuclide and ground-state properties.
- `nuclides=all`: includes every ground state exposed by this API query.

The original export is retained byte-for-byte, without filtering, renaming columns, or recalculating values. Repeating the request in the future may return a different dataset.

### Dataset contents and relevance

The archived file contains 3,386 data rows and 55 columns, with 3,386 distinct (Z, N) pairs spanning Z = 0 through 118 (including the free neutron). This coverage applies to the archived snapshot, not necessarily to every nuclide known today.

Key fields for Nuclide Valley:

| Original field | Purpose |
| --- | --- |
| `z`, `n`, `symbol` | Proton number, neutron number and element symbol; mass number can be derived as A = Z + N. |
| `energy`, `energy_shift`, `jp` | Level energy, energy shift and spin/parity. |
| `half_life`, `unit_hl` | Reported half-life or width and its unit. |
| `operator_hl`, `unc_hl` | Qualifier and reported uncertainty. |
| `half_life_sec`, `unc_hls` | Source-provided seconds value and its uncertainty. |
| `decay_1` through `decay_3` | Main decay modes, with associated intensities and uncertainties. |
| `ENSDFpublicationcut-off`, `ENSDFauthors`, `Extraction_date` | Evaluation and export provenance. |

The CSV also retains atomic masses, abundance, binding energy and other nuclear properties. No topographic height has been calculated. The source-provided seconds values and their qualifiers will be examined before use in Blender.

### Relationship to the NNDC ENSDF archive

LiveChart is a complementary distribution and comparison source, not a fully independent experimental dataset: both sources draw on ENSDF evaluations. The older source-recorded LiveChart extraction date and the newer archived ENSDF edition may account for some differences in coverage and values. An initial cross-source comparison is documented below; scientific reconciliation remains pending.

### File integrity

SHA-256 of the original CSV:

`8aee5dc431af1e35fcb49746387b83e927b3c300e7787defbda621a08212c795`

## ENSDF Data Collection and Conversion

Source: [NNDC Evaluated Nuclear Structure Data File (ENSDF) archival datasets](https://www.nndc.bnl.gov/ensarchivals/).

| File | Repository path |
| --- | --- |
| Original archive | [`data/raw/ensdf_261207.zip`](data/raw/ensdf_261207.zip) |
| Processed dataset | [`data/processed/ensdf_nuclides.csv`](data/processed/ensdf_nuclides.csv) |

The original ZIP is preserved without modification in the repository. The filename identifies the 2026-12-07 archive edition. The processed CSV contains one selected record per nuclide, rather than all nuclear levels or reaction datasets.

### Extraction procedure

1. Read the 300 ENSDF files (`ensdf.001` through `ensdf.300`) directly from the ZIP using Python's standard library. Decode records as Latin-1 and interpret them as fixed-width records.
2. Select dataset headers containing `ADOPTED LEVELS`. Of 3,446 selected datasets, exclude 48 explicitly marked `UNOBSERVED` or `NOT OBSERVED` in their header.
3. Parse the nuclide identifier into mass number (`A`), atomic number (`Z`) and element symbol. Calculate neutron number as `N = A - Z`. Represent the free neutron with Z = 0 and symbol `n`.
4. Extract the first structured level record (L) of each retained dataset. Read the level energy from columns 10–19, spin/parity from columns 22–39, half-life or width from columns 40–49 and its uncertainty or qualifier from columns 50–55 (one-based column numbering). Read the ENSDF record date from columns 75–80 of the dataset header.
5. Classify the selected level as `ground_state` if its energy is explicitly numeric zero, `uncertain_ground_state` if the energy is nonzero, not explicitly numeric zero or the level has an uncertainty marker in column 80, and `missing_level` if no level record exists. The first level is therefore a ground-state candidate, not necessarily a confirmed ground state.
6. Read structured decay-mode entries beginning with % from the selected level's continuation records, split at the ENSDF dollar-sign separator, remove duplicate entries and join the retained entries with ` | `. No decay modes are inferred from free-text comments.
7. Convert recognized positive time values to seconds using decimal arithmetic. Preserve raw values and qualifiers separately. Write numeric results with up to 15 significant digits; do not infer missing units or convert energy widths into half-lives.
8. Sort by A and then Z and export the 15-column UTF-8 CSV with a comma field separator and a period decimal separator.

### Half-life conversion

For a numeric half-life expressed in a recognized time unit:

`Half_life_s = reported numerical value × unit conversion factor`

| ENSDF unit | Seconds per unit |
| --- | ---: |
| AS (attosecond) | 1e-18 |
| FS (femtosecond) | 1e-15 |
| PS (picosecond) | 1e-12 |
| NS (nanosecond) | 1e-9 |
| US (microsecond) | 1e-6 |
| MS (millisecond) | 1e-3 |
| S (second) | 1 |
| M or MIN (minute) | 60 |
| H (hour) | 3600 |
| D (day) | 86400 |
| Y (Julian year, 365.25 days) | 31557600 |

Example: `2.5 MS` becomes `0.0025` seconds.

For stable nuclides, unknown or missing half-lives, unparsed values and energy widths (EV, KEV, MEV or GEV), leave `Half_life_s` empty. Preserve the source value in `Half_life_raw`. Limits and approximate values remain distinguishable through `Half_life_relation`: LT = <, LE = <=, GT = >, GE = >=, AP and CA = ~, SY = systematics. The converted value of a limit is a bound, not an exact measured half-life. The original uncertainty field is retained without conversion.

### CSV columns

| Column | Description |
| --- | --- |
| A | Mass number |
| Z | Atomic number |
| N | Neutron number |
| Symbol | Element symbol (n for the neutron) |
| Ground_state_status | Classification of the selected level |
| Level_energy_raw | Original level energy field |
| Spin_parity | Original spin/parity field |
| Half_life_raw | Original half-life, stability label or energy width |
| Half_life_uncertainty_raw | Original uncertainty or qualifier |
| Half_life_relation | Parsed limit, approximation or systematics qualifier |
| Half_life_unit | Parsed unit, when recognizable syntactically |
| Half_life_s | Numeric time value or bound in seconds |
| Half_life_status | Classification of the source half-life field |
| Decay_modes_raw | Structured decay-mode entries |
| ENSDF_record_date | Original dataset record date |

### Extraction results and validation

The CSV contains 3,398 records, covering Z = 0 through 118, with no duplicate (A, Z) pairs. Every row satisfies A = Z + N.

| Half-life status | Records |
| --- | ---: |
| Numeric half-life or bound | 2,908 |
| Stable | 243 |
| Energy width | 34 |
| Missing | 211 |
| Unknown | 1 |
| Missing unit or unparsed | 1 |
| **Total** | **3,398** |

Selected levels: 3,284 classified as ground states, 113 as uncertain ground states and one missing level. The conversion was checked for positive numeric times and consistent status fields. Coverage does not imply that all known nuclides or all reported states are present. Independent validation against other nuclear data sources remains pending.

### File integrity

SHA-256 of the original ZIP:

`0bbfbf7f268f238fdb7561ba0c94b85665b91e44a74e8af51dc67901943bb655`

SHA-256 of the processed CSV:

`f3efb0b411d327be062231ea72c5c4813674f061ec15ea0cb67241bbb6864408`

The CSV contains extracted nuclear data only; no topographic heights have been calculated.

## Cross-Source Validation

An initial non-destructive comparison of the ENSDF-derived and IAEA LiveChart datasets has been completed. It identifies 3,365 shared nuclides, 33 ENSDF-only records and 21 LiveChart-only records. Of 2,772 shared numeric time pairs with no qualifiers, 2,665 have a maximum-to-minimum ratio of at most 1.01 after unit harmonization.

- [Validation report](docs/source_validation.md)
- [Full nuclide-by-nuclide comparison](data/validation/source_comparison.csv)
- [Reproducible Python comparison script](scripts/compare_sources.py)

This is a consistency audit, not independent scientific validation; conflicting records, qualifiers, energy widths, uncertainties and decay modes require further review. No source data or final heights were changed.

## Canonical Source Selection

The project uses the ENSDF archive dated 2026-12-07 as the authoritative source snapshot for the initial valley. The IAEA LiveChart export is retained for provenance and comparison, but does not override the newer ENSDF snapshot.

- Retain all 3,398 nuclides in the extracted ENSDF dataset.
- Resolve disagreements in favor of ENSDF, including uncertain ground-state assignments; preserve their uncertainty status.
- Exclude the 21 LiveChart-only records from the canonical dataset.
- Keep ENSDF missing or unparsed values as such; do not backfill from the older LiveChart export.
- No additional cross-source comparison of decay modes or uncertainties is required for the valley.
- Preserve both raw files and the existing comparison report.

### Treatment of energy widths and time limits

The following approved rules are applied to the geometry-ready dataset without changing the original data:

- Only interpret energy-valued half-life fields as total level widths (Gamma) in the sense of the [ENSDF format manual](https://www.nndc.bnl.gov/ensdf/ensdf-manual.pdf). For a positive total width, estimate the equivalent half-life as `T = hbar * ln(2) / Gamma`. With Gamma in MeV, `T(s) ≈ 4.562e-22 / Gamma(MeV)`, as described in the [NUBASE2012 evaluation, section 2.3](https://amdc.impcas.ac.cn/nubase/nubase2012/Nubase2012-v3.pdf).
- Preserve reported time and width fields unchanged; store derived times separately and identify them as width-derived. Do not apply this equation to unrelated energies or partial widths. Eight of the 34 width records have upper-limit qualifiers; their time equivalents are lower bounds. Invert inequality direction when converting width bounds to time bounds.
- Preserve time limits and approximations as qualifiers. For visualization only, use the numerical bound or approximation as a proxy. A lower time bound corresponds to an upper height bound under the decreasing height function, and vice versa. It is not an exact measured height.
- Stable nuclides have zero height. Missing, unknown or unparsed half-lives have no scientifically assigned height; geometric substitutes are generated only in the final modeling dataset.
- Retain the candidate ground-state flags. No heights are calculated in the canonical dataset. The final modeling dataset uses the transformation defined below.

### Canonical dataset

[canonical_nuclides.csv](data/processed/canonical_nuclides.csv) is generated from the ENSDF-derived CSV using [build_canonical_dataset.py](scripts/build_canonical_dataset.py). The 15 original columns are preserved verbatim, and seven fields are appended:

| Column | Purpose |
| --- | --- |
| Canonical_source | Selected source snapshot |
| Energy_width_MeV | Original total level width normalized to MeV |
| Width_derived_half_life_s | Estimated half-life or bound derived from width, using 4.562e-22 MeV s and four significant digits |
| Model_half_life_s | Reported or width-derived time available to the model |
| Model_half_life_relation | Source qualifier or reversed width qualifier |
| Model_half_life_method | Reported time, derived from total width, stable, or unavailable |
| Geometry_status | Time value, time bound, approximation, stable zero height, or no height |

Reproduce the file from the repository root:

```bash
python scripts/build_canonical_dataset.py
```

| Method | Records |
| --- | ---: |
| Reported time or bound | 2,908 |
| Width-derived equivalent time or bound | 34 |
| Stable (zero height) | 243 |
| Unavailable (no assigned height) | 213 |
| **Total** | **3,398** |

The 2,942 usable numeric time values and bounds span 8.608e-23 to 2.429935200e+32 seconds. Geometry statuses: 2,814 unqualified time values (including 26 width-derived estimates), 98 lower time bounds, 17 upper time bounds, 13 approximate times, 243 stable records and 213 records without available heights. Width conversion reverses eight upper-width limits into lower-time bounds. Unqualified values are not necessarily exact measurements.

SHA-256 of the canonical CSV:

`427034b3fb16ab7b63e93a019c18d7c6cf0dba445b16dcd0dc55982ca88b4242`

All records retain their original ground-state status. No height has been calculated, no missing value is imputed, and the older LiveChart export is not used to populate the canonical dataset.

### Minimal half-life input

[`nuclides_only_seconds_raw.csv`](data/processed/nuclides_only_seconds_raw.csv) is a three-column projection of the canonical dataset: `A,Z,Half_life_s`. It preserves all 3,398 records and contains 2,942 numeric values (including 34 estimates or bounds derived from total energy widths), 243 `stable` entries and 213 `missing` entries. Numeric values come from `Model_half_life_s`; unavailable or unparsed values are represented by `missing`. Qualifiers and provenance remain available in the canonical dataset; this reduced file deliberately omits them and uses the numeric bound or approximation as a modeling proxy. No height transformation is applied.

SHA-256: `054c9d37b40016915ca00aa7d0f05384686a50a0d253e3bc817906087d40870f`

A companion file, [`nuclides_only_seconds_symbols.csv`](data/processed/nuclides_only_seconds_symbols.csv), adds a nuclide identifier formed by concatenating the mass number and element symbol (for example, `12C`), retaining the numeric mass number and atomic number. Its columns are `nuclide,A,Z,half_life_s`. All 3,398 records, ordering, atomic numbers and half-life values are unchanged from the minimal input.

## Half-Life Transformation

The new implementation will reuse the decreasing, normalized logarithmic function from the previous project, rather than the simple reciprocal function 1/T.

Formula: H = 100 × ln(Tmax/T) / ln(Tmax/Tmin), clamped to [0, 100]. T is the half-life in seconds. The selected parameters are Tmax = 4.35e17 s (age-of-the-Universe cutoff) and Tmin = 8.608e-23 s (minimum numeric value in the canonical dataset). Stable nuclides and values above the upper cutoff have height zero.

## Final Geometry Input

The file [`nuclides_only_seconds_symbols_final.csv`](data/processed/nuclides_only_seconds_symbols_final.csv) has the four columns `nuclide,A,Z,half_life_s`, containing only positive numeric seconds, and preserves all 3,398 nuclides. It is a **geometry-only** dataset, NOT a scientific half-life reference.

- Replace 243 stable entries and cap 39 numeric entries above 4.35e17 s at 4.35e17 s.
- For the 213 missing entries, work in the normalized height space using known (non-missing) heights only as anchors.
- Classify a missing point as interior if it is bracketed by known points along X (constant Z) or Y (constant A). For 33 points bracketed only along X, use linear interpolation on X. For 24 points bracketed in both axes, interpolate separately in X and Y and average using inverse bracket lengths as weights.
- For the remaining 156 peripheral points, at fixed Z, linearly converge from the outermost known point to height 100 at the outermost retained nuclide in that direction. The convergence rule is an explicit implementation for this dataset, not an experimentally determined value.
- For a geometric height H, convert back to an equivalent time using the inverse function: T = Tmax × exp(-H × ln(Tmax/Tmin)/100). Store synthetic times with up to 12 significant digits; the bounds are stored exactly.
- Do not propagate imputed values as interpolation anchors. The 213 substituted times are artificial modeling proxies, not estimated physical half-lives.

| Result | Records |
| --- | ---: |
| Unchanged numeric values | 2,903 |
| Stable replaced by cutoff | 243 |
| Above-cutoff values replaced by cutoff | 39 |
| Interior interpolation | 57 |
| Peripheral convergence | 156 |
| **Total** | **3,398** |

The resulting file has 282 entries at the upper time cutoff (height zero), 78 at the minimum time (height 100) and no missing values.

[Geometry adjustment audit](data/validation/geometry_adjustments.csv) documents all 495 modified rows, including the original value, resulting equivalent time, height, method and anchors. [Python script](scripts/build_final_dataset.py) reproduces the final CSV and audit:

```bash
python scripts/build_final_dataset.py
```

SHA-256 of the final CSV: `993684b22921860d6ea444d06b79e54702e0dbf269962028994a28b238a54236`

The original and canonical data remain unchanged.

## Blender Input

[`nuclides_blender.csv`](data/processed/nuclides_blender.csv) is generated directly from the final geometry input. Its four columns are `nuclide,A,Z,height`, where A and Z correspond to the Blender X and Y coordinates and height to the Blender Z coordinate. The script obtains the minimum and maximum time values directly from the final CSV (8.608e-23 and 4.35e17 seconds, respectively) and applies the normalized decreasing logarithmic transformation defined above.

All 3,398 records are retained: 282 heights are zero, 78 are 100, and 3,038 lie strictly between 0 and 100. All heights are numeric, with up to 12 significant digits. These are geometry values, including synthetic adjustments documented in the preceding section.

Reproduce the CSV:

```bash
python scripts/build_blender_dataset.py
```

SHA-256: `518f50a9f05c5b3bcff470a09429d3cd1aa8634d8e2c2c1c9bae57d67234b792`

### Blender filter 01

[`nuclides_blender_filt_01.csv`](data/processed/nuclides_blender_filt_01.csv) matches the intended modeling scope of `nuclideos_script_01.blend`: retain the free neutron (`1n`) but exclude multi-neutron systems with Z = 0 and A > 1. Applied to the full Blender input, this removes only `4n` and `6n`, leaving 3,396 rows. All remaining coordinates and heights are unchanged; the source dataset and full Blender input remain intact.

SHA-256: `afa04ebdb7e8d1ad778573bcbff4e0464c4c22a8ebb3ff13eab6f4a4fb6f56d5`

## Status

Initial ENSDF data extraction is complete. The original ENSDF archive, processed CSV, original IAEA LiveChart export and extraction methodology are available. The initial consistency audit and canonical ENSDF dataset are complete. The height parameters, final geometry input and Blender height CSV are complete. Blender mesh construction remains pending.

## Project Language

English is the standard language for project documentation, source code, comments, file names, column names, and commit messages.
