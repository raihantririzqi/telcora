# 100-day learning roadmap

**Challenge:** 100 Days of Machine Learning — Building Telcora

**Current status:** Day 001 in progress; 0 verified days complete. No future day has started.

**Daily target:** 45–90 minutes. Each plan is a bounded exercise; large deliverables may be split only by revising that day’s scope. Do not skip ahead.

The product priority is one churn-prediction MVP: Python model training, a compatibility-reviewed ONNX artifact, Rust inference/API, and a Next.js flow. Segmentation, broad analytics, and recommendation automation may continue after Day 100. Rust and full-stack days are paced by the revised schedule.

## Day 001 — Initialize the learning workspace

- **Learning objective:** Inspect the repository, toolchain, folder responsibilities, and existing evidence.
- **Core concept:** Reproducibility, source versus configuration, ownership vocabulary.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Prepare a minimal Rust executable, Python package metadata, CI, and project documentation.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Day 001 files match the architecture; no future service or model exists.
- **Acceptance criteria:** Python and Rust checks pass; public repository, main push, requested Topics, and CI are verified; no future service or model exists.
- **Estimated time:** 45–90 minutes
- **References:** Official Python tutorial; Python Packaging User Guide; Cargo Book; Rust Book; uv documentation.
- **Recommended commit:** `chore: day-001 initialize the learning workspace`
- **Status:** In progress — learner evaluation pending

## Day 002 — Python values and functions

- **Learning objective:** Represent values with clear types and small functions.
- **Core concept:** Objects, mutability, scope, pure functions.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Write synthetic telecom-shaped functions and examples.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** A short learning note and exercises.
- **Acceptance criteria:** Examples run; each function has a stated input/output.
- **Estimated time:** 45–90 minutes
- **References:** Official Python tutorial: built-in types and defining functions.
- **Recommended commit:** `feat: day-002 python values and functions`
- **Status:** Planned — not started

## Day 003 — Python collections

- **Learning objective:** Choose list, tuple, set, and dict appropriately.
- **Core concept:** Hashing, identity versus equality, complexity intuition.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Transform small synthetic customer records.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Collection exercises and note.
- **Acceptance criteria:** Expected transformations are checked manually.
- **Estimated time:** 45–90 minutes
- **References:** Python tutorial: data structures.
- **Recommended commit:** `feat: day-003 python collections`
- **Status:** Planned — not started

## Day 004 — Control flow and comprehensions

- **Learning objective:** Express branching and iteration clearly.
- **Core concept:** Boolean logic, loop invariants.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Summarize synthetic subscription counts.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Small script and tests.
- **Acceptance criteria:** Edge cases and empty input are handled.
- **Estimated time:** 45–90 minutes
- **References:** Python tutorial: control flow.
- **Recommended commit:** `feat: day-004 control flow and comprehensions`
- **Status:** Planned — not started

## Day 005 — Modules, imports, and exceptions

- **Learning objective:** Organize Python code and raise meaningful errors.
- **Core concept:** Call stack and exception propagation.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Refactor exercises into importable modules.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Package exercises and tests.
- **Acceptance criteria:** Imports work through installed package.
- **Estimated time:** 45–90 minutes
- **References:** Python tutorial: modules and errors/exceptions.
- **Recommended commit:** `feat: day-005 modules, imports, and exceptions`
- **Status:** Planned — not started

## Day 006 — NumPy arrays

- **Learning objective:** Use dimensions, dtypes, indexing, and vectorized arithmetic.
- **Core concept:** Vectors, matrices, broadcasting.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Analyze a synthetic numeric table.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Notebook or Python exercise.
- **Acceptance criteria:** Shapes and expected arithmetic are explained.
- **Estimated time:** 45–90 minutes
- **References:** NumPy quickstart.
- **Recommended commit:** `feat: day-006 numpy arrays`
- **Status:** Planned — not started

## Day 007 — NumPy operations

- **Learning objective:** Aggregate, mask, reshape, and handle missing numeric values.
- **Core concept:** Reduction axes and numerical precision.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Compute synthetic customer summaries.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Notebook exercise.
- **Acceptance criteria:** Axis choices are correct and reproducible.
- **Estimated time:** 45–90 minutes
- **References:** NumPy fundamentals and array API.
- **Recommended commit:** `feat: day-007 numpy operations`
- **Status:** Planned — not started

## Day 008 — Pandas foundations

- **Learning objective:** Inspect DataFrames, dtypes, selection, and summaries.
- **Core concept:** Tabular schema and cardinality.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Read a synthetic CSV fixture.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Notebook and schema note.
- **Acceptance criteria:** No real dataset download before scheduled day.
- **Estimated time:** 45–90 minutes
- **References:** pandas getting started tutorials.
- **Recommended commit:** `docs: day-008 pandas foundations`
- **Status:** Planned — not started

## Day 009 — Dataset acquisition and provenance

- **Learning objective:** Review terms and acquire the chosen dataset.
- **Core concept:** Sampling frame, unit of observation, target.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Download privately; record license, source, hash, schema.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Local data and provenance note.
- **Acceptance criteria:** Terms recorded; raw file ignored by Git; no data commit.
- **Estimated time:** 45–90 minutes
- **References:** Kaggle dataset page and Kaggle CLI official docs.
- **Recommended commit:** `feat: day-009 dataset acquisition and provenance`
- **Status:** Planned — not started

## Day 010 — Dataset schema and split reservation

- **Learning objective:** Validate observed schema and reserve a sealed test split before decision-driving EDA.
- **Core concept:** Sampling, stratification, temporal/group split logic.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Document schema, target, IDs, split manifest.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Data card and split metadata.
- **Acceptance criteria:** Split choice justified; test labels remain sealed.
- **Estimated time:** 45–90 minutes
- **References:** pandas schema inspection; scikit-learn data splitting documentation.
- **Recommended commit:** `feat: day-010 dataset schema and split reservation`
- **Status:** Planned — not started

## Day 011 — Missingness and data types

