# Notebook conventions

- [Day 007 — NumPy operations](day-007-numpy-operations.ipynb)
- [Day 008 — Pandas foundations](day-008-pandas-foundations.ipynb) uses an inline synthetic CSV.
- [Day 010 — Schema and split reservation](day-010-schema-and-split.ipynb) verifies a reproducible customer split.

## Exercise templates from Day 011

Start with [Day 011 — Missingness and data types](day-011-missingness-and-types.ipynb)
after verifying the Day 010 split. Each notebook pairs three prompts with blank
cells. Use Markdown for written answers. The [daily roadmap](../docs/roadmap.md)
lists the full steps, prerequisites and acceptance criteria for each day.

Days 021–023, 031, 062 and 067 use comment-only [Python exercises](../exercises/).
The [Day 076](../api/examples/day_076_ownership.rs.template) and
[Day 077](../api/tests/day_077_types_errors.rs.template) Rust files use the
`.rs.template` suffix to keep them out of Cargo builds. Remove the final
`.template` suffix when implementing the corresponding exercise.

## Running notebooks

Run `uv sync --locked` to set up the project environment. Open the notebook in
VS Code with the Jupyter extension, then select the project's `.venv/bin/python`
as the kernel. The development dependencies include `ipykernel`.

To open the notebook in a browser, run
`uv run --locked --with jupyterlab jupyter lab notebooks/`
from the repository root. This adds JupyterLab for that run.

Restart the kernel and run all cells before review. Move reusable behavior into
tested Python modules as it stabilizes.
Never commit raw rows, customer identifiers, credentials, or large embedded data.
Keep outputs synthetic or aggregated and review them before publication. Exploration
that informs model choices must use training data only; keep the test set sealed.
