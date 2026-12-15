# Notebook conventions

No notebook or dataset is created on Day 001. Add Jupyter when Day 006 needs it.
Use names such as `day-006-numpy-arrays.ipynb`, restart and run all cells before
review, and move reusable behavior into tested Python modules as it stabilizes.
Never commit raw rows, customer identifiers, credentials, or large embedded data.
Keep outputs synthetic or aggregated and review them before publication. Exploration
that informs model choices must use training data only; keep the test set sealed.