- **Learning objective:** Identify invalid and missing values without guessing.
- **Core concept:** Missingness mechanisms and measurement scales.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Profile blanks, numeric parsing, categories.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Validation note.
- **Acceptance criteria:** Every conversion has explicit evidence/rule.
- **Estimated time:** 45–90 minutes
- **References:** pandas missing data; measurement-level lecture note.
- **Recommended commit:** `feat: day-011 missingness and data types`
- **Status:** Planned — not started

## Day 012 — Deterministic validation

- **Learning objective:** Define reusable schema and range checks.
- **Core concept:** Invariants and domain constraints.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Implement validation for controlled synthetic fixtures.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Validator and tests.
- **Acceptance criteria:** Good fixture passes; malformed fixtures fail clearly.
- **Estimated time:** 45–90 minutes
- **References:** pytest docs and pandera docs for design review only; no dependency until planned.
- **Recommended commit:** `feat: day-012 deterministic validation`
- **Status:** Planned — not started

## Day 013 — Duplicate and identifier review

- **Learning objective:** Separate row keys from predictive information.
- **Core concept:** Uniqueness and duplicate definitions.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Audit IDs and duplicate rows.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Audit report.
- **Acceptance criteria:** No identifier is treated as an ordinary predictor.
- **Estimated time:** 45–90 minutes
- **References:** Python collections docs; data profiling references.
- **Recommended commit:** `docs: day-013 duplicate and identifier review`
- **Status:** Planned — not started

## Day 014 — Cleaning policy

- **Learning objective:** Write auditable rules before applying transformations.
- **Core concept:** Bias introduced by deletion/imputation.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Create deterministic cleaning functions.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Cleaning module and tests.
- **Acceptance criteria:** Input preserved; output differences explained.
- **Estimated time:** 45–90 minutes
- **References:** pandas user guide: text, missing values, and types.
- **Recommended commit:** `feat: day-014 cleaning policy`
- **Status:** Planned — not started

## Day 015 — Validation report

- **Learning objective:** Summarize dataset quality and limitations.
- **Core concept:** Counts, denominators, uncertainty.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Produce a privacy-safe data quality report.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Report in reports/.
- **Acceptance criteria:** No raw rows, claims sourced to measured file.
- **Estimated time:** 45–90 minutes
- **References:** Data quality and responsible data documentation references.
- **Recommended commit:** `feat: day-015 validation report`
- **Status:** Planned — not started

## Day 016 — EDA: target and numeric features

- **Learning objective:** Describe distributions using training data.
- **Core concept:** Location, spread, skew, outliers.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Plot target and numeric distributions.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Notebook and figures.
- **Acceptance criteria:** Test partition excluded; axes and sample stated.
- **Estimated time:** 45–90 minutes
- **References:** Matplotlib tutorials; pandas plotting.
- **Recommended commit:** `feat: day-016 eda: target and numeric features`
- **Status:** Planned — not started

## Day 017 — EDA: categorical features

- **Learning objective:** Inspect category frequencies and missing categories.
- **Core concept:** Conditional proportions.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Plot service/contract categories.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Notebook figures.
- **Acceptance criteria:** Small denominators disclosed.
- **Estimated time:** 45–90 minutes
- **References:** pandas categorical data guide.
- **Recommended commit:** `feat: day-017 eda: categorical features`
- **Status:** Planned — not started

## Day 018 — EDA: relationships

- **Learning objective:** Explore pairwise associations without causal claims.
- **Core concept:** Correlation limits, confounding.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Compare features and churn by training split.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Notebook and notes.
- **Acceptance criteria:** No outcome leakage or causal language.
- **Estimated time:** 45–90 minutes
- **References:** SciPy statistics overview.
- **Recommended commit:** `feat: day-018 eda: relationships`
- **Status:** Planned — not started

## Day 019 — EDA: churn slices

- **Learning objective:** Study churn rates across meaningful groups.
- **Core concept:** Rates, denominators, uncertainty.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Compare contract, tenure, service slices.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Aggregate report.
- **Acceptance criteria:** Only aggregate values; sparse groups flagged.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn exploratory example documentation.
- **Recommended commit:** `feat: day-019 eda: churn slices`
- **Status:** Planned — not started

## Day 020 — EDA synthesis

- **Learning objective:** Turn exploration into testable model questions.
- **Core concept:** Hypothesis versus evidence.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Record candidate transformations and risks.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** EDA report and figures.
- **Acceptance criteria:** Each decision has provenance; test stays sealed.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn user guide; dataset publisher documentation.
- **Recommended commit:** `feat: day-020 eda synthesis`
- **Status:** Planned — not started

## Day 021 — Probability and conditional probability

- **Learning objective:** Interpret churn rates and conditional probabilities.
- **Core concept:** Bayes rule, base rates.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Work numerical synthetic examples.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Math note and exercises.
- **Acceptance criteria:** Answers derived by hand and checked.
- **Estimated time:** 45–90 minutes
- **References:** Khan Academy probability; SciPy stats guide.
- **Recommended commit:** `feat: day-021 probability and conditional probability`
- **Status:** Planned — not started

## Day 022 — Sampling and uncertainty

- **Learning objective:** Explain variability in subgroup rates.
- **Core concept:** Random variables, standard error, intervals.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Calculate interval examples.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Notebook/note.
- **Acceptance criteria:** Method and assumptions stated.
- **Estimated time:** 45–90 minutes
- **References:** OpenIntro Statistics: sampling distributions and intervals.
- **Recommended commit:** `feat: day-022 sampling and uncertainty`
- **Status:** Planned — not started

## Day 023 — Hypothesis tests

- **Learning objective:** Distinguish practical and statistical significance.
- **Core concept:** Null hypotheses, p-values, multiple tests.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Test one predeclared synthetic question.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Analysis note.
- **Acceptance criteria:** No causal interpretation; disclose multiplicity.
- **Estimated time:** 45–90 minutes
- **References:** OpenIntro Statistics: hypothesis tests; SciPy stats.
- **Recommended commit:** `feat: day-023 hypothesis tests`
- **Status:** Planned — not started

## Day 024 — Effect sizes and association

- **Learning objective:** Quantify strength beyond p-values.
- **Core concept:** Odds, risk difference, Cramers V.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Calculate selected descriptive associations.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Notebook.
- **Acceptance criteria:** Metric definitions and denominators correct.
- **Estimated time:** 45–90 minutes
- **References:** SciPy contingency tables and association measures.
- **Recommended commit:** `feat: day-024 effect sizes and association`
- **Status:** Planned — not started

