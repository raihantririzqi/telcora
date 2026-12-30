<h1 align="center">Telcora</h1>
<p align="center"><strong>Learn the fundamentals. Build reliable customer intelligence.</strong></p>
<p align="center">100 Days of Machine Learning — Building Telcora</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" alt="Python 3.12">
  <img src="https://img.shields.io/badge/Rust-stable-CE422B?logo=rust&logoColor=white" alt="Rust stable">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green" alt="MIT source license"></a>
</p>

An open-source end-to-end machine learning platform for customer churn prediction,
customer segmentation, explainable AI, and customer intelligence in telecommunications.
**Python trains models; Rust serves predictions; Next.js will present results.**
This is an educational and research project, not a production-ready service.

> **[Daily checklists and verified progress](docs/roadmap.md)**
>
> The workspace includes Python 3.12, a Rust startup check and synthetic billing
> exercises. The initial CI run passed. No dataset has been downloaded. No model,
> prediction endpoint, benchmark or dashboard is implemented.

## Table of contents

- [Project overview](#project-overview)
- [Background](#background)
- [Problem statement](#problem-statement)
- [Business objectives](#business-objectives)
- [Learning objectives](#learning-objectives)
- [Dataset information](#dataset-information)
- [Dataset attribution](#dataset-attribution)
- [Learning resources](#learning-resources)
- [Features](#features)
- [Technology stack](#technology-stack)
- [System architecture](#system-architecture)
- [Machine learning pipeline](#machine-learning-pipeline)
- [Data processing flow](#data-processing-flow)
- [Project structure](#project-structure)
- [Getting started](#getting-started)
- [Installation guide](#installation-guide)
- [Development commands](#development-commands)
- [Testing guide](#testing-guide)
- [Roadmap](#roadmap)
- [Daily learning progress](#daily-learning-progress)
- [Contribution guidelines](#contribution-guidelines)
- [License](#license)
- [Author](#author)
- [Acknowledgements](#acknowledgements)

## Project overview

Telcora grows one deliberate learning day at a time. The eventual churn MVP is a
reproducible Python training pipeline, a compatible exported model, a Rust REST API,
and a small Next.js dashboard. Segmentation, extensive analytics, customer management,
and automated retention workflows may continue after Day 100.

## Background

Subscription businesses need to understand customer attrition. An offline churn
classifier can support investigation and prioritization, but cannot establish why a
customer leaves or demonstrate that an intervention will retain them.

## Problem statement

Given permitted account and service attributes available at the intended decision
time, estimate a customer's churn probability. Evaluate generalization, calibration,
errors, deployment constraints, and leakage before presenting results to a user.

## Business objectives

- Explore a transparent prioritization aid for retention teams.
- Compare missed churners and unnecessary outreach under explicitly stated costs.
- Describe customer segments and feature associations without causal claims.
- Measure value in a future controlled evaluation; do not claim revenue lift from
  this sample dataset alone.

## Learning objectives

1. **ML engineering with Python:** data, mathematics, statistics, preprocessing,
   baselines, model comparison, explainability, export, and reproducible experiments.
2. **Backend engineering with Rust:** ownership, borrowing, types, errors, async,
   validation, PostgreSQL, ONNX inference, observability, and contract testing.
3. **Full-stack development with Next.js:** typed API integration, usable prediction
   forms, clear error states, and an honest dashboard.

## Dataset information

| Field | Value |
| --- | --- |
| Dataset | Telco Customer Churn |
| Kaggle publisher | BlastChar (`blastchar`) |
| Identifier | `blastchar/telco-customer-churn` |
| Source | [Kaggle dataset page](https://www.kaggle.com/datasets/blastchar/telco-customer-churn) |
| Intended target | `Churn`; verify its definition at acquisition |
| Local raw location | `data/raw/` (ignored by Git) |
| Acquisition | Planned for Day 009; not performed on Day 001 |
| License status | Exact current data terms must be verified before acquisition/reuse |

The project does not publish assumed row counts, class balances, or local data checks
as if they had been measured. [Data documentation](data/README.md) includes future
manual and CLI acquisition instructions, provenance, restrictions, and limitations.

## Dataset attribution

Credit BlastChar for the Kaggle distribution and preserve original-provider notices
associated with the IBM sample data when verified. The author of Telcora does not
claim ownership of the dataset. The source-code MIT license **does not relicense data**,
third-party dependencies, third-party materials, or derived model artifacts.

## Learning resources

See the curated [official learning resources](docs/resources.md) for Python, ML, Rust, ONNX, frontend, CI, and security. Recheck versions and supported platforms when each roadmap phase begins.

## Features

| Capability | Actual status |
| --- | --- |
| Dedicated monorepo and source layout | Created locally |
| Rust executable and startup integration test | Verified locally |
| Python package and import smoke test | Verified locally with Python 3.12 |
| Lint, formatting, hooks, CI definitions | Local checks/hooks and remote CI passed |
| 100-day curriculum and architecture decisions | Documented; future days not executed |
| Ingestion, validation, cleaning, EDA, statistics | Planned |
| Feature engineering, churn models, evaluation, tuning | Planned |
| Segmentation, explainability, retention hypotheses | Planned learning work |
| Neural networks and export compatibility assessment | Planned |
| Rust REST API, PostgreSQL, prediction history | Planned |
| Next.js dashboard and integration | Planned |
| MLflow, DVC, drift simulation, Docker, delivery | Planned |
| Authentication, full CRUD, batch/segment APIs | Planned extensions; no implementation claim |

## Technology stack

| Area | Day 001 | Added only when needed |
| --- | --- | --- |
| Python | Python 3.12 target, uv, Ruff, Pytest, pre-commit configured | NumPy, Pandas, SciPy, scikit-learn, XGBoost, LightGBM, PyTorch |
| Visualization | None | Matplotlib, Seaborn, Plotly |
| Explainability | None | SHAP |
| Rust | Stable toolchain, Cargo, rustfmt, Clippy; no third-party crates | Axum, Tokio, Serde, serde_json, SQLx, Tower, tower-http |
| Rust service tooling | None | tracing, tracing-subscriber, thiserror, anyhow, validator, UUID, Chrono, dotenvy |
| Rust security/docs | None | jsonwebtoken, Argon2, utoipa, Swagger UI integration |
| Inference | Design only | ONNX and Rust `ort`, gated by stable-version and compatibility checks |
| Frontend | Reserved directory | Next.js, TypeScript, Tailwind CSS, shadcn/ui |
| Storage/MLOps | CI definition | PostgreSQL, MLflow, DVC, Docker, GitHub Actions extensions |

No FastAPI service is part of the primary architecture. Day 006 added NumPy as
the first Python runtime dependency. Day 007 adds a development kernel for
[notebooks](notebooks/README.md). Rust dependencies are empty. See the
[daily checklists](docs/roadmap.md) for verified progress.

## System architecture

**Target architecture, not currently running:**

```mermaid
flowchart LR
    Data[Permitted local dataset] --> Train[Python training and evaluation]
    Train --> Gate[Export compatibility and parity gate]
    Gate --> Bundle[Versioned ONNX pipeline and metadata]
    UI[Next.js dashboard] --> API[Rust Axum REST API]
    API --> Service[Business services]
    Service --> Infer[Rust inference with ort]
    Bundle --> Infer
    Service --> Repo[Repositories with SQLx]
    Repo --> DB[(PostgreSQL)]
    Train --> Track[MLflow experiment records]
```

Routes → handlers → services → repositories/inference → storage/model. Create a
layer only when it has a real responsibility; Day 001 only has a binary entrypoint
and its integration test. [Architecture and MVP boundaries](docs/architecture/overview.md)
and the [planned API contract](docs/architecture/api-plan.md) describe the target.

## Machine learning pipeline

**Planned pipeline:**

```mermaid
flowchart LR
    Ingest[Ingest with provenance] --> Contract[Deterministic schema checks]
    Contract --> Split[Reserve test and validation]
    Split --> Explore[Training-only EDA]
    Explore --> Fit[Fit preprocessing and model within folds]
    Fit --> Select[Validation and cross-validation selection]
    Select --> Freeze[Freeze model and threshold]
    Freeze --> Test[One final held-out test evaluation]
    Test --> Export[Compatible ONNX bundle]
    Export --> Parity[Python and Rust parity tests]
    Parity --> Serve[Rust serving candidate]
```

[ML standards](docs/architecture/ml-standards.md) define leakage prevention, metrics,
calibration, uncertainty, and artifact lineage. [ONNX contract](docs/architecture/inference-contract.md)
defines feature order, types, missing/unknown values, output semantics, and numerical
checks. Exporting a model is not evidence that the full pipeline behaves equivalently.

## Data processing flow

```mermaid
flowchart TD
    Raw[Raw immutable local data] --> Audit[Provenance and deterministic validity checks]
    Audit --> Holdout[Store split membership locally]
    Holdout --> Training[Training partition]
    Holdout --> Validation[Validation partition]
    Holdout --> Test[Test partition kept sealed]
    Training --> Learn[Learn imputers encoders and scalers]
    Learn --> Pipeline[Fitted preprocessing pipeline]
    Pipeline --> TTrain[Transform training]
    Pipeline --> TValid[Transform validation without fitting]
    Pipeline --> TTest[Transform test only for final evaluation]
```

## Project structure

```text
telcora/
├── .github/               # CI, issue forms, pull request template
├── configs/               # Future experiment configuration
├── data/                  # Local raw/interim/processed/external data + policy
├── exercises/             # Python exercises using synthetic inputs
├── notebooks/             # Future exploratory work; conventions now
├── src/telcora/          # Python package; future data/features/models/etc.
├── api/                   # Rust binary, Cargo.lock, startup test, backend plan
├── dashboard/             # Reserved for Next.js
├── models/                # Ignored fitted/exported artifacts
├── reports/figures/        # Reviewed analysis outputs, when produced
├── scripts/               # Future small developer utilities
├── tests/                 # Python package and billing exercise tests
├── docs/architecture/      # Decisions, endpoint plan, ML/inference standards
├── docs/experiments/       # Future evidence-backed experiment reports
├── docs/roadmap.md         # Daily checklists and verified progress for Days 001–100
├── AGENTS.md              # Mentor and engineering workflow
├── pyproject.toml         # Python package and tool configuration
├── rust-toolchain.toml     # Stable Rust + formatter/linter components
├── Makefile               # Root-level Python and Rust commands
└── ROADMAP.md              # Phase overview
```

`uv.lock` was generated by uv and is committed. Local Python and Rust checks pass.
The public GitHub repository and remote CI run are verified. Empty future directories
use `.gitkeep`; there are no pretend pipeline implementations.

## Getting started

Prerequisites: Git, uv, Python 3.12, stable Rust with Cargo/rustfmt/Clippy, and a C
linker (Xcode Command Line Tools on macOS). GitHub CLI is needed for publication.
The supported initial development target is macOS Apple Silicon; CI targets Linux.

This repository currently exists locally. A verified clone URL will be added after
GitHub publication. Open the `telcora` folder in VS Code, then use its terminal.

## Installation guide

```bash
# From the repository root; do not download the dataset on Day 001.
uv python install 3.12
make install

# Existing stable toolchain users need only ensure these components are present:
rustup component add rustfmt clippy
make api-build
make api-run
```

`uv.lock` is committed, so contributors use `make install` directly. `uv sync
--locked` creates `.venv` and installs the locked development dependencies and
editable package; it fails instead of silently changing an outdated lockfile.
Choose `.venv/bin/python` as the VS Code interpreter. Python tools use `uv run`, so
shell activation is optional. No global Python package installation is required.

`make api-run` prints a scope message and exits. It does **not** start an HTTP server.
To check Python packaging after installation:

```bash
uv run --locked python -c "import telcora; print(telcora.__name__)"
```

## Development commands

| Command | Purpose |
| --- | --- |
| `make install` | Sync locked Python environment; install local pre-commit hooks |
| `make test` | Run Python tests |
| `make lint` | Run Ruff linting |
| `make format` | Format Python code |
| `make check` | Python lint/format/tests and Rust check/fmt/Clippy/tests |
| `make clean` | Remove generated caches/builds; preserve data, models, `.venv`, and source |
| `make api-build` | Build the Rust application using `api/Cargo.toml` |
| `make api-run` | Run the minimal Rust executable |
| `make api-test` | Run Rust tests |
| `make api-lint` | Cargo check, rustfmt check, Clippy with denied warnings |
| `make api-format` | Format Rust |

## Testing guide

```bash
make check
uv run --locked pre-commit run --all-files
```

Python tests import the installed package without injecting `src` into `sys.path`.
The Rust integration test executes the compiled binary and checks its real output
and successful exit. No dataset, model, database, or paid service is required.
[CI](.github/workflows/ci.yml) has separate Python and Rust jobs with read-only
repository permissions and no persisted checkout credential. A configuration file
is not evidence of a successful remote run; current remote status is **not run**.

## Roadmap

[Phase overview](ROADMAP.md) · [All 100 daily plans](docs/roadmap.md)

```mermaid
flowchart LR
    D1[001–015 Foundations and data] --> D2[016–030 EDA statistics features]
    D2 --> D3[031–060 Models evaluation tuning]
    D3 --> D4[061–075 Segmentation XAI neural networks]
    D4 --> D5[076–085 Rust API and ONNX]
    D5 --> D6[086–090 Next.js integration]
    D6 --> D7[091–100 MLOps testing release]
```

Allow 45–90 minutes per checklist. Each day has a goal, practical tasks and
checks for the expected results. Larger product features remain beyond Day 100.

## Daily learning progress

The [100 daily checklists](docs/roadmap.md) track verified tasks and acceptance
criteria. [Day 001 – workspace setup](docs/roadmap.md#day-001--initialize-the-learning-workspace),
[Day 002 – Python exercises](docs/roadmap.md#day-002--python-values-and-functions),
[Day 003 – Python collections](docs/roadmap.md#day-003--python-collections),
[Day 004 – Control flow](docs/roadmap.md#day-004--control-flow-and-comprehensions),
[Day 005 – Modules and exceptions](docs/roadmap.md#day-005--modules-imports-and-exceptions),
[Day 006 – NumPy arrays](docs/roadmap.md#day-006--numpy-arrays),
[Day 007 – NumPy operations](docs/roadmap.md#day-007--numpy-operations),
[Day 008 – Pandas foundations](docs/roadmap.md#day-008--pandas-foundations),
[Day 009 – Dataset acquisition and provenance](docs/roadmap.md#day-009--dataset-acquisition-and-provenance),
[Day 010 – Dataset schema and split reservation](docs/roadmap.md#day-010--dataset-schema-and-split-reservation),
and [Day 011 – Missingness and data types](docs/roadmap.md#day-011--missingness-and-data-types)
are complete. Run the exercises from the project root.

```sh
uv run --locked python exercises/day_002_values_functions.py
uv run --locked python exercises/day_003_collections.py
uv run --locked python exercises/day_004_control_flow.py
uv run --locked python exercises/day_005_modules_imports_exceptions.py
uv run --locked python exercises/day_006_numpy_arrays.py
```

## Contribution guidelines

Read [CONTRIBUTING.md](CONTRIBUTING.md), [AGENTS.md](AGENTS.md), and the current daily
plan before changing code. Keep changes small, include tests for behavior, document
limitations, and follow [the Code of Conduct](CODE_OF_CONDUCT.md). Report security
issues using [SECURITY.md](SECURITY.md), not a public disclosure of exploit details.

## License

Original source code is licensed under the [MIT License](LICENSE), copyright 2026
Raihan Tri Rizqi Wibowo. Dataset rights, third-party packages, and model artifacts
require separate provenance and license review. MIT does not grant dataset rights.

## Author

**Raihan Tri Rizqi Wibowo** — Software Engineer and Informatics student, learning
machine learning engineering, Rust backend engineering, and full-stack development.

## Acknowledgements

Thanks to the dataset publishers and the Python, Rust, uv, scikit-learn, ONNX,
Next.js, and broader open-source communities. [Resources](docs/resources.md)
link to official documentation; no affiliation or endorsement is implied.
