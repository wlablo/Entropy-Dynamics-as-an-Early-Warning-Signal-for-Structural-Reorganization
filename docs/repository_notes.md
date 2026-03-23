# Repository notes

This repository is organized around the most useful shareable unit:

1. the manuscript,
2. the exported figures,
3. an analysis-ready October 2017 slice,
4. a repeated-content subset close to the operationalization described in the paper,
5. scripts to rebuild the processed data from raw files.

## Why this structure
Including all 9 raw CSV files would make the repository large and awkward to clone.
For GitHub, a cleaner approach is:
- keep the processed subset inside the repository,
- document the raw file inventory,
- keep the raw source files outside Git or in a release archive if needed.

## Suggested GitHub workflow
- commit this repository as the main code/data repository
- optionally attach the full raw CSV package as a GitHub Release asset or Zenodo archive
- keep derived figures and processed subsets versioned in Git

## Next recommended improvement
Add the exact production script that generated:
- entropy series
- delta entropy series
- events-per-window series
- spillover series
- semantic change series
