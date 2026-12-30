# Telcora — 100 Days of Machine Learning

**[View verified progress and daily checklists](docs/roadmap.md)**

[Day 001 – workspace setup](docs/roadmap.md#day-001--initialize-the-learning-workspace) ·
[Day 002 – Python exercises](docs/roadmap.md#day-002--python-values-and-functions) ·
[Day 003 – Python collections](docs/roadmap.md#day-003--python-collections) ·
[Day 004 – Control flow](docs/roadmap.md#day-004--control-flow-and-comprehensions) ·
[Day 005 – Modules and exceptions](docs/roadmap.md#day-005--modules-imports-and-exceptions) ·
[Day 006 – NumPy arrays](docs/roadmap.md#day-006--numpy-arrays) ·
[Day 007 – NumPy operations](docs/roadmap.md#day-007--numpy-operations) ·
[Day 008 – Pandas foundations](docs/roadmap.md#day-008--pandas-foundations) ·
[Day 009 – Dataset acquisition and provenance](docs/roadmap.md#day-009--dataset-acquisition-and-provenance) ·
[Day 010 – Dataset schema and split reservation](docs/roadmap.md#day-010--dataset-schema-and-split-reservation) ·
[Day 011 – Missingness and data types](docs/roadmap.md#day-011--missingness-and-data-types)

| Days | Phase | Learning outcome |
| --- | --- | --- |
| 001–005 | Project initialization and Python fundamentals | Reproducible workspace and clear Python basics |
| 006–010 | NumPy, Pandas, and dataset understanding | Numeric/tabular literacy, provenance, reserved splits |
| 011–015 | Data cleaning and validation | Auditable rules and reliable schema checks |
| 016–020 | Exploratory data analysis | Training-only evidence and limitations |
| 021–025 | Statistics and probability | Uncertainty, tests, effect sizes |
| 026–030 | Feature engineering and preprocessing | Leakage-safe fitted transformations |
| 031–035 | Linear algebra, gradient descent, logistic regression | Interpretable probabilistic baseline |
| 036–040 | KNN and decision trees | Distance and tree models |
| 041–045 | Random forests and SVM | Ensemble and margin comparisons |
| 046–050 | XGBoost and LightGBM | Boosted candidates under a common protocol |
| 051–055 | Evaluation and cross-validation | Metrics, calibration, error analysis |
| 056–060 | Hyperparameter optimization | Bounded selection and frozen evaluation |
| 061–065 | Segmentation and clustering | Descriptive, stability-aware segments |
| 066–070 | Explainable AI | Carefully qualified global/local explanations |
| 071–075 | Neural networks with PyTorch | Deep learning foundations and export decision |
| 076–080 | Rust fundamentals and REST service | Ownership, Axum, persistence, validated API |
| 081–085 | ONNX and inference documentation | Compatibility-gated Rust inference and parity |
| 086–090 | Next.js dashboard and API integration | Typed, accessible churn prediction flow |
| 091–095 | Docker, CI/CD, MLOps, monitoring | Reproducible local operations and drift simulation |
| 096–100 | Integration, readiness, docs, release | Evidence-backed educational MVP release |

Allow 45–90 minutes per day. Use the daily checklist for tasks, examples,
deliverables, acceptance checks and references.

## Product priority and scope

The MVP priority is churn prediction: Python training/evaluation, reviewed model
export, a Rust prediction service, and a Next.js user flow. Do not implement the
entire long-term platform at once. Authentication, customer CRUD, batch predictions,
segmentation APIs, broad analytics, automated recommendations, and other unfinished
features can continue after Day 100. Every deployment/public exposure decision needs
its own evidence and authorization.

## Phase gates

- Data rights, provenance, schema, and test split documented before decision-driving EDA.
- Preprocessing fit only on training rows/folds; model and threshold frozen before test.
- Candidate selection based on stated metrics and uncertainty; no invented results.
- Exact ONNX operators and a compatible stable Rust runtime checked before inference.
- Python, ONNX, and Rust parity tested before serving a model.
- API, privacy, authorization, resource, integration, and security tests before deployment.
- Final release only after documented acceptance checks pass.

## Progress tracking

Track progress only in [`docs/roadmap.md`](docs/roadmap.md). Check off verified
tasks individually. Mark the day complete when its deliverables and acceptance
criteria are verified.