## Day 025 — Statistical review

- **Learning objective:** Summarize uncertainty and dataset limits.
- **Core concept:** Selection bias and external validity.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Create a compact evidence table.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Statistical analysis report and test results.
- **Acceptance criteria:** Claims match computed evidence.
- **Estimated time:** 45–90 minutes
- **References:** OpenIntro Statistics and dataset limitations guidance.
- **Recommended commit:** `docs: day-025 statistical review`
- **Status:** Planned — not started

## Day 026 — Train/validation/test protocol

- **Learning objective:** Establish frozen partitions and split seeds.
- **Core concept:** Generalization and selection bias.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Create split utility for data at this stage.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Split module/tests.
- **Acceptance criteria:** Test set remains untouched.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn common pitfalls: data leakage.
- **Recommended commit:** `docs: day-026 train/validation/test protocol`
- **Status:** Planned — not started

## Day 027 — Categorical encoding

- **Learning objective:** Encode categories with unknown handling.
- **Core concept:** Indicator vectors and dimensionality.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Compare one-hot strategies on train/validation.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Feature note.
- **Acceptance criteria:** Vocabulary learned from train only.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn preprocessing: OneHotEncoder.
- **Recommended commit:** `feat: day-027 categorical encoding`
- **Status:** Planned — not started

## Day 028 — Numeric scaling and imputation

- **Learning objective:** Fit transforms only on training rows.
- **Core concept:** Mean/variance and imputation assumptions.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Build a fitted preprocessing pipeline.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Pipeline tests.
- **Acceptance criteria:** Validation transform never calls fit.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn Pipeline and preprocessing guide.
- **Recommended commit:** `feat: day-028 numeric scaling and imputation`
- **Status:** Planned — not started

## Day 029 — Feature engineering

- **Learning objective:** Create available-at-decision-time features.
- **Core concept:** Ratios, interactions, leakage.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Test candidate derived features.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Feature module.
- **Acceptance criteria:** No post-outcome variables; ablation documented.
- **Estimated time:** 45–90 minutes
- **References:** Feature-engineering documentation; data leakage guidance.
- **Recommended commit:** `feat: day-029 feature engineering`
- **Status:** Planned — not started

## Day 030 — ColumnTransformer and pipeline

- **Learning objective:** Bundle transformations and estimator interface.
- **Core concept:** Composition and fit/transform distinction.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Create baseline preprocessing pipeline.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Pipeline and tests.
- **Acceptance criteria:** Fit confined to training folds.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn ColumnTransformer/Pipeline.
- **Recommended commit:** `feat: day-030 columntransformer and pipeline`
- **Status:** Planned — not started

## Day 031 — Linear algebra review

- **Learning objective:** Understand feature matrices and model parameters.
- **Core concept:** Dot products, norms, matrix dimensions.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Manually compute small linear scores.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Learning note.
- **Acceptance criteria:** Dimensions reconcile.
- **Estimated time:** 45–90 minutes
- **References:** MIT OpenCourseWare linear algebra notes.
- **Recommended commit:** `docs: day-031 linear algebra review`
- **Status:** Planned — not started

## Day 032 — Gradient descent

- **Learning objective:** Understand iterative loss minimization.
- **Core concept:** Derivative, learning rate, gradient.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Implement scalar synthetic descent exercise.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Notebook exercise.
- **Acceptance criteria:** Loss decreases for chosen stable example.
- **Estimated time:** 45–90 minutes
- **References:** 3Blue1Brown: gradient descent; calculus notes.
- **Recommended commit:** `feat: day-032 gradient descent`
- **Status:** Planned — not started

## Day 033 — Logistic regression

- **Learning objective:** Fit a probabilistic linear classifier.
- **Core concept:** Sigmoid, log loss, regularization.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Train baseline with pipeline.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Baseline report.
- **Acceptance criteria:** No test-based tuning.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn LogisticRegression and probability calibration.
- **Recommended commit:** `feat: day-033 logistic regression`
- **Status:** Planned — not started

## Day 034 — Thresholds and baseline comparison

- **Learning objective:** Compare constant and logistic baselines.
- **Core concept:** Decision costs and thresholds.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Select provisional threshold on validation only.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Threshold note.
- **Acceptance criteria:** Test remains untouched; confusion matrix labeled.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn DummyClassifier, confusion_matrix, threshold tuning.
- **Recommended commit:** `feat: day-034 thresholds and baseline comparison`
- **Status:** Planned — not started

## Day 035 — Model diagnosis

- **Learning objective:** Inspect coefficients and residual errors.
- **Core concept:** Odds ratios and scale dependence.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Review synthetic or training/validation errors.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Error analysis.
- **Acceptance criteria:** Interpretation includes caveats.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn linear models and model inspection.
- **Recommended commit:** `feat: day-035 model diagnosis`
- **Status:** Planned — not started

## Day 036 — K-nearest neighbors

- **Learning objective:** Understand distance-based prediction.
- **Core concept:** Distance metrics and scaling.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Compare small k values on validation.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Experiment record.
- **Acceptance criteria:** Scaling fit on training folds.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn nearest neighbors.
- **Recommended commit:** `feat: day-036 k-nearest neighbors`
- **Status:** Planned — not started

## Day 037 — Decision trees

- **Learning objective:** Understand recursive partitioning.
- **Core concept:** Impurity, entropy/Gini.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Train a constrained tree.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Tree report.
- **Acceptance criteria:** Depth and split criteria explained.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn decision trees.
- **Recommended commit:** `feat: day-037 decision trees`
- **Status:** Planned — not started

## Day 038 — Tree overfitting

- **Learning objective:** Compare depth/leaf constraints.
- **Core concept:** Bias-variance intuition.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Plot train/validation behavior.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Experiment note.
- **Acceptance criteria:** No test set used for tuning.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn validation curves.
- **Recommended commit:** `feat: day-038 tree overfitting`
- **Status:** Planned — not started

## Day 039 — Support vector machines

