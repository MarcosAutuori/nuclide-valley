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

## Half-Life Transformation

The new implementation will reuse the decreasing, normalized logarithmic function from the previous project, rather than the simple reciprocal function 1/T.

Proposed formula: H = 100 × ln(Tmax/T) / ln(Tmax/Tmin), clamped to the interval [0, 100]. Stable nuclides are assigned H = 0. T is the half-life in seconds. The provisional parameters are Tmax = 4.35e17 s and Tmin = 1.3e-21 s; they will be validated after the updated data have been collected.

## Status

Initial repository. Data collection, validation, and script implementation have not yet been carried out.

## Project Language

English is the standard language for project documentation, source code, comments, file names, column names, and commit messages.
