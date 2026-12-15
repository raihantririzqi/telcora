# Telcora — 100 Days of Machine Learning

**Progress: 0/100 days verified complete (0%).** Day 001 is in progress; local
Python and Rust checks passed. The public GitHub repository, `main` push, CI run, and
repository Topics are verified. The day-by-day roadmap is the progress tracker; learning evaluations happen in chat.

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

The 100 daily plans include objectives, concepts, mathematics, implementation, files,
acceptance criteria, estimated time, references, recommended commits, and status:
[open the complete day-by-day curriculum](docs/roadmap.md). Target 45–90 minutes a day.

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

The roadmap is the single progress tracker; no personal daily journals are maintained.
A day becomes complete when its acceptance criteria and evidence are verified, and
the learner completes the evaluation in chat. Completion is not a claim of mastery.
See [`docs/roadmap.md`](docs/roadmap.md) for daily plans and checklists.