- **Learning objective:** Understand margins and kernels.
- **Core concept:** Hinge loss, margin, support vectors.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Train scaled linear SVM.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Experiment record.
- **Acceptance criteria:** Probability need/calibration stated.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn SVM guide.
- **Recommended commit:** `feat: day-039 support vector machines`
- **Status:** Planned — not started

## Day 040 — SVM kernel comparison

- **Learning objective:** Compare linear and RBF boundaries.
- **Core concept:** Kernel similarity and C/gamma.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Run bounded validation comparison.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Experiment record.
- **Acceptance criteria:** Search space and scale documented.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn RBF kernel and SVC.
- **Recommended commit:** `feat: day-040 svm kernel comparison`
- **Status:** Planned — not started

## Day 041 — Random forests

- **Learning objective:** Understand bagging and feature subsampling.
- **Core concept:** Bootstrap and variance reduction.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Train forest baseline.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Experiment report.
- **Acceptance criteria:** Seed and compute budget recorded.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn ensemble methods.
- **Recommended commit:** `feat: day-041 random forests`
- **Status:** Planned — not started

## Day 042 — Forest diagnostics

- **Learning objective:** Inspect calibration, errors, and feature permutation.
- **Core concept:** Permutation importance limits.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Compare validation slices.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Analysis note.
- **Acceptance criteria:** Importance not presented as causality.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn permutation importance.
- **Recommended commit:** `feat: day-042 forest diagnostics`
- **Status:** Planned — not started

## Day 043 — XGBoost fundamentals

- **Learning objective:** Understand sequential boosting.
- **Core concept:** Gradient boosting intuition.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Train modest candidate after dependencies are scheduled.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Experiment report.
- **Acceptance criteria:** No test tuning; params recorded.
- **Estimated time:** 45–90 minutes
- **References:** XGBoost official Python tutorial.
- **Recommended commit:** `feat: day-043 xgboost fundamentals`
- **Status:** Planned — not started

## Day 044 — XGBoost validation

- **Learning objective:** Compare regularization and class weighting.
- **Core concept:** Loss and shrinkage.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Use bounded validation search.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Comparison table.
- **Acceptance criteria:** Compute and metric tradeoffs reported.
- **Estimated time:** 45–90 minutes
- **References:** XGBoost parameter guide.
- **Recommended commit:** `feat: day-044 xgboost validation`
- **Status:** Planned — not started

## Day 045 — LightGBM fundamentals

- **Learning objective:** Understand histogram-based boosting.
- **Core concept:** Leaf-wise growth and overfit risk.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Train a modest candidate.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Experiment report.
- **Acceptance criteria:** Version/platform compatibility recorded.
- **Estimated time:** 45–90 minutes
- **References:** LightGBM official documentation.
- **Recommended commit:** `feat: day-045 lightgbm fundamentals`
- **Status:** Planned — not started

## Day 046 — Boosting comparison

- **Learning objective:** Compare linear, forest, XGBoost, LightGBM.
- **Core concept:** Metric uncertainty and paired comparisons.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Evaluate identical folds.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Model comparison report.
- **Acceptance criteria:** No invented score; same data protocol.
- **Estimated time:** 45–90 minutes
- **References:** XGBoost and LightGBM docs; consistent evaluation protocol.
- **Recommended commit:** `feat: day-046 boosting comparison`
- **Status:** Planned — not started

## Day 047 — Model-selection review

- **Learning objective:** Select candidates for formal evaluation.
- **Core concept:** Selection bias and multiple comparisons.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Freeze shortlist and reasoning.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Model comparison report and experiment configuration.
- **Acceptance criteria:** Test partition remains sealed.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn model selection guide.
- **Recommended commit:** `docs: day-047 model-selection review`
- **Status:** Planned — not started

## Day 048 — Metric implementation

- **Learning objective:** Compute required classification metrics.
- **Core concept:** Confusion matrix derivations.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Test metric functions on hand-calculated fixture.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Metric module/tests.
- **Acceptance criteria:** Positive class explicit.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn metrics and confusion matrix.
- **Recommended commit:** `feat: day-048 metric implementation`
- **Status:** Planned — not started

## Day 049 — Precision-recall and ROC

- **Learning objective:** Compare threshold curves.
- **Core concept:** Ranking metrics and prevalence.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Plot validation curves.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Figures/report.
- **Acceptance criteria:** PR-AUC definition declared.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn ROC and precision-recall examples.
- **Recommended commit:** `feat: day-049 precision-recall and roc`
- **Status:** Planned — not started

## Day 050 — Cross-validation

- **Learning objective:** Use stratified folds when justified.
- **Core concept:** Fold variance and leakage.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Build reproducible CV evaluation.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Experiment config.
- **Acceptance criteria:** Pipeline refit inside every fold.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn cross-validation guide.
- **Recommended commit:** `feat: day-050 cross-validation`
- **Status:** Planned — not started

## Day 051 — Calibration

- **Learning objective:** Assess predicted probability reliability.
- **Core concept:** Brier score, reliability curve.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Compare calibration candidates on validation.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Calibration report.
- **Acceptance criteria:** No calibrator fit on test.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn calibration guide.
- **Recommended commit:** `feat: day-051 calibration`
- **Status:** Planned — not started

## Day 052 — Cost-sensitive threshold

- **Learning objective:** Choose threshold under stated synthetic business costs.
- **Core concept:** Expected cost.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Sensitivity analysis over costs.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Decision note.
- **Acceptance criteria:** Assumptions labeled hypothetical.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn cost-sensitive classification and threshold tuning.
- **Recommended commit:** `feat: day-052 cost-sensitive threshold`
- **Status:** Planned — not started

## Day 053 — Error and subgroup analysis

- **Learning objective:** Review false positives/negatives and subgroup limitations.
- **Core concept:** Rates and uncertainty.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Aggregate validation errors.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Fairness/error report.
- **Acceptance criteria:** No small-cell disclosures or unsupported claims.
- **Estimated time:** 45–90 minutes
- **References:** NIST AI RMF and scikit-learn metric docs.
- **Recommended commit:** `feat: day-053 error and subgroup analysis`
- **Status:** Planned — not started

## Day 054 — Nested selection protocol

- **Learning objective:** Estimate effects of model selection.
- **Core concept:** Nested CV logic.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Plan or run bounded nested evaluation.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Protocol report.
- **Acceptance criteria:** Outer folds isolated from tuning.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn nested CV and model selection.
- **Recommended commit:** `docs: day-054 nested selection protocol`
- **Status:** Planned — not started

## Day 055 — Evaluation freeze

- **Learning objective:** Freeze model, threshold, and protocol.
- **Core concept:** Holdout independence.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Write evaluation plan before final test.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Signed-off local plan.
- **Acceptance criteria:** No test metrics inspected early.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn common pitfalls and model evaluation.
- **Recommended commit:** `feat: day-055 evaluation freeze`
- **Status:** Planned — not started

## Day 056 — Final evaluation

- **Learning objective:** Run the frozen protocol once on held-out test.
- **Core concept:** Uncertainty and generalization.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Report prescribed metrics and calibration.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Final evaluation report.
- **Acceptance criteria:** Full provenance; no performance claim without output.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn RandomizedSearchCV.
- **Recommended commit:** `feat: day-056 final evaluation`
- **Status:** Planned — not started

## Day 057 — Search design

- **Learning objective:** Define bounded hyperparameter spaces.
- **Core concept:** Search cost and distributions.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Configure randomized search with CV.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Search configuration.
- **Acceptance criteria:** Budget/reproducibility documented.
- **Estimated time:** 45–90 minutes
- **References:** Optuna docs; bounded search design.
- **Recommended commit:** `feat: day-057 search design`
- **Status:** Planned — not started

## Day 058 — Bayesian or successive tuning

- **Learning objective:** Compare efficient tuning strategies.
- **Core concept:** Exploration versus exploitation.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Run limited validation-only optimization.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Experiment record.
- **Acceptance criteria:** Search seed and budget logged.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn threshold tuning guide.
- **Recommended commit:** `feat: day-058 bayesian or successive tuning`
- **Status:** Planned — not started

## Day 059 — Threshold optimization

- **Learning objective:** Optimize threshold on validation under cost scenarios.
- **Core concept:** Expected utility and constraints.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Compare thresholds then freeze.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Threshold analysis.
- **Acceptance criteria:** Never optimize on final test.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn model inspection and robustness references.
- **Recommended commit:** `feat: day-059 threshold optimization`
- **Status:** Planned — not started

## Day 060 — Robustness checks

- **Learning objective:** Check stability across splits and segments.
- **Core concept:** Variance and sensitivity.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Run perturbation/split checks.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Robustness note.
- **Acceptance criteria:** Limitations and negative findings retained.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn search and validation docs.
- **Recommended commit:** `feat: day-060 robustness checks`
- **Status:** Planned — not started

## Day 061 — Tuning review

- **Learning objective:** Choose model using predeclared priority metric.
- **Core concept:** Selection optimism.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Summarize search and compute cost.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Tuning results and selected configuration.
- **Acceptance criteria:** No cherry-picking.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn clustering guide.
- **Recommended commit:** `docs: day-061 tuning review`
- **Status:** Planned — not started

## Day 062 — Clustering foundations

- **Learning objective:** Understand unsupervised customer grouping.
- **Core concept:** Distance and scaling.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Create synthetic clustering example.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Learning note.
- **Acceptance criteria:** Clusters are descriptive, not labels.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn KMeans.
- **Recommended commit:** `docs: day-062 clustering foundations`
- **Status:** Planned — not started

## Day 063 — K-means

- **Learning objective:** Fit and inspect k-means.
- **Core concept:** Centroids, inertia.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Scale using training-fitted transformations.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Experiment.
- **Acceptance criteria:** Seed and k rationale recorded.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn silhouette score and clustering guide.
- **Recommended commit:** `feat: day-063 k-means`
- **Status:** Planned — not started

## Day 064 — Choosing cluster counts

- **Learning objective:** Compare silhouette and stability.
- **Core concept:** Within/between dispersion.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Evaluate several bounded k values.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Cluster report.
- **Acceptance criteria:** No claim of objectively true segments.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn cluster evaluation.
- **Recommended commit:** `feat: day-064 choosing cluster counts`
- **Status:** Planned — not started

## Day 065 — Segment profiles

- **Learning objective:** Describe groups using aggregates.
- **Core concept:** Standardized versus original units.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Profile training clusters.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Aggregate table/figure.
- **Acceptance criteria:** Small groups and privacy reviewed.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn clustering stability literature.
- **Recommended commit:** `feat: day-065 segment profiles`
- **Status:** Planned — not started

## Day 066 — Segment limitations

- **Learning objective:** Test stability and practical interpretability.
- **Core concept:** Cluster assignment uncertainty.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Compare seeds and held-out assignment.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Cluster evaluation report and plots.
- **Acceptance criteria:** Do not call clusters customer identities.
- **Estimated time:** 45–90 minutes
- **References:** SHAP documentation and NIST AI RMF.
- **Recommended commit:** `feat: day-066 segment limitations`
- **Status:** Planned — not started

## Day 067 — Explainability foundations

- **Learning objective:** Distinguish global and local explanation.
- **Core concept:** Conditional dependence caveats.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Explain a synthetic classifier.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Learning note.
- **Acceptance criteria:** Associations not causal.
- **Estimated time:** 45–90 minutes
- **References:** scikit-learn permutation importance.
- **Recommended commit:** `docs: day-067 explainability foundations`
- **Status:** Planned — not started

## Day 068 — Permutation importance

- **Learning objective:** Measure validation-score changes.
- **Core concept:** Permutation and correlated features.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Run repeated permutations.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Importance report.
- **Acceptance criteria:** Validation only; uncertainty shown.
- **Estimated time:** 45–90 minutes
- **References:** SHAP documentation: explainers and background data.
- **Recommended commit:** `feat: day-068 permutation importance`
- **Status:** Planned — not started

## Day 069 — SHAP overview

- **Learning objective:** Explain additive attribution assumptions.
- **Core concept:** Shapley values.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Select supported model/explainer.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Experiment note.
- **Acceptance criteria:** Background data and explainer declared.
- **Estimated time:** 45–90 minutes
- **References:** SHAP documentation; privacy-safe explanation practice.
- **Recommended commit:** `feat: day-069 shap overview`
- **Status:** Planned — not started

## Day 070 — Local explanations

- **Learning objective:** Inspect representative errors and predictions.
- **Core concept:** Baseline expectation and contributions.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Explain synthetic or permitted aggregate-safe cases.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Explanation examples.
- **Acceptance criteria:** No private customer row published.
- **Estimated time:** 45–90 minutes
- **References:** SHAP documentation and responsible ML resources.
- **Recommended commit:** `feat: day-070 local explanations`
- **Status:** Planned — not started

## Day 071 — XAI review

- **Learning objective:** Compare explanations and limitations.
- **Core concept:** Stability and causality.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Review explanation consistency.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Explainability report and figures.
- **Acceptance criteria:** No retention action treated as proven.
- **Estimated time:** 45–90 minutes
- **References:** PyTorch tensor and autograd tutorials.
- **Recommended commit:** `docs: day-071 xai review`
- **Status:** Planned — not started

## Day 072 — PyTorch tensors

- **Learning objective:** Learn tensors, shapes, and autograd.
- **Core concept:** Tensor operations and derivatives.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Build a small synthetic tensor exercise.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Notebook.
- **Acceptance criteria:** Seed and dimensions stated.
- **Estimated time:** 45–90 minutes
- **References:** PyTorch neural network tutorial.
- **Recommended commit:** `feat: day-072 pytorch tensors`
- **Status:** Planned — not started

## Day 073 — Neural network modules

- **Learning objective:** Build a small feed-forward classifier.
- **Core concept:** Activations and parameter counts.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Train on synthetic/tabular training partition.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Model code/report.
- **Acceptance criteria:** Validation-only model selection.
- **Estimated time:** 45–90 minutes
- **References:** PyTorch training a classifier tutorial.
- **Recommended commit:** `feat: day-073 neural network modules`
- **Status:** Planned — not started

## Day 074 — Training loops

- **Learning objective:** Implement optimizer, batches, and checkpoints.
- **Core concept:** Gradient and optimization.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Write a bounded training loop.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Training module/tests.
- **Acceptance criteria:** Reproducible settings and stopping rule.
- **Estimated time:** 45–90 minutes
- **References:** PyTorch regularization docs/tutorials.
- **Recommended commit:** `feat: day-074 training loops`
- **Status:** Planned — not started

## Day 075 — Regularization

- **Learning objective:** Compare dropout/weight decay.
- **Core concept:** Generalization and regularization.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Run small controlled experiment.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Experiment report.
- **Acceptance criteria:** Same validation protocol.
- **Estimated time:** 45–90 minutes
- **References:** PyTorch ONNX export docs; sklearn-onnx supported models.
- **Recommended commit:** `feat: day-075 regularization`
- **Status:** Planned — not started

## Day 076 — Rust fundamentals, ownership, and borrowing

- **Learning objective:** Explain Rust ownership, moves, references, borrowing, and lifetime intuition.
- **Core concept:** Ownership enforces valid access and memory safety without a garbage collector.
- **Mathematics:** Identify the type, state, or numeric invariant relevant to the day's topic and trace one small example manually.
- **Implementation task:** Trace moves, shared/mutable borrows, and scope on paper; compile tiny isolated examples.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** A focused learning note, implementation, and relevant test or evidence.
- **Acceptance criteria:** Draw and explain which binding owns a value and how long each borrow remains valid.
- **Estimated time:** 45–90 minutes
- **References:** Rust Book: ownership, references, borrowing.
- **Recommended commit:** `feat: day-076 rust fundamentals`
- **Status:** Planned — not started

## Day 077 — Structs, enums, traits, and error handling

- **Learning objective:** Represent data with Rust types and propagate expected failures explicitly.
- **Core concept:** Structs group fields; enums model alternatives; traits express shared behavior; Result and Option encode absence/failure.
- **Mathematics:** Identify the type, state, or numeric invariant relevant to the day's topic and trace one small example manually.
- **Implementation task:** Model a small telecom value using struct/enum and return a typed Result from a pure function.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** A focused learning note, implementation, and relevant test or evidence.
- **Acceptance criteria:** Examples compile and include a handled success and error branch.
- **Estimated time:** 45–90 minutes
- **References:** Rust Book: structs, enums, traits, and error handling.
- **Recommended commit:** `feat: day-077 rust types and errors`
- **Status:** Planned — not started

## Day 078 — Axum, Tokio, routing, and state

- **Learning objective:** Explain async execution and assemble a small typed HTTP service.
- **Core concept:** Async/await cooperatively yields; Tokio schedules tasks; Axum composes routes and shared state.
- **Mathematics:** Identify the type, state, or numeric invariant relevant to the day's topic and trace one small example manually.
- **Implementation task:** Build a health route and one integration test; verify stable dependency versions first.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** A focused learning note, implementation, and relevant test or evidence.
- **Acceptance criteria:** Service starts, responds to health request, and shuts down cleanly.
- **Estimated time:** 45–90 minutes
- **References:** Axum documentation; Tokio tutorial; Tower documentation.
- **Recommended commit:** `feat: day-078 axum and tokio`
- **Status:** Planned — not started

## Day 079 — PostgreSQL, SQLx, and migrations

- **Learning objective:** Persist a small record using schema migrations and parameterized queries.
- **Core concept:** Relational constraints, transactions, migration history, compile-time/runtime query checks.
- **Mathematics:** Identify the type, state, or numeric invariant relevant to the day's topic and trace one small example manually.
- **Implementation task:** Add a local development database path and one repository operation; never commit credentials.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** A focused learning note, implementation, and relevant test or evidence.
- **Acceptance criteria:** Migration applies reproducibly and query parameters prevent SQL concatenation.
- **Estimated time:** 45–90 minutes
- **References:** SQLx documentation; PostgreSQL tutorial; SQLx migration guide.
- **Recommended commit:** `feat: day-079 postgres and sqlx`
- **Status:** Planned — not started

## Day 080 — REST API and request validation

- **Learning objective:** Define an MVP request/response contract with bounded validation errors.
- **Core concept:** HTTP methods/statuses, DTOs, validation invariants, safe error responses.
- **Mathematics:** Identify the type, state, or numeric invariant relevant to the day's topic and trace one small example manually.
- **Implementation task:** Implement and test the health and planned churn request contract without a model until it exists.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** A focused learning note, implementation, and relevant test or evidence.
- **Acceptance criteria:** Invalid input receives a stable client error; internal details are not exposed.
- **Estimated time:** 45–90 minutes
- **References:** HTTP semantics; Axum extractors; Validator documentation.
- **Recommended commit:** `feat: day-080 api validation`
- **Status:** Planned — not started

## Day 081 — Python model export to ONNX

- **Learning objective:** Check whether a fitted preprocessing-plus-model pipeline exports compatibly.
- **Core concept:** ONNX graph operators, opsets, tensor types, converter coverage.
- **Mathematics:** Identify the type, state, or numeric invariant relevant to the day's topic and trace one small example manually.
- **Implementation task:** Export a selected pipeline only if supported; record versions and artifact contract.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** A focused learning note, implementation, and relevant test or evidence.
- **Acceptance criteria:** Unsupported operators stop the path and trigger a documented alternative review.
- **Estimated time:** 45–90 minutes
- **References:** sklearn-onnx supported converters; ONNX documentation.
- **Recommended commit:** `feat: day-081 export model to onnx`
- **Status:** Planned — not started

## Day 082 — ONNX Runtime using Rust

- **Learning objective:** Load a reviewed ONNX artifact with a stable Rust runtime.
- **Core concept:** Tensor shape/dtype, runtime compatibility, owned buffers, numerical precision.
- **Mathematics:** Identify the type, state, or numeric invariant relevant to the day's topic and trace one small example manually.
- **Implementation task:** Run a fixed synthetic fixture through ort after verifying stable crate and platform support.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** A focused learning note, implementation, and relevant test or evidence.
- **Acceptance criteria:** Output shape, class order, and probability semantics match the artifact contract.
- **Estimated time:** 45–90 minutes
- **References:** ort Rust documentation; ONNX Runtime compatibility matrix.
- **Recommended commit:** `feat: day-082 rust onnx runtime`
- **Status:** Planned — not started

## Day 083 — Integrate model inference with REST API

- **Learning objective:** Connect validated input, shared preprocessing contract, and inference response.
- **Core concept:** Bounded blocking work, latency budgets, model lifecycle, feature schema.
- **Mathematics:** Identify the type, state, or numeric invariant relevant to the day's topic and trace one small example manually.
- **Implementation task:** Implement the single-customer churn prediction path only when export/runtime gates pass.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** A focused learning note, implementation, and relevant test or evidence.
- **Acceptance criteria:** Request validation and inference response use the documented feature contract.
- **Estimated time:** 45–90 minutes
- **References:** Axum docs; Tokio blocking guidance; inference contract.
- **Recommended commit:** `feat: day-083 inference api`
- **Status:** Planned — not started

## Day 084 — Python and Rust prediction parity

- **Learning objective:** Compare Python pipeline, ONNX runtime, and Rust outputs on fixed cases.
- **Core concept:** Absolute and relative tolerance; floating point accumulation; class mapping.
- **Mathematics:** Identify the type, state, or numeric invariant relevant to the day's topic and trace one small example manually.
- **Implementation task:** Run typical, boundary, missing/unknown cases against deterministic synthetic fixtures.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** A focused learning note, implementation, and relevant test or evidence.
- **Acceptance criteria:** Tolerance is justified and all probabilities/classes agree within contract.
- **Estimated time:** 45–90 minutes
- **References:** ONNX Runtime docs; NumPy testing tolerance guidance; inference contract.
- **Recommended commit:** `test: day-084 python rust parity`
- **Status:** Planned — not started

## Day 085 — OpenAPI documentation

- **Learning objective:** Describe the implemented MVP endpoints and validation contract.
- **Core concept:** Schema compatibility, required/optional fields, operation identifiers.
- **Mathematics:** Identify the type, state, or numeric invariant relevant to the day's topic and trace one small example manually.
- **Implementation task:** Generate OpenAPI with utoipa and review Swagger UI exposure.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** A focused learning note, implementation, and relevant test or evidence.
- **Acceptance criteria:** Generated docs match runtime behavior and reveal no unsupported endpoint claims.
- **Estimated time:** 45–90 minutes
- **References:** utoipa documentation; OpenAPI specification; Swagger UI docs.
- **Recommended commit:** `docs: day-085 openapi`
- **Status:** Planned — not started

## Day 086 — Next.js foundations

- **Learning objective:** Create a typed and accessible dashboard shell for the churn workflow.
- **Core concept:** Client/server boundaries, components, state, form semantics.
- **Mathematics:** Identify the type, state, or numeric invariant relevant to the day's topic and trace one small example manually.
- **Implementation task:** Initialize Next.js and TypeScript only when this phase begins; add a responsive shell.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** A focused learning note, implementation, and relevant test or evidence.
- **Acceptance criteria:** App builds and core form controls are keyboard accessible.
- **Estimated time:** 45–90 minutes
- **References:** Next.js App Router docs; TypeScript handbook; WCAG quick reference.
- **Recommended commit:** `feat: day-086 nextjs foundation`
- **Status:** Planned — not started

## Day 087 — Next.js foundations

- **Learning objective:** Create typed dashboard shell.
- **Core concept:** Client/server boundaries.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Set up Next.js, TypeScript, Tailwind.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Dashboard app.
- **Acceptance criteria:** No secret keys in browser bundle.
- **Estimated time:** 45–90 minutes
- **References:** React accessibility docs; Next.js forms.
- **Recommended commit:** `docs: day-087 next.js foundations`
- **Status:** Planned — not started

## Day 088 — Prediction form

- **Learning objective:** Build an accessible customer-feature form.
- **Core concept:** Input constraints and UX.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Create form schema aligned with API.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** UI and component checks.
- **Acceptance criteria:** Validation mirrors contract; explain required fields.
- **Estimated time:** 45–90 minutes
- **References:** Fetch API, TypeScript, and Next.js error handling docs.
- **Recommended commit:** `feat: day-088 prediction form`
- **Status:** Planned — not started

## Day 089 — API client and errors

- **Learning objective:** Handle loading, success, validation, and server failures.
- **Core concept:** Async state transitions.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Add typed client and synthetic mock states.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Dashboard integration layer.
- **Acceptance criteria:** No fabricated live prediction.
- **Estimated time:** 45–90 minutes
- **References:** Plotly docs; accessible data visualization guidance.
- **Recommended commit:** `feat: day-089 api client and errors`
- **Status:** Planned — not started

## Day 090 — Analytics presentation

- **Learning objective:** Present measured aggregate outputs transparently.
- **Core concept:** Rates, intervals, thresholds.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Design empty/loading/data provenance states.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Dashboard views.
- **Acceptance criteria:** Only backed-by-data outputs shown.
- **Estimated time:** 45–90 minutes
- **References:** Next.js and Axum docs; CORS specification.
- **Recommended commit:** `feat: day-090 analytics presentation`
- **Status:** Planned — not started

## Day 091 — Frontend/backend integration

- **Learning objective:** Connect UI to locally running Rust service.
- **Core concept:** CORS, request lifecycle.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Exercise prediction flow end-to-end.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Integration evidence.
- **Acceptance criteria:** No public unauthenticated production exposure.
- **Estimated time:** 45–90 minutes
- **References:** Docker getting-started guide.
- **Recommended commit:** `feat: day-091 frontend/backend integration`
- **Status:** Planned — not started

## Day 092 — Docker basics

- **Learning objective:** Containerize components for local reproducibility.
- **Core concept:** Image layers and runtime config.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Write minimal API and dashboard build containers.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Dockerfiles.
- **Acceptance criteria:** No secret baked into image.
- **Estimated time:** 45–90 minutes
- **References:** GitHub Actions security hardening; Dependabot docs.
- **Recommended commit:** `feat: day-092 docker basics`
- **Status:** Planned — not started

## Day 093 — CI/CD hardening

- **Learning objective:** Extend quality and integration workflows.
- **Core concept:** Least privilege and supply chain.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Add cache, dependency review, artifact checks.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Workflow updates.
- **Acceptance criteria:** Pin/review actions and permissions.
- **Estimated time:** 45–90 minutes
- **References:** MLflow tracking docs.
- **Recommended commit:** `feat: day-093 ci/cd hardening`
- **Status:** Planned — not started

## Day 094 — Experiment tracking

- **Learning objective:** Track configuration, hashes, and outcomes.
- **Core concept:** Lineage and reproducibility.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Introduce MLflow locally.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Experiment records.
- **Acceptance criteria:** No data/secrets uploaded externally.
- **Estimated time:** 45–90 minutes
- **References:** NIST AI RMF; Evidently drift documentation for study.
- **Recommended commit:** `feat: day-094 experiment tracking`
- **Status:** Planned — not started

## Day 095 — Monitoring and drift simulation

- **Learning objective:** Simulate schema, feature, and score drift safely.
- **Core concept:** Distribution shift.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Add synthetic drift checks and documented triggers.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Monitoring note/tests.
- **Acceptance criteria:** No claim of production detection.
- **Estimated time:** 45–90 minutes
- **References:** Pytest, SQLx and API contract testing docs.
- **Recommended commit:** `feat: day-095 monitoring and drift simulation`
- **Status:** Planned — not started

## Day 096 — Integration testing

- **Learning objective:** Exercise Python export → Rust API → UI contracts.
- **Core concept:** Contract and failure testing.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Create synthetic full-flow tests.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Integration test suite.
- **Acceptance criteria:** No private data; expected errors covered.
- **Estimated time:** 45–90 minutes
- **References:** OWASP ASVS/API Security Top 10; data privacy guidance.
- **Recommended commit:** `feat: day-096 integration testing`
- **Status:** Planned — not started

## Day 097 — Security and privacy review

- **Learning objective:** Review auth, authorization, logging, limits, data retention.
- **Core concept:** Threat boundaries.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Address findings with small tested changes.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Security checklist/evidence.
- **Acceptance criteria:** No deployment until high-risk findings resolved.
- **Estimated time:** 45–90 minutes
- **References:** Docker Compose docs; deployment provider docs to be reviewed at decision time.
- **Recommended commit:** `docs: day-097 security and privacy review`
- **Status:** Planned — not started

## Day 098 — Deployment readiness

- **Learning objective:** Assess environment and costs before selecting hosting.
- **Core concept:** Capacity and operational tradeoffs.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Write deployment plan and local runbook.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Readiness decision.
- **Acceptance criteria:** No paid provisioning without separate approval.
- **Estimated time:** 45–90 minutes
- **References:** Diátaxis documentation framework; model/data cards literature.
- **Recommended commit:** `feat: day-098 deployment readiness`
- **Status:** Planned — not started

## Day 099 — Final documentation

- **Learning objective:** Reconcile docs, roadmap, data/model cards, limitations.
- **Core concept:** Evidence quality.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Complete reproducible user and maintainer guides.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Release documentation.
- **Acceptance criteria:** No fabricated scores or unsupported claims.
- **Estimated time:** 45–90 minutes
- **References:** Semantic Versioning; Keep a Changelog; GitHub Releases docs.
- **Recommended commit:** `docs: day-099 final documentation`
- **Status:** Planned — not started

## Day 100 — Final release

- **Learning objective:** Tag an evidence-backed educational release.
- **Core concept:** Versioning and changelog.
- **Mathematics:** As appropriate to the named topic; write a small hand calculation before relying on a library.
- **Implementation task:** Run final checks; prepare release notes.
- **Checklist:** [ ] Review current roadmap progress and scope  [ ] Explain the concept in own words  [ ] Complete the bounded task  [ ] Run relevant checks  [ ] Answer five evaluation questions in chat
- **Expected files:** Release candidate.
- **Acceptance criteria:** Only release if all gates pass; unresolved work listed.
- **Estimated time:** 45–90 minutes
- **References:** Official documentation for the named library or concept; record the exact version used.
- **Recommended commit:** `feat: day-100 final release`
- **Status:** Planned — not started
