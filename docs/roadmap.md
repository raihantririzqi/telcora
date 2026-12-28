# 100-day learning roadmap

**Verified progress** · 7/100 days complete (7%) · Days 001–007 completed

[Day 001 checklist](#day-001--initialize-the-learning-workspace) · [Day 002 checklist](#day-002--python-values-and-functions) · [Day 003 checklist](#day-003--python-collections) · [Day 004 checklist](#day-004--control-flow-and-comprehensions) · [Day 005 checklist](#day-005--modules-imports-and-exceptions) · [Day 006 checklist](#day-006--numpy-arrays) · [Day 007 checklist](#day-007--numpy-operations) · [Phase overview](../ROADMAP.md)

<details>
<summary>Jump to any day</summary>

- [001](#day-001--initialize-the-learning-workspace) · [002](#day-002--python-values-and-functions) · [003](#day-003--python-collections) · [004](#day-004--control-flow-and-comprehensions) · [005](#day-005--modules-imports-and-exceptions) — Project initialization and Python fundamentals
- [006](#day-006--numpy-arrays) · [007](#day-007--numpy-operations) · [008](#day-008--pandas-foundations) · [009](#day-009--dataset-acquisition-and-provenance) · [010](#day-010--dataset-schema-and-split-reservation) — NumPy, Pandas, and dataset understanding
- [011](#day-011--missingness-and-data-types) · [012](#day-012--deterministic-validation) · [013](#day-013--duplicate-and-identifier-review) · [014](#day-014--cleaning-policy) · [015](#day-015--validation-report) — Data cleaning and validation
- [016](#day-016--eda-target-and-numeric-features) · [017](#day-017--eda-categorical-features) · [018](#day-018--eda-relationships) · [019](#day-019--eda-churn-slices) · [020](#day-020--eda-synthesis) — Exploratory data analysis
- [021](#day-021--probability-and-conditional-probability) · [022](#day-022--sampling-and-uncertainty) · [023](#day-023--hypothesis-tests) · [024](#day-024--effect-sizes-and-association) · [025](#day-025--statistical-review) — Statistics and probability
- [026](#day-026--trainvalidationtest-protocol) · [027](#day-027--categorical-encoding) · [028](#day-028--numeric-scaling-and-imputation) · [029](#day-029--feature-engineering) · [030](#day-030--columntransformer-and-pipeline) — Feature engineering and preprocessing
- [031](#day-031--linear-algebra-review) · [032](#day-032--gradient-descent) · [033](#day-033--logistic-regression) · [034](#day-034--thresholds-and-baseline-comparison) · [035](#day-035--model-diagnosis) — Linear algebra, gradient descent, logistic regression
- [036](#day-036--k-nearest-neighbors) · [037](#day-037--decision-trees) · [038](#day-038--tree-overfitting) · [039](#day-039--support-vector-machines) · [040](#day-040--svm-kernel-comparison) — KNN and decision trees
- [041](#day-041--random-forests) · [042](#day-042--forest-diagnostics) · [043](#day-043--xgboost-fundamentals) · [044](#day-044--xgboost-validation) · [045](#day-045--lightgbm-fundamentals) — Random forests and SVM
- [046](#day-046--boosting-comparison) · [047](#day-047--model-selection-review) · [048](#day-048--metric-implementation) · [049](#day-049--precision-recall-and-roc) · [050](#day-050--cross-validation) — XGBoost and LightGBM
- [051](#day-051--calibration) · [052](#day-052--cost-sensitive-threshold) · [053](#day-053--error-and-subgroup-analysis) · [054](#day-054--nested-selection-protocol) · [055](#day-055--evaluation-freeze) — Evaluation and cross-validation
- [056](#day-056--final-evaluation) · [057](#day-057--search-design) · [058](#day-058--bayesian-or-successive-tuning) · [059](#day-059--threshold-optimization) · [060](#day-060--robustness-checks) — Hyperparameter optimization
- [061](#day-061--tuning-review) · [062](#day-062--clustering-foundations) · [063](#day-063--k-means) · [064](#day-064--choosing-cluster-counts) · [065](#day-065--segment-profiles) — Segmentation and clustering
- [066](#day-066--segment-limitations) · [067](#day-067--explainability-foundations) · [068](#day-068--permutation-importance) · [069](#day-069--shap-overview) · [070](#day-070--local-explanations) — Explainable AI
- [071](#day-071--xai-review) · [072](#day-072--pytorch-tensors) · [073](#day-073--neural-network-modules) · [074](#day-074--training-loops) · [075](#day-075--regularization) — Neural networks with PyTorch
- [076](#day-076--rust-fundamentals-ownership-and-borrowing) · [077](#day-077--structs-enums-traits-and-error-handling) · [078](#day-078--axum-tokio-routing-and-state) · [079](#day-079--postgresql-sqlx-and-migrations) · [080](#day-080--rest-api-and-request-validation) — Rust fundamentals and REST service
- [081](#day-081--python-model-export-to-onnx) · [082](#day-082--onnx-runtime-using-rust) · [083](#day-083--integrate-model-inference-with-rest-api) · [084](#day-084--python-and-rust-prediction-parity) · [085](#day-085--openapi-documentation) — ONNX and inference documentation
- [086](#day-086--nextjs-foundations) · [087](#day-087--nextjs-foundations) · [088](#day-088--prediction-form) · [089](#day-089--api-client-and-errors) · [090](#day-090--analytics-presentation) — Next.js dashboard and API integration
- [091](#day-091--frontendbackend-integration) · [092](#day-092--docker-basics) · [093](#day-093--cicd-hardening) · [094](#day-094--experiment-tracking) · [095](#day-095--monitoring-and-drift-simulation) — Docker, CI/CD, MLOps, monitoring
- [096](#day-096--integration-testing) · [097](#day-097--security-and-privacy-review) · [098](#day-098--deployment-readiness) · [099](#day-099--final-documentation) · [100](#day-100--final-release) — Integration, readiness, docs, release

</details>

## How to use the checklist

- Start with the first unchecked item for the requested day. Allow 45–90 minutes.
- Review the previous work and today's goal. Trace one example by hand before running code.
- Change `- [ ]` to `- [x]` only after checking the result. Keep evidence with the exercise, test or required technical report.
- Set a day to **In progress** when work starts. Set it to **Completed** only when all tasks and acceptance checks are verified. Update the completed-day count at the top.
- Leave future tasks unchecked. A suggested commit message does not authorize a commit or push.

Follow the [phase gates](../ROADMAP.md#phase-gates) for data access, training, export, inference and deployment.

## Day 001 — Initialize the learning workspace

**Status** · Completed

Verify that a fresh workspace can run the Python package and Rust startup checks.

### Setup and verification

- [x] Identify the roles of `src/telcora/`, `api/`, `tests/` and the reserved `dashboard/` directory.
- [x] Set up Python 3.12 with `uv` and install the development dependencies from `uv.lock`.
- [x] Check that [the Python smoke test](../tests/test_project.py) imports the installed package without changing `sys.path`.
- [x] Set up stable Rust, rustfmt and Clippy. Keep the package manifest and lockfile in `api/`.
- [x] Run the [Rust executable](../api/src/main.rs) and verify its output and exit status with the [startup test](../api/tests/startup.rs).
- [x] Confirm the workspace has no dataset, trained model, prediction endpoint or running dashboard.
- [x] Run `make check` and the pre-commit checks. Verify Python and Rust formatting, linting and tests.
- [x] Verify the public repository, the initial push to `main`, the initial [CI workflow](../.github/workflows/ci.yml) run and all 13 repository topics.

**Deliverable** · Reproducible Python and Rust workspace with local checks and CI.

**Acceptance criteria** · The setup checks pass and the initial repository, push, topics and CI run are verified. The Rust executable prints its startup message and exits successfully.

<details>
<summary>References and suggested commit</summary>

[Python, packaging, uv, Cargo and Rust resources](resources.md)

`chore: day-001 initialize the learning workspace`

</details>

## Day 002 — Python values and functions

**Status** · Completed

Use [the Python exercise file](../exercises/day_002_values_functions.py) to practice types, local scope, immutable values and pure functions. Assume a fixed monthly tariff. Use integer rupiah for the base charge and a decimal fraction for the discount rate.

### Exercises 01–03 · Values and calculations

- [x] **01** Declare a synthetic customer ID, name, tenure, monthly charge, discount rate and active flag with type hints.
- [x] Print the values and types of `customer_id`, `monthly_charge`, `discount_rate` and `is_active`.
- [x] Also print the values and types of `customer_name` and `tenure_months`. Check for `str` and `int` respectively.
- [x] **02** Use f-strings to display all six fields and show the discount as a percentage.
- [x] Format the monthly charge with a thousands separator. Check that `150_000` displays as `Rp150,000`.
- [x] **03** Compute total charges, annual charges, discount, net monthly charges and tenure in years. Check the results for 24 months at Rp150,000 with a 10% discount against the examples below.

### Exercises 04–08 · Functions

- [x] **04** Return the total for a fixed monthly rate. Check `calculate_total_charges(150_000, 24) == 3_600_000`.
- [x] **05** Multiply the monthly charge by 12. Check `calculate_annual_charges(150_000) == 1_800_000`.
- [x] **06** Multiply the monthly charge by the discount rate. Check `calculate_discount(150_000, 0.10) == 15_000.0`.
- [x] **07** Reuse `calculate_discount` in `calculate_net_charges`. Check `calculate_net_charges(150_000, 0.10) == 135_000.0`.
- [x] **08** Divide months by 12. Check `convert_months_to_years(24) == 2.0` and `convert_months_to_years(18) == 1.5`.
- [x] Specify parameter and return types for each function. Return calculated values and keep printing outside the functions.

### Exercises 09–10 · Scope and tests

- [x] **09** Call `change_charge`. Check that `monthly_charge` remains `150_000` while `new_charge` becomes `200_000`.
- [x] **10** Add one passing assertion for each of the five calculation functions.
- [x] Save two additional assertions per calculation function in the exercise file. Include zero months, zero charge, 0% and 100% discounts, and a fractional year.
- [x] Run `uv run --locked python exercises/day_002_values_functions.py` and verify all 15 assertions pass.
- [x] Run `make check` and verify the formatting, lint and test results.
- [x] Check that Pytest runs the exercise and verifies the displayed output and the two values from the scope example.

**Deliverable** · [Exercises 01–10](../exercises/day_002_values_functions.py) with runnable examples and assertions.

**Acceptance criteria** · Each function declares its inputs and output. The examples run successfully and all 15 assertions pass.

**Evidence** · [The billing test](../tests/test_day_002.py) runs the exercise and checks the displayed types, currency format and scope example as part of `make check`.

<details>
<summary>References and suggested commit</summary>

[Python tutorial](resources.md#python-and-tooling) — built-in types and defining functions.

`feat: day-002 python values and functions`

</details>

## Day 003 — Python collections

**Status** · Completed

Choose a collection for each task using three synthetic subscriptions.

**Concepts** · Hashing, identity versus equality, complexity intuition.

- [x] **01** Store three dictionaries in a list. Check that C001 and C003 use Basic and C002 uses Premium.
- [x] **02** Pair the first customer ID and plan in a tuple. Unpack it and check for `("C001", "Basic")`.
- [x] **03** Predict two unique plans from Basic, Premium, Basic. Verify that the set contains exactly Basic and Premium.
- [x] **04** Compare equality and identity. Two separately created dictionaries have equal contents but distinct identities. Changing `customer_c` changes `customer_a` because both names refer to the same dictionary. The copy is equal but distinct.
- [x] **05** Check membership of Ultra in both collections, inspect hashes and run the five assertions. List membership scans up to n items. Set membership uses hashing and takes constant time on average.
- [x] **Acceptance criteria** · Manually compare the list, tuple, set and identity results with the expectations above. Set display order and string hash values can vary between runs.

**Deliverable** · [Collection exercises 01–05](../exercises/day_003_collections.py) and [checks for the transformations](../tests/test_day_003.py).

<details>
<summary>References and suggested commit</summary>

Python tutorial: data structures.

`feat: day-003 python collections`

</details>

## Day 004 — Control flow and comprehensions

**Status** · Completed

Work through [the Day 004 exercise](../exercises/day_004_control_flow.py) using the three synthetic subscriptions from Day 003.

**Concepts** · Boolean logic, loop invariants.

- [x] **01** Add boolean `is_active` values. C001 and C003 are active. C002 is inactive.
- [x] **02** Use a `for` loop and `if/else` in `count_subscriptions`. Return active and inactive counts in that order. After each iteration their sum should equal the number of records processed.
- [x] **03** Use a list comprehension in `select_active` to return the active records in input order. Expect C001 and C003 for the mixed example.
- [x] **04** Add assertions for each example. The counts must sum to the input length and the number of selected records must match the active count.
- [x] **Acceptance criteria** · Verify counts of `(0, 0)` for empty input, `(0, 1)` for C002 alone and `(2, 1)` for the mixed input. Check the selected records in all three cases.

**Deliverable** · A working script and tests. Run `uv run --locked python exercises/day_004_control_flow.py` to check the examples, then run `make check`.

**Evidence** · [The subscription test](../tests/test_day_004.py) runs the three examples and checks an all-active list in reverse ID order with a different plan.

<details>
<summary>References and suggested commit</summary>

Python tutorial: control flow.

`feat: day-004 control flow and comprehensions`

</details>

## Day 005 — Modules, imports, and exceptions

**Status** · Completed

Share the fixed-rate billing calculation between Days 002 and 005. The caller decides how to display results and handle an invalid duration.

**Concepts** · Call stack and exception propagation.

- [x] **01** Move `calculate_total_charges` to [telcora.billing](../src/telcora/billing.py). Import it in both exercises and keep printing in the scripts.
- [x] **02** Raise `ValueError` for negative months. Catch it in `show_total` and continue to the next example.
- [x] **03** Check that 24 months at Rp150,000 return Rp3,600,000, zero months return zero and a negative month count raises the expected exception.
- [x] **Acceptance criteria** · Run the exercise from outside the project with Python in isolated mode. The installed package imports without changing `sys.path`, and the zero-month example runs after the error.

**Deliverable** · [Day 005 exercise](../exercises/day_005_modules_imports_exceptions.py) and [billing and import tests](../tests/test_day_005.py). Run `uv run --locked python exercises/day_005_modules_imports_exceptions.py`.

<details>
<summary>References and suggested commit</summary>

Python tutorial: modules and errors/exceptions.

`feat: day-005 modules, imports, and exceptions`

</details>

## Day 006 — NumPy arrays

**Status** · Completed

Use dimensions, dtypes, indexing, and vectorized arithmetic.

**Concepts** · Vectors, matrices, broadcasting.

- [x] **01** Convert the three synthetic rows to a 3 × 2 array of integers. Inspect its shape and dtype. Read the second customer's tenure by indexing the array.
- [x] **02** Use broadcasting to discount each monthly charge by 10% and double each duration. Keep the original array unchanged.
- [x] **03** Compute the first adjusted row by hand. Check both values and verify that the output shape matches the input.
- [x] **Acceptance criteria** · The two factors have shape `(2,)` and match the last dimension of `(3, 2)`. Each row keeps two columns. The first row becomes `[135000, 48]` because `150000 × 0.9 = 135000` and `24 × 2 = 48`.

**Deliverable** · [Day 006 exercise](../exercises/day_006_numpy_arrays.py). Run `uv run --locked python exercises/day_006_numpy_arrays.py`.

**Evidence** · [The broadcasting test](../tests/test_day_006.py) checks the array shapes, input dtype, unchanged original values and all three adjusted rows.

<details>
<summary>References and suggested commit</summary>

[NumPy quickstart](https://numpy.org/doc/stable/user/quickstart.html)

`feat: day-006 numpy arrays`

</details>

## Day 007 — NumPy operations

**Status** · Completed

Aggregate, mask, reshape, and handle missing numeric values.

**Concepts** · Reduction axes and numerical precision.

- [x] **01** Reshape six synthetic bill amounts into a 3 × 2 table. Create a Boolean mask and count missing entries.
- [x] **02** Predict both output shapes. Compute means per month and recorded sums per customer, skipping missing values. Use the mask to identify incomplete totals.
- [x] **03** Check one mean and one sum by hand. Compare both values with a stated tolerance and verify the output shapes.
- [x] **Acceptance criteria** · Axis choices are correct and reproducible.

**Deliverable** · [Day 007 notebook](../notebooks/day-007-numpy-operations.ipynb). Select the project kernel using the [notebook setup instructions](../notebooks/README.md).

<details>
<summary>References and suggested commit</summary>

NumPy fundamentals and array API.

`feat: day-007 numpy operations`

</details>

## Day 008 — Pandas foundations

**Status** · In progress

Inspect DataFrames, dtypes, selection, and summaries.

**Concepts** · Tabular schema and cardinality.

- [x] **01** Read a synthetic CSV with an ID, plan and monthly charge. Preserve leading zeros in IDs.
- [x] **02** Inspect the column types, missing values and number of distinct plans.
- [ ] **03** Compare row counts and one category count with the fixture. Keep real data out of this exercise.
- [ ] **Acceptance criteria** · No real dataset download before scheduled day.

**Steps**

1. Read [Read and write tabular data](https://pandas.pydata.org/docs/getting_started/intro_tutorials/02_read_write.html). Find the `read_csv` argument that sets column types.
2. Before running any cell, write your predictions in a markdown cell: each column's type with and without explicit types, the row count, missing values per column and the number of distinct plans.
3. Exercise 01 · Read the inline CSV with explicit column types. Confirm that the IDs keep their leading zeros.
4. Exercise 02 · Inspect the column types, missing values per column and plan cardinality. Compare each result with your prediction and explain any mismatch in a markdown cell.
5. Exercise 03 · Read [Select a subset of a DataFrame](https://pandas.pydata.org/docs/getting_started/intro_tutorials/03_subset_data.html). Select the Basic rows with a Boolean mask. Assert the total row count and the Basic count against your hand counts.
6. Count the Basic subscriptions with a recorded charge. Write one sentence on how you treated the zero and the blank entry.
7. Answer the check questions below without running code. Then verify each answer in the notebook.
8. Restart the kernel and run all cells. Run `make check`.
9. Check off each verified task and update the day status.

**Common pitfalls**

- Without an explicit dtype, `read_csv` infers `customer_id` as an integer and `001` becomes `1`. The leading zeros cannot be recovered afterwards.
- A blank cell in an integer column makes the default dtype `float64` with `NaN`. The nullable `Int64` dtype keeps whole numbers and marks the blank as `<NA>`.
- A charge of `0` is a recorded value. `isna()` flags only the blank entry.
- `len(df)` counts rows. `count()`, `nunique()` and `value_counts()` skip missing values by default.

**Check questions** · Answer without running code, then verify in the notebook.

1. What does `customer_id` look like if you omit the dtype, and why is that a schema problem and not a display problem?
2. The fixture has five rows, one blank charge and one zero charge. What do `len(subscriptions)`, `subscriptions["monthly_charge"].count()` and `subscriptions["monthly_charge"].isna().sum()` return?
3. Why does the notebook use `Int64` and not `int64` for `monthly_charge`?
4. How many distinct plans are there? Would a row with a missing plan change `nunique()`?

**Deliverable** · Notebook with a synthetic CSV schema.

<details>
<summary>References and suggested commit</summary>

- [Read and write tabular data](https://pandas.pydata.org/docs/getting_started/intro_tutorials/02_read_write.html)
- [Select a subset of a DataFrame](https://pandas.pydata.org/docs/getting_started/intro_tutorials/03_subset_data.html)
- [Calculate summary statistics](https://pandas.pydata.org/docs/getting_started/intro_tutorials/06_calculate_statistics.html)
- [Working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html)
- [Nullable integer data type](https://pandas.pydata.org/docs/user_guide/integer_na.html)

`docs: day-008 pandas foundations`

</details>

## Day 009 — Dataset acquisition and provenance

**Status** · Planned

Review terms and acquire the chosen dataset.

**Concepts** · Sampling frame, unit of observation, target.

- [ ] Check the source terms and permitted uses before downloading. Stop if permission is unclear.
- [ ] Save the permitted file locally under data/raw and verify that Git ignores it.
- [ ] Record the source, terms, retrieval date, version, SHA-256, schema, observation unit and population limits in the data documentation.
- [ ] **Acceptance criteria** · Terms recorded. Raw file ignored by Git. No data commit.

**Deliverable** · Ignored local dataset and a provenance record.

<details>
<summary>References and suggested commit</summary>

Kaggle dataset page and Kaggle CLI official docs.

`feat: day-009 dataset acquisition and provenance`

</details>

## Day 010 — Dataset schema and split reservation

**Status** · Planned

Validate observed schema and reserve a sealed test split before decision-driving EDA.

**Concepts** · Sampling, stratification, temporal/group split logic.

- [ ] Identify the target, positive class, identifiers, time fields and prediction cutoff.
- [ ] Choose a group, time or stratified split as the data permits. Reserve validation and test before exploratory decisions.
- [ ] Record the seed or cutoff and partition sizes. Verify disjointness and keep test labels sealed.
- [ ] **Acceptance criteria** · Split choice justified. Test labels remain sealed.

**Deliverable** · Data card and split metadata.

<details>
<summary>References and suggested commit</summary>

pandas schema inspection, scikit-learn data splitting documentation.

`feat: day-010 dataset schema and split reservation`

</details>

## Day 011 — Missingness and data types

**Status** · Planned

Identify invalid and missing values without guessing.

**Concepts** · Missingness mechanisms and measurement scales.

- [ ] On training data, count nulls, blanks and numeric parse failures separately.
- [ ] List allowed categories and measurement scales. Define a conversion rule for each affected field.
- [ ] Check a synthetic blank and malformed number. Compare missing counts before and after conversion.
- [ ] **Acceptance criteria** · Every conversion has explicit evidence/rule.

**Deliverable** · Validation rules and conversion counts.

<details>
<summary>References and suggested commit</summary>

pandas missing data, measurement-level lecture note.

`feat: day-011 missingness and data types`

</details>

## Day 012 — Deterministic validation

**Status** · Planned

Define reusable schema and range checks.

**Concepts** · Invariants and domain constraints.

- [ ] Define required fields, allowed types, ranges and categories for a synthetic row.
- [ ] Implement deterministic validation with field-specific errors that omit customer values.
- [ ] Test a valid row, a missing field, a wrong type and a value outside the allowed range.
- [ ] **Acceptance criteria** · Good fixture passes. Malformed fixtures fail clearly.

**Deliverable** · Validator and tests.

<details>
<summary>References and suggested commit</summary>

pytest docs and pandera docs for design review only, no dependency until planned.

`feat: day-012 deterministic validation`

</details>

## Day 013 — Duplicate and identifier review

**Status** · Planned

Separate row keys from predictive information.

**Concepts** · Uniqueness and duplicate definitions.

- [ ] Count exact duplicate rows and repeated identifiers separately in the training partition.
- [ ] Distinguish repeat observations from accidental copies using the observation unit.
- [ ] Check split metadata for group overlap. Exclude identifiers from predictors and report aggregate counts only.
- [ ] **Acceptance criteria** · No identifier is treated as an ordinary predictor.

**Deliverable** · Audit report.

<details>
<summary>References and suggested commit</summary>

Python collections docs, data profiling references.

`docs: day-013 duplicate and identifier review`

</details>

## Day 014 — Cleaning policy

**Status** · Planned

Write auditable rules before applying transformations.

**Concepts** · Bias introduced by deletion/imputation.

- [ ] Specify how to handle whitespace, missing markers and invalid values without learning statistics.
- [ ] Apply each rule to a copy of a synthetic fixture. Preserve the original input.
- [ ] Compare before and after counts, repeat the cleaning pass and test that the second pass changes nothing.
- [ ] **Acceptance criteria** · Input preserved. Output differences explained.

**Deliverable** · Cleaning module and tests.

<details>
<summary>References and suggested commit</summary>

pandas user guide: text, missing values, and types.

`feat: day-014 cleaning policy`

</details>

## Day 015 — Validation report

**Status** · Planned

Summarize dataset quality and limitations.

**Concepts** · Counts, denominators, uncertainty.

- [ ] Identify the training source by version and hash. Count rows, missing fields and rule violations.
- [ ] Report each rate with its numerator, denominator and applicable exclusions.
- [ ] Recompute one rate manually and inspect the report for raw records or identifying values.
- [ ] **Acceptance criteria** · No raw rows, claims sourced to measured file.

**Deliverable** · Report in reports/.

<details>
<summary>References and suggested commit</summary>

Data quality and responsible data documentation references.

`feat: day-015 validation report`

</details>

## Day 016 — EDA: target and numeric features

**Status** · Planned

Describe distributions using training data.

**Concepts** · Location, spread, skew, outliers.

- [ ] Use the training partition to count target classes and compute the churn fraction.
- [ ] Plot a labeled numeric distribution and compare its mean, median and spread.
- [ ] Check the plot count against nonmissing rows. Report units, sample size and any outliers.
- [ ] **Acceptance criteria** · Test partition excluded. Axes and sample stated.

**Deliverable** · Notebook and figures.

<details>
<summary>References and suggested commit</summary>

Matplotlib tutorials, pandas plotting.

`feat: day-016 eda: target and numeric features`

</details>

## Day 017 — EDA: categorical features

**Status** · Planned

Inspect category frequencies and missing categories.

**Concepts** · Conditional proportions.

- [ ] Count training customers by service and contract category, including missing values.
- [ ] Plot churn fractions with the group sizes shown alongside them.
- [ ] Recalculate one fraction manually and flag small groups before comparing rates.
- [ ] **Acceptance criteria** · Small denominators disclosed.

**Deliverable** · Notebook figures.

<details>
<summary>References and suggested commit</summary>

pandas categorical data guide.

`feat: day-017 eda: categorical features`

</details>

## Day 018 — EDA: relationships

**Status** · Planned

Explore pairwise associations without causal claims.

**Concepts** · Correlation limits, confounding.

- [ ] Choose two training features and state a relationship to examine before plotting.
- [ ] Compare the relationship across churn groups and check whether either feature is observed after the prediction cutoff.
- [ ] Report the association with one plausible confounder and explain the limits of the comparison.
- [ ] **Acceptance criteria** · No outcome leakage or causal language.

**Deliverable** · Notebook with aggregate comparisons.

<details>
<summary>References and suggested commit</summary>

SciPy statistics overview.

`feat: day-018 eda: relationships`

</details>

## Day 019 — EDA: churn slices

**Status** · Planned

Study churn rates across meaningful groups.

**Concepts** · Rates, denominators, uncertainty.

- [ ] Define tenure bands and contract or service groups using training data only.
- [ ] Compute churn counts, denominators and rates for each slice.
- [ ] Reconcile group totals with the sample and suppress identifying or sparse cells.
- [ ] **Acceptance criteria** · Only aggregate values. Sparse groups flagged.

**Deliverable** · Aggregate report.

<details>
<summary>References and suggested commit</summary>

scikit-learn exploratory example documentation.

`feat: day-019 eda: churn slices`

</details>

## Day 020 — EDA synthesis

**Status** · Planned

Turn exploration into testable model questions.

**Concepts** · Hypothesis versus evidence.

- [ ] Link each training observation to its figure, sample and calculation.
- [ ] Propose a transformation for each supported pattern and identify a leakage risk.
- [ ] Separate hypotheses from findings and check that no test result influenced a decision.
- [ ] **Acceptance criteria** · Each decision has provenance. Test stays sealed.

**Deliverable** · EDA report and figures.

<details>
<summary>References and suggested commit</summary>

scikit-learn user guide, dataset publisher documentation.

`feat: day-020 eda synthesis`

</details>

## Day 021 — Probability and conditional probability

**Status** · Planned

Interpret churn rates and conditional probabilities.

**Concepts** · Bayes rule, base rates.

- [ ] Build a two-way table of synthetic churn and contract counts.
- [ ] Calculate the base rate and both conditional probabilities by hand.
- [ ] Check the results with Python and use Bayes’ rule to recover one conditional probability.
- [ ] **Acceptance criteria** · Answers derived by hand and checked.

**Deliverable** · Probability exercises with hand calculations.

<details>
<summary>References and suggested commit</summary>

Khan Academy probability, SciPy stats guide.

`feat: day-021 probability and conditional probability`

</details>

## Day 022 — Sampling and uncertainty

**Status** · Planned

Explain variability in subgroup rates.

**Concepts** · Random variables, standard error, intervals.

- [ ] Choose a synthetic sample proportion and state the sampling assumptions.
- [ ] Compute a standard error and interval at a declared confidence level.
- [ ] Check the interval calculation and compare its width after increasing the sample size.
- [ ] **Acceptance criteria** · Method and assumptions stated.

**Deliverable** · Interval calculations with assumptions.

<details>
<summary>References and suggested commit</summary>

OpenIntro Statistics: sampling distributions and intervals.

`feat: day-022 sampling and uncertainty`

</details>

## Day 023 — Hypothesis tests

**Status** · Planned

Distinguish practical and statistical significance.

**Concepts** · Null hypotheses, p-values, multiple tests.

- [ ] State one synthetic question, null hypothesis, alternative and significance level before testing.
- [ ] Choose the test, check assumptions and compute the statistic and p-value.
- [ ] Report the decision, how many comparisons were made and why the result cannot establish causation.
- [ ] **Acceptance criteria** · No causal interpretation. Disclose multiplicity.

**Deliverable** · Test results and interpretation.

<details>
<summary>References and suggested commit</summary>

OpenIntro Statistics: hypothesis tests, SciPy stats.

`feat: day-023 hypothesis tests`

</details>

## Day 024 — Effect sizes and association

**Status** · Planned

Quantify strength beyond p-values.

**Concepts** · Odds, risk difference, Cramér’s V.

- [ ] Construct a contingency table with explicit group totals and event counts.
- [ ] Calculate group risks, the risk difference and odds by hand.
- [ ] Compare with computed results and explain the range and interpretation of Cramér’s V.
- [ ] **Acceptance criteria** · Metric definitions and denominators correct.

**Deliverable** · Notebook.

<details>
<summary>References and suggested commit</summary>

SciPy contingency tables and association measures.

`feat: day-024 effect sizes and association`

</details>

## Day 025 — Statistical review

**Status** · Planned

Summarize uncertainty and dataset limits.

**Concepts** · Selection bias and external validity.

- [ ] Summarize each analysis with its sample, estimate, uncertainty and assumptions.
- [ ] Trace one estimate back to its inputs and reproduce it.
- [ ] Identify selection bias and explain which populations the findings can describe.
- [ ] **Acceptance criteria** · Claims match computed evidence.

**Deliverable** · Statistical analysis report and test results.

<details>
<summary>References and suggested commit</summary>

OpenIntro Statistics and dataset limitations guidance.

`docs: day-025 statistical review`

</details>

## Day 026 — Train/validation/test protocol

**Status** · Planned

Establish frozen partitions and split seeds.

**Concepts** · Generalization and selection bias.

- [ ] Load the reserved split manifest and implement a utility that reproduces the partition assignment.
- [ ] Test for missing, duplicated or overlapping assignments and any forbidden time or group overlap.
- [ ] Verify stable assignments on a repeat run without inspecting held-out outcomes.
- [ ] **Acceptance criteria** · Test set remains untouched.

**Deliverable** · Split module/tests.

<details>
<summary>References and suggested commit</summary>

scikit-learn common pitfalls: data leakage.

`docs: day-026 train/validation/test protocol`

</details>

## Day 027 — Categorical encoding

**Status** · Planned

Encode categories with unknown handling.

**Concepts** · Indicator vectors and dimensionality.

- [ ] Fit a one-hot encoder on training categories and list its output columns.
- [ ] Compare two strategies for handling an unseen category using a synthetic example.
- [ ] Verify that validation transforms preserve the column order and never extend the fitted vocabulary.
- [ ] **Acceptance criteria** · Vocabulary learned from train only.

**Deliverable** · Encoding comparison and unknown-category example.

<details>
<summary>References and suggested commit</summary>

scikit-learn preprocessing: OneHotEncoder.

`feat: day-027 categorical encoding`

</details>

## Day 028 — Numeric scaling and imputation

**Status** · Planned

Fit transforms only on training rows.

**Concepts** · Mean/variance and imputation assumptions.

- [ ] Fit imputation and scaling on training rows. Record the order of operations.
- [ ] Calculate one imputed and standardized value manually.
- [ ] Transform an extreme validation example and confirm the fitted statistics stay unchanged.
- [ ] **Acceptance criteria** · Validation transform never calls fit.

**Deliverable** · Pipeline tests.

<details>
<summary>References and suggested commit</summary>

scikit-learn Pipeline and preprocessing guide.

`feat: day-028 numeric scaling and imputation`

</details>

## Day 029 — Feature engineering

**Status** · Planned

Create available-at-decision-time features.

**Concepts** · Ratios, interactions, leakage.

- [ ] Define a candidate feature using only fields available at prediction time.
- [ ] Test missing values and any zero denominator with synthetic inputs.
- [ ] Compare the same training folds with and without the feature. Record the difference and leakage review.
- [ ] **Acceptance criteria** · No post-outcome variables. Ablation documented.

**Deliverable** · Feature module.

<details>
<summary>References and suggested commit</summary>

Feature-engineering documentation, data leakage guidance.

`feat: day-029 feature engineering`

</details>

## Day 030 — ColumnTransformer and pipeline

**Status** · Planned

Bundle transformations and estimator interface.

**Concepts** · Composition and fit/transform distinction.

- [ ] Assign numeric and categorical columns to separate transformation branches.
- [ ] Combine the branches with a ColumnTransformer inside a pipeline.
- [ ] Fit within each training fold and verify output names, order and shape on held-out rows.
- [ ] **Acceptance criteria** · Fit confined to training folds.

**Deliverable** · Pipeline and tests.

<details>
<summary>References and suggested commit</summary>

scikit-learn ColumnTransformer/Pipeline.

`feat: day-030 columntransformer and pipeline`

</details>

## Day 031 — Linear algebra review

**Status** · Planned

Understand feature matrices and model parameters.

**Concepts** · Dot products, norms, matrix dimensions.

- [ ] Choose a two-feature vector, matching weights and an intercept.
- [ ] Calculate the dot product, vector norm and linear score by hand.
- [ ] Check dimensions and compare the manual score with a numerical calculation.
- [ ] **Acceptance criteria** · Dimensions reconcile.

**Deliverable** · Worked vector and matrix examples.

<details>
<summary>References and suggested commit</summary>

MIT OpenCourseWare linear algebra notes.

`docs: day-031 linear algebra review`

</details>

## Day 032 — Gradient descent

**Status** · Planned

Understand iterative loss minimization.

**Concepts** · Derivative, learning rate, gradient.

- [ ] Choose a scalar quadratic loss and derive its gradient.
- [ ] Compute one update by hand, then run a short loop with a fixed learning rate.
- [ ] Compare the first update and final loss with the starting values. Explain the effect of the step size.
- [ ] **Acceptance criteria** · Loss decreases for chosen stable example.

**Deliverable** · Notebook exercise.

<details>
<summary>References and suggested commit</summary>

3Blue1Brown: gradient descent, calculus notes.

`feat: day-032 gradient descent`

</details>

## Day 033 — Logistic regression

**Status** · Planned

Fit a probabilistic linear classifier.

**Concepts** · Sigmoid, log loss, regularization.

- [ ] Define the positive class and a simple reference prediction.
- [ ] Fit logistic regression with preprocessing inside the training pipeline.
- [ ] Check one sigmoid calculation and compare validation results against the reference with the same metric.
- [ ] **Acceptance criteria** · No test-based tuning.

**Deliverable** · Baseline report.

<details>
<summary>References and suggested commit</summary>

scikit-learn LogisticRegression and probability calibration.

`feat: day-033 logistic regression`

</details>

## Day 034 — Thresholds and baseline comparison

**Status** · Planned

Compare constant and logistic baselines.

**Concepts** · Decision costs and thresholds.

- [ ] Declare the validation metric, decision costs and a small set of thresholds.
- [ ] Compute a confusion matrix at each threshold and label its rows, columns and positive class.
- [ ] Compare with the constant baseline and select a provisional threshold from validation results and record the trade-off.
- [ ] **Acceptance criteria** · Test remains untouched. Confusion matrix labeled.

**Deliverable** · Validation threshold comparison.

<details>
<summary>References and suggested commit</summary>

scikit-learn DummyClassifier, confusion_matrix, threshold tuning.

`feat: day-034 thresholds and baseline comparison`

</details>

## Day 035 — Model diagnosis

**Status** · Planned

Inspect coefficients and residual errors.

**Concepts** · Odds ratios and scale dependence.

- [ ] Group validation errors by false positives and false negatives at the chosen threshold.
- [ ] Interpret one coefficient using its scale and odds ratio.
- [ ] Summarize an observed failure pattern and one limitation using aggregate evidence.
- [ ] **Acceptance criteria** · Interpretation includes caveats.

**Deliverable** · Error analysis.

<details>
<summary>References and suggested commit</summary>

scikit-learn linear models and model inspection.

`feat: day-035 model diagnosis`

</details>

## Day 036 — K-nearest neighbors

**Status** · Planned

Understand distance-based prediction.

**Concepts** · Distance metrics and scaling.

- [ ] Select a few neighbor counts and state the distance metric.
- [ ] Scale inside each training fold and compute one small example distance by hand.
- [ ] Compare validation results across neighbor counts with identical splits.
- [ ] **Acceptance criteria** · Scaling fit on training folds.

**Deliverable** · Experiment record.

<details>
<summary>References and suggested commit</summary>

scikit-learn nearest neighbors.

`feat: day-036 k-nearest neighbors`

</details>

## Day 037 — Decision trees

**Status** · Planned

Understand recursive partitioning.

**Concepts** · Impurity, entropy/Gini.

- [ ] Set a depth limit, split criterion and seed for a decision tree.
- [ ] Fit on training rows and trace one synthetic example through the splits.
- [ ] Check a node impurity calculation and report tree depth, leaf count and validation performance.
- [ ] **Acceptance criteria** · Depth and split criteria explained.

**Deliverable** · Tree report.

<details>
<summary>References and suggested commit</summary>

scikit-learn decision trees.

`feat: day-037 decision trees`

</details>

## Day 038 — Tree overfitting

**Status** · Planned

Compare depth/leaf constraints.

**Concepts** · Bias-variance intuition.

- [ ] Choose a bounded range of tree depths and fixed training and validation partitions.
- [ ] Plot training and validation scores against depth using the same metric.
- [ ] Identify where the gap grows and explain the evidence for overfitting.
- [ ] **Acceptance criteria** · No test set used for tuning.

**Deliverable** · Training and validation curves.

<details>
<summary>References and suggested commit</summary>

scikit-learn validation curves.

`feat: day-038 tree overfitting`

</details>

## Day 039 — Support vector machines

**Status** · Planned

Understand margins and kernels.

**Concepts** · Hinge loss, margin, support vectors.

- [ ] Fit a linear SVM inside a scaling pipeline using training data.
- [ ] Check which side of the decision boundary a synthetic point falls on.
- [ ] Report the validation metric and distinguish decision scores from calibrated probabilities.
- [ ] **Acceptance criteria** · Probability need/calibration stated.

**Deliverable** · Experiment record.

<details>
<summary>References and suggested commit</summary>

scikit-learn SVM guide.

`feat: day-039 support vector machines`

</details>

## Day 040 — SVM kernel comparison

**Status** · Planned

Compare linear and RBF boundaries.

**Concepts** · Kernel similarity and C/gamma.

- [ ] Declare a small search over kernels, C and applicable gamma values.
- [ ] Use identical training folds and fit scaling inside each fold.
- [ ] Compare validation scores and runtime against the linear model and record the search budget.
- [ ] **Acceptance criteria** · Search space and scale documented.

**Deliverable** · Experiment record.

<details>
<summary>References and suggested commit</summary>

scikit-learn RBF kernel and SVC.

`feat: day-040 svm kernel comparison`

</details>

## Day 041 — Random forests

**Status** · Planned

Understand bagging and feature subsampling.

**Concepts** · Bootstrap and variance reduction.

- [ ] Set a forest seed, tree count, depth limits and compute budget.
- [ ] Fit the forest with the established training pipeline.
- [ ] Compare validation performance with the single tree and report the actual runtime.
- [ ] **Acceptance criteria** · Seed and compute budget recorded.

**Deliverable** · Experiment report.

<details>
<summary>References and suggested commit</summary>

scikit-learn ensemble methods.

`feat: day-041 random forests`

</details>

## Day 042 — Forest diagnostics

**Status** · Planned

Inspect calibration, errors, and feature permutation.

**Concepts** · Permutation importance limits.

- [ ] Calculate validation error rates and calibration by slice. Record denominators.
- [ ] Check how correlated predictors affect permutation importance.
- [ ] Report uncertainty and flag sparse slices without inferring causes.
- [ ] **Acceptance criteria** · Importance not presented as causality.

**Deliverable** · Validation diagnostics.

<details>
<summary>References and suggested commit</summary>

scikit-learn permutation importance.

`feat: day-042 forest diagnostics`

</details>

## Day 043 — XGBoost fundamentals

**Status** · Planned

Understand sequential boosting.

**Concepts** · Gradient boosting intuition.

- [ ] Verify the supported XGBoost version and record the environment.
- [ ] Choose a small tree count, depth, learning rate and seed before training.
- [ ] Fit on training data and compare validation results with the existing baseline.
- [ ] **Acceptance criteria** · No test tuning. Parameters recorded.

**Deliverable** · Experiment report.

<details>
<summary>References and suggested commit</summary>

XGBoost official Python tutorial.

`feat: day-043 xgboost fundamentals`

</details>

## Day 044 — XGBoost validation

**Status** · Planned

Compare regularization and class weighting.

**Concepts** · Loss and shrinkage.

- [ ] Declare a small search budget for regularization and class weighting.
- [ ] Evaluate candidates using fixed folds and training-only preprocessing.
- [ ] Report scores, runtime and failed runs. Explain the effect of shrinkage.
- [ ] **Acceptance criteria** · Compute and metric tradeoffs reported.

**Deliverable** · Comparison table.

<details>
<summary>References and suggested commit</summary>

XGBoost parameter guide.

`feat: day-044 xgboost validation`

</details>

## Day 045 — LightGBM fundamentals

**Status** · Planned

Understand histogram-based boosting.

**Concepts** · Leaf-wise growth and overfit risk.

- [ ] Verify LightGBM installation and platform compatibility.
- [ ] Set bounded leaf count, minimum leaf size, seed and training budget.
- [ ] Compare training and validation scores and check for signs of overfitting.
- [ ] **Acceptance criteria** · Version/platform compatibility recorded.

**Deliverable** · Experiment report.

<details>
<summary>References and suggested commit</summary>

LightGBM official documentation.

`feat: day-045 lightgbm fundamentals`

</details>

## Day 046 — Boosting comparison

**Status** · Planned

Compare linear, forest, XGBoost, LightGBM.

**Concepts** · Metric uncertainty and paired comparisons.

- [ ] Align folds, preprocessing and metric definitions across the linear, forest, XGBoost and LightGBM candidates.
- [ ] Calculate paired score differences per fold and summarize their variation.
- [ ] Compare compute costs and report only results traceable to actual runs.
- [ ] **Acceptance criteria** · Every score comes from a recorded run under the same protocol.

**Deliverable** · Model comparison report.

<details>
<summary>References and suggested commit</summary>

XGBoost and LightGBM docs, consistent evaluation protocol.

`feat: day-046 boosting comparison`

</details>

## Day 047 — Model-selection review

**Status** · Planned

Select candidates for formal evaluation.

**Concepts** · Selection bias and multiple comparisons.

- [ ] Define selection criteria before reviewing the candidate table.
- [ ] Compare scores, variation and runtime using the same protocol.
- [ ] Freeze a shortlist and record exclusions, configurations and the risk of selection bias.
- [ ] **Acceptance criteria** · Test partition remains sealed.

**Deliverable** · Model comparison report and experiment configuration.

<details>
<summary>References and suggested commit</summary>

scikit-learn model selection guide.

`docs: day-047 model-selection review`

</details>

## Day 048 — Metric implementation

**Status** · Planned

Compute required classification metrics.

**Concepts** · Confusion matrix derivations.

- [ ] Create a tiny labeled fixture and fix class order, positive label and threshold.
- [ ] Derive confusion counts, accuracy, precision, recall and F1 by hand.
- [ ] Compare metric functions with the manual answers and test the zero-denominator policy.
- [ ] **Acceptance criteria** · Positive class explicit.

**Deliverable** · Metric module/tests.

<details>
<summary>References and suggested commit</summary>

scikit-learn metrics and confusion matrix.

`feat: day-048 metric implementation`

</details>

## Day 049 — Precision-recall and ROC

**Status** · Planned

Compare threshold curves.

**Concepts** · Ranking metrics and prevalence.

- [ ] Compute validation precision–recall and ROC curves from positive-class scores.
- [ ] State the PR summary method, positive prevalence and ROC-AUC definition.
- [ ] Check one plotted threshold against a confusion matrix and label both figures.
- [ ] **Acceptance criteria** · PR-AUC definition declared.

**Deliverable** · Figures/report.

<details>
<summary>References and suggested commit</summary>

scikit-learn ROC and precision-recall examples.

`feat: day-049 precision-recall and roc`

</details>

## Day 050 — Cross-validation

**Status** · Planned

Use stratified folds when justified.

**Concepts** · Fold variance and leakage.

- [ ] Choose folds that respect the original group and time constraints.
- [ ] Refit all preprocessing and the estimator inside each training fold.
- [ ] Report individual scores, their mean and spread, and verify repeatability with the same configuration.
- [ ] **Acceptance criteria** · Pipeline refit inside every fold.

**Deliverable** · Experiment config.

<details>
<summary>References and suggested commit</summary>

scikit-learn cross-validation guide.

`feat: day-050 cross-validation`

</details>

## Day 051 — Calibration

**Status** · Planned

Assess predicted probability reliability.

**Concepts** · Brier score, reliability curve.

- [ ] Use training folds to fit calibration candidates and keep validation rows separate.
- [ ] Compare Brier scores and reliability curves against uncalibrated predictions.
- [ ] Report bin sizes and identify regions where evidence is sparse.
- [ ] **Acceptance criteria** · No calibrator fit on test.

**Deliverable** · Calibration report.

<details>
<summary>References and suggested commit</summary>

scikit-learn calibration guide.

`feat: day-051 calibration`

</details>

## Day 052 — Cost-sensitive threshold

**Status** · Planned

Choose threshold under stated synthetic business costs.

**Concepts** · Expected cost.

- [ ] Define hypothetical false-positive and false-negative costs with units.
- [ ] Compute validation cost at several thresholds using the two error counts.
- [ ] Vary the cost ratio and show when the preferred threshold changes.
- [ ] **Acceptance criteria** · Assumptions labeled hypothetical.

**Deliverable** · Cost sensitivity table.

<details>
<summary>References and suggested commit</summary>

scikit-learn cost-sensitive classification and threshold tuning.

`feat: day-052 cost-sensitive threshold`

</details>

## Day 053 — Error and subgroup analysis

**Status** · Planned

Review false positives/negatives and subgroup limitations.

**Concepts** · Rates and uncertainty.

- [ ] Define eligible validation subgroups and a small-cell suppression rule.
- [ ] Compute error counts, rates and uncertainty with explicit denominators.
- [ ] Review aggregates for privacy and describe limitations of subgroup comparisons.
- [ ] **Acceptance criteria** · No small-cell disclosures or unsupported claims.

**Deliverable** · Fairness/error report.

<details>
<summary>References and suggested commit</summary>

NIST AI RMF and scikit-learn metric docs.

`feat: day-053 error and subgroup analysis`

</details>

## Day 054 — Nested selection protocol

**Status** · Planned

Estimate effects of model selection.

**Concepts** · Nested CV logic.

- [ ] Specify outer evaluation folds and inner selection folds respecting group or time boundaries.
- [ ] Limit preprocessing, tuning and threshold selection to the inner training procedure.
- [ ] Trace one outer fold to verify isolation and record whether the protocol was planned or executed.
- [ ] **Acceptance criteria** · Outer folds isolated from tuning.

**Deliverable** · Protocol report.

<details>
<summary>References and suggested commit</summary>

scikit-learn nested CV and model selection.

`docs: day-054 nested selection protocol`

</details>

## Day 055 — Evaluation freeze

**Status** · Planned

Freeze model, threshold, and protocol.

**Concepts** · Holdout independence.

- [ ] Freeze the fitted pipeline, data and code versions, class order, metric definitions and decision threshold.
- [ ] Record the test access procedure, uncertainty method and reporting template before looking at outcomes.
- [ ] Verify the frozen identifiers and confirm that no holdout score has influenced selection.
- [ ] **Acceptance criteria** · No test metrics inspected early.

**Deliverable** · Signed-off local plan.

<details>
<summary>References and suggested commit</summary>

scikit-learn common pitfalls and model evaluation.

`feat: day-055 evaluation freeze`

</details>

## Day 056 — Final evaluation

**Status** · Planned

Run the frozen protocol once on held-out test.

**Concepts** · Uncertainty and generalization.

- [ ] Verify the frozen configuration and evaluate it on the sealed test partition once.
- [ ] Report accuracy, precision, recall, F1, ROC-AUC, the defined PR summary and a labeled confusion matrix at the frozen threshold.
- [ ] Include calibration, uncertainty, sample size, provenance and limitations. Keep later experiments separate from this result.
- [ ] **Acceptance criteria** · Full provenance. No performance claim without output.

**Deliverable** · Final evaluation report.

<details>
<summary>References and suggested commit</summary>

scikit-learn RandomizedSearchCV.

`feat: day-056 final evaluation`

</details>

## Day 057 — Search design

**Status** · Planned

Define bounded hyperparameter spaces.

**Concepts** · Search cost and distributions.

- [ ] Define parameter ranges, distributions and a fixed seed for exploratory tuning on development data.
- [ ] Calculate the fit budget from sampled configurations and CV folds.
- [ ] Save the search configuration and confirm the previous final test cannot influence this new search.
- [ ] **Acceptance criteria** · Budget/reproducibility documented.

**Deliverable** · Search configuration.

<details>
<summary>References and suggested commit</summary>

Optuna docs, bounded search design.

`feat: day-057 search design`

</details>

## Day 058 — Bayesian or successive tuning

**Status** · Planned

Compare efficient tuning strategies.

**Concepts** · Exploration versus exploitation.

- [ ] Choose a bounded optimization method and state the stopping rule.
- [ ] Run the search using training folds and validation scores only.
- [ ] Log seeds, attempted configurations, resource use and failed trials.
- [ ] **Acceptance criteria** · Search seed and budget logged.

**Deliverable** · Experiment record.

<details>
<summary>References and suggested commit</summary>

scikit-learn threshold tuning guide.

`feat: day-058 bayesian or successive tuning`

</details>

## Day 059 — Threshold optimization

**Status** · Planned

Optimize threshold on validation under cost scenarios.

**Concepts** · Expected utility and constraints.

- [ ] Define the utility function and operational constraints for the new candidate.
- [ ] Compare thresholds on validation predictions and check one utility calculation by hand.
- [ ] Freeze the selected threshold and keep the earlier test result attributed to its original model.
- [ ] **Acceptance criteria** · Never optimize on final test.

**Deliverable** · Threshold analysis.

<details>
<summary>References and suggested commit</summary>

scikit-learn model inspection and robustness references.

`feat: day-059 threshold optimization`

</details>

## Day 060 — Robustness checks

**Status** · Planned

Check stability across splits and segments.

**Concepts** · Variance and sensitivity.

- [ ] Predefine small perturbations or alternative development splits.
- [ ] Repeat evaluation under those conditions and calculate changes relative to the reference.
- [ ] Report variation, negative results and which assumptions limit the comparison.
- [ ] **Acceptance criteria** · Limitations and negative findings retained.

**Deliverable** · Robustness comparison.

<details>
<summary>References and suggested commit</summary>

scikit-learn search and validation docs.

`feat: day-060 robustness checks`

</details>

## Day 061 — Tuning review

**Status** · Planned

Choose model using predeclared priority metric.

**Concepts** · Selection optimism.

- [ ] Reconcile completed, failed and stopped runs with the original budget.
- [ ] Compare tuning gains on the predeclared priority metric with the baseline and variation across folds.
- [ ] Record the chosen configuration, total compute and selection uncertainty without reusing the final test.
- [ ] **Acceptance criteria** · No cherry-picking.

**Deliverable** · Tuning results and selected configuration.

<details>
<summary>References and suggested commit</summary>

scikit-learn clustering guide.

`docs: day-061 tuning review`

</details>

## Day 062 — Clustering foundations

**Status** · Planned

Understand unsupervised customer grouping.

**Concepts** · Distance and scaling.

- [ ] Create synthetic points with two features on different scales.
- [ ] Compute pairwise distances before and after rescaling one feature.
- [ ] Show how a grouping can change with scale and explain why cluster membership is descriptive.
- [ ] **Acceptance criteria** · Clusters are descriptive, not labels.

**Deliverable** · Synthetic clustering exercise.

<details>
<summary>References and suggested commit</summary>

scikit-learn KMeans.

`docs: day-062 clustering foundations`

</details>

## Day 063 — K-means

**Status** · Planned

Fit and inspect k-means.

**Concepts** · Centroids, inertia.

- [ ] Choose a seed, initial cluster count and training-fitted scaler.
- [ ] Fit K-means on training features and inspect centroids and inertia.
- [ ] Assign a synthetic point to its nearest centroid by hand and verify the result.
- [ ] **Acceptance criteria** · Seed and k rationale recorded.

**Deliverable** · Experiment.

<details>
<summary>References and suggested commit</summary>

scikit-learn silhouette score and clustering guide.

`feat: day-063 k-means`

</details>

## Day 064 — Choosing cluster counts

**Status** · Planned

Compare silhouette and stability.

**Concepts** · Within/between dispersion.

- [ ] Specify a small range of feasible cluster counts and fixed seeds.
- [ ] Compare inertia and silhouette scores across cluster counts and check stability across seeds.
- [ ] Justify one choice and record any ambiguity or unstable solutions.
- [ ] **Acceptance criteria** · No claim of objectively true segments.

**Deliverable** · Cluster report.

<details>
<summary>References and suggested commit</summary>

scikit-learn cluster evaluation.

`feat: day-064 choosing cluster counts`

</details>

## Day 065 — Segment profiles

**Status** · Planned

Describe groups using aggregates.

**Concepts** · Standardized versus original units.

- [ ] Aggregate training feature values and counts by cluster.
- [ ] Translate scaled centers back to original units and check one calculation.
- [ ] Suppress small groups and describe each profile using measured aggregate differences.
- [ ] **Acceptance criteria** · Small groups and privacy reviewed.

**Deliverable** · Aggregate table/figure.

<details>
<summary>References and suggested commit</summary>

scikit-learn clustering stability literature.

`feat: day-065 segment profiles`

</details>

## Day 066 — Segment limitations

**Status** · Planned

Test stability and practical interpretability.

**Concepts** · Cluster assignment uncertainty.

- [ ] Repeat clustering across seeds and compare assignments using a label-independent measure.
- [ ] Assign a held-out development sample without refitting the scaler or centroids.
- [ ] Describe unstable assignments and the limits of treating segments as persistent identities.
- [ ] **Acceptance criteria** · Do not call clusters customer identities.

**Deliverable** · Cluster evaluation report and plots.

<details>
<summary>References and suggested commit</summary>

SHAP documentation and NIST AI RMF.

`feat: day-066 segment limitations`

</details>

## Day 067 — Explainability foundations

**Status** · Planned

Distinguish global and local explanation.

**Concepts** · Conditional dependence caveats.

- [ ] Pick a synthetic classifier, a single prediction and a reference value.
- [ ] Change one input at a time and compare scores with the reference.
- [ ] Explain how correlated features can complicate interpretation and why the effect is not causal.
- [ ] **Acceptance criteria** · Associations not causal.

**Deliverable** · Synthetic classifier explanation.

<details>
<summary>References and suggested commit</summary>

scikit-learn permutation importance.

`docs: day-067 explainability foundations`

</details>

## Day 068 — Permutation importance

**Status** · Planned

Measure validation-score changes.

**Concepts** · Permutation and correlated features.

- [ ] Choose a validation metric and compute its unpermuted score.
- [ ] Shuffle each feature repeatedly with recorded seeds and compute score drops.
- [ ] Report the variation and discuss how correlated inputs affect the ranking.
- [ ] **Acceptance criteria** · Validation only. Uncertainty shown.

**Deliverable** · Importance report.

<details>
<summary>References and suggested commit</summary>

SHAP documentation: explainers and background data.

`feat: day-068 permutation importance`

</details>

## Day 069 — SHAP overview

**Status** · Planned

Explain additive attribution assumptions.

**Concepts** · Shapley values.

- [ ] Check model and explainer compatibility. Declare the output scale and training background sample.
- [ ] Compute SHAP contributions on a permitted example.
- [ ] Compare the baseline plus contributions with the model output on the same scale.
- [ ] **Acceptance criteria** · Background data and explainer declared.

**Deliverable** · Explainer configuration and results.

<details>
<summary>References and suggested commit</summary>

SHAP documentation, privacy-safe explanation practice.

`feat: day-069 shap overview`

</details>

## Day 070 — Local explanations

**Status** · Planned

Inspect representative errors and predictions.

**Concepts** · Baseline expectation and contributions.

- [ ] Choose a synthetic example and identify its reference prediction.
- [ ] Show which features increase or decrease the score and by how much.
- [ ] Check that the contributions reconcile with the prediction and omit private records.
- [ ] **Acceptance criteria** · No private customer row published.

**Deliverable** · Explanation examples.

<details>
<summary>References and suggested commit</summary>

SHAP documentation and responsible ML resources.

`feat: day-070 local explanations`

</details>

## Day 071 — XAI review

**Status** · Planned

Compare explanations and limitations.

**Concepts** · Stability and causality.

- [ ] Compare local explanations and global importance for the same model version.
- [ ] Record disagreements, instability and the effect of correlated inputs.
- [ ] Trace conclusions to figures and separate model associations from proposed interventions.
- [ ] **Acceptance criteria** · No retention action treated as proven.

**Deliverable** · Explainability report and figures.

<details>
<summary>References and suggested commit</summary>

PyTorch tensor and autograd tutorials.

`docs: day-071 xai review`

</details>

## Day 072 — PyTorch tensors

**Status** · Planned

Learn tensors, shapes, and autograd.

**Concepts** · Tensor operations and derivatives.

- [ ] Create a seeded synthetic tensor with an explicit shape and dtype.
- [ ] Predict the shape of a matrix operation and compute one entry manually.
- [ ] Compare the output with the prediction and check one automatic derivative by hand.
- [ ] **Acceptance criteria** · Seed and dimensions stated.

**Deliverable** · Notebook.

<details>
<summary>References and suggested commit</summary>

PyTorch neural network tutorial.

`feat: day-072 pytorch tensors`

</details>

## Day 073 — Neural network modules

**Status** · Planned

Build a small feed-forward classifier.

**Concepts** · Activations and parameter counts.

- [ ] Define input width, hidden units, activation and output shape for a small network.
- [ ] Count trainable parameters manually and verify the count in code.
- [ ] Train on synthetic or training-only data and evaluate on a separate validation sample.
- [ ] **Acceptance criteria** · Validation-only model selection.

**Deliverable** · Model code/report.

<details>
<summary>References and suggested commit</summary>

PyTorch training a classifier tutorial.

`feat: day-073 neural network modules`

</details>

## Day 074 — Training loops

**Status** · Planned

Implement optimizer, batches, and checkpoints.

**Concepts** · Gradient and optimization.

- [ ] Implement a bounded training loop with gradient reset, backward pass and optimizer update.
- [ ] Separate training and evaluation modes. Set batch size, checkpoint policy and stopping rule.
- [ ] Test one update, log losses and seeds, and record any observed nondeterminism.
- [ ] **Acceptance criteria** · Reproducible settings and stopping rule.

**Deliverable** · Training module/tests.

<details>
<summary>References and suggested commit</summary>

PyTorch regularization docs/tutorials.

`feat: day-074 training loops`

</details>

## Day 075 — Regularization

**Status** · Planned

Compare dropout/weight decay.

**Concepts** · Generalization and regularization.

- [ ] Choose a single change to dropout or weight decay and keep splits, budget and metrics fixed.
- [ ] Run comparable training and validation passes with and without the change.
- [ ] Compare generalization gaps and record any adverse effects.
- [ ] **Acceptance criteria** · Same validation protocol.

**Deliverable** · Experiment report.

<details>
<summary>References and suggested commit</summary>

PyTorch ONNX export docs, sklearn-onnx supported models.

`feat: day-075 regularization`

</details>

## Day 076 — Rust fundamentals, ownership, and borrowing

**Status** · Planned

Explain Rust ownership, moves, references, borrowing, and lifetime intuition.

**Concepts** · Ownership enforces valid access and memory safety without a garbage collector.

- [ ] Draw which binding owns a String before and after a move and when the value is dropped.
- [ ] Trace shared and mutable borrows through their last uses. Explain how lifetimes restrict references.
- [ ] Compile isolated valid examples and explain why a conflicting borrow fails without leaving broken code in the build.
- [ ] **Acceptance criteria** · Draw and explain which binding owns a value and how long each borrow remains valid.

**Deliverable** · Compilable ownership and borrowing examples.

<details>
<summary>References and suggested commit</summary>

Rust Book: ownership, references, borrowing.

`feat: day-076 rust fundamentals`

</details>

## Day 077 — Structs, enums, traits, and error handling

**Status** · Planned

Represent data with Rust types and propagate expected failures explicitly.

**Concepts** · Structs, enums, traits, Result and Option.

- [ ] Model a telecom value with a struct and enum. Use Option for an absent value.
- [ ] Write a pure function returning Result and handle both variants with pattern matching.
- [ ] Compile and test success and error cases. Explain when a trait or generic parameter would help.
- [ ] **Acceptance criteria** · Examples compile and include a handled success and error branch.

**Deliverable** · Rust types and tests for both Result variants.

<details>
<summary>References and suggested commit</summary>

Rust Book: structs, enums, traits, and error handling.

`feat: day-077 rust types and errors`

</details>

## Day 078 — Axum, Tokio, routing, and state

**Status** · Planned

Explain async execution and assemble a small typed HTTP service.

**Concepts** · Cooperative scheduling, async/await, Tokio tasks and Axum shared state.

- [ ] Verify stable Axum and Tokio versions and choose a local bind address.
- [ ] Create a health route with minimal shared state and trace one request through async/await.
- [ ] Run an integration test for the response and verify clean shutdown.
- [ ] **Acceptance criteria** · Service starts, responds to health request, and shuts down cleanly.

**Deliverable** · Health handler and integration test.

<details>
<summary>References and suggested commit</summary>

Axum documentation, Tokio tutorial, Tower documentation.

`feat: day-078 axum and tokio`

</details>

## Day 079 — PostgreSQL, SQLx, and migrations

**Status** · Planned

Persist a small record using schema migrations and parameterized queries.

**Concepts** · Relational constraints, transactions, migration history, compile-time/runtime query checks.

- [ ] Configure a local PostgreSQL development database without committing credentials.
- [ ] Apply a versioned migration to an empty database and implement one parameterized SQLx operation.
- [ ] Repeat setup on a clean database and test the operation with a synthetic record.
- [ ] **Acceptance criteria** · Migration applies reproducibly and query parameters prevent SQL concatenation.

**Deliverable** · SQL migration, repository operation and test.

<details>
<summary>References and suggested commit</summary>

SQLx documentation, PostgreSQL tutorial, SQLx migration guide.

`feat: day-079 postgres and sqlx`

</details>

## Day 080 — REST API and request validation

**Status** · Planned

Define an MVP request/response contract with bounded validation errors.

**Concepts** · HTTP methods/statuses, DTOs, validation invariants, safe error responses.

- [ ] Define request fields, allowed ranges and safe error responses for the planned churn contract.
- [ ] Test the health response and valid, missing and invalid inputs.
- [ ] Confirm invalid input yields a stable client error and no prediction is claimed without a model.
- [ ] **Acceptance criteria** · Invalid input receives a stable client error. Internal details are not exposed.

**Deliverable** · Request and error types and contract tests.

<details>
<summary>References and suggested commit</summary>

HTTP semantics, Axum extractors, Validator documentation.

`feat: day-080 api validation`

</details>

## Day 081 — Python model export to ONNX

**Status** · Planned

Check whether a fitted preprocessing-plus-model pipeline exports compatibly.

**Concepts** · ONNX graph operators, opsets, tensor types, converter coverage.

- [ ] Inventory the fitted preprocessing steps, estimator, converter versions, operators and target opset.
- [ ] Check conversion and runtime support for each step. Stop and document alternatives if any step is unsupported.
- [ ] For a supported export, record the artifact hash, schema, class order and synthetic Python and ONNX outputs.
- [ ] **Acceptance criteria** · Unsupported operators stop the path and trigger a documented alternative review.

**Deliverable** · Compatibility record and artifact contract if supported.

<details>
<summary>References and suggested commit</summary>

sklearn-onnx supported converters, ONNX documentation.

`feat: day-081 export model to onnx`

</details>

## Day 082 — ONNX Runtime using Rust

**Status** · Planned

Load a reviewed ONNX artifact with a stable Rust runtime.

**Concepts** · Tensor shape/dtype, runtime compatibility, owned buffers, numerical precision.

- [ ] Verify stable Rust binding and runtime support on the target platform.
- [ ] Load the reviewed artifact and pass a fixed synthetic tensor with the required dtype and dimensions.
- [ ] Compare output shape, class order and probability meaning with the recorded ONNX fixture.
- [ ] **Acceptance criteria** · Output shape, class order, and probability semantics match the artifact contract.

**Deliverable** · Runtime fixture and output comparison.

<details>
<summary>References and suggested commit</summary>

ort Rust documentation, ONNX Runtime compatibility matrix.

`feat: day-082 rust onnx runtime`

</details>

## Day 083 — Integrate model inference with REST API

**Status** · Planned

Connect validated input, shared preprocessing contract, and inference response.

**Concepts** · Bounded blocking work, latency budgets, model lifecycle, feature schema.

- [ ] Check export and runtime evidence before wiring the local single-customer path.
- [ ] Validate the input contract and bound blocking inference work using the reviewed model session.
- [ ] Test a synthetic request and runtime failure. Keep serving disabled until numerical parity is verified.
- [ ] **Acceptance criteria** · Request validation and inference response use the documented feature contract.

**Deliverable** · Validated handler and integration tests after prerequisite checks.

<details>
<summary>References and suggested commit</summary>

Axum docs, Tokio blocking guidance, inference contract.

`feat: day-083 inference api`

</details>

## Day 084 — Python and Rust prediction parity

**Status** · Planned

Compare Python pipeline, ONNX runtime, and Rust outputs on fixed cases.

**Concepts** · Absolute and relative tolerance, floating point accumulation and class mapping.

- [ ] Freeze a shared fixture covering typical values, boundaries, missing inputs and unknown categories.
- [ ] Set justified absolute and relative tolerances and compare Python, ONNX and Rust outputs.
- [ ] Check class order, labels and probability differences. Block serving if any required case disagrees.
- [ ] **Acceptance criteria** · Tolerance is justified and all probabilities/classes agree within contract.

**Deliverable** · Cross-runtime parity test results.

<details>
<summary>References and suggested commit</summary>

ONNX Runtime docs, NumPy testing tolerance guidance, inference contract.

`test: day-084 python rust parity`

</details>

## Day 085 — OpenAPI documentation

**Status** · Planned

Describe the implemented MVP endpoints and validation contract.

**Concepts** · Schema compatibility, required/optional fields, operation identifiers.

- [ ] Generate OpenAPI from the implemented request and response types using utoipa.
- [ ] Compare required fields, operation IDs, statuses and error bodies against route tests.
- [ ] Review documentation access and ensure examples contain only synthetic values and implemented behavior.
- [ ] **Acceptance criteria** · Generated docs match runtime behavior and reveal no unsupported endpoint claims.

**Deliverable** · Reviewed OpenAPI document.

<details>
<summary>References and suggested commit</summary>

utoipa documentation, OpenAPI specification, Swagger UI docs.

`docs: day-085 openapi`

</details>

## Day 086 — Next.js foundations

**Status** · Planned

Create a typed and accessible dashboard shell for the churn workflow.

**Concepts** · Client/server boundaries, components, state, form semantics.

- [ ] Initialize the typed Next.js project and define client and server responsibilities.
- [ ] Create a responsive, labeled dashboard shell for the prediction flow.
- [ ] Run the build and check keyboard navigation and focus order on narrow and wide layouts.
- [ ] **Acceptance criteria** · App builds and core form controls are keyboard accessible.

**Deliverable** · Typed shell and a build and keyboard check.

<details>
<summary>References and suggested commit</summary>

Next.js App Router docs, TypeScript handbook, WCAG quick reference.

`feat: day-086 nextjs foundation`

</details>

## Day 087 — Next.js foundations

**Status** · Planned

Create typed dashboard shell.

**Concepts** · Client/server boundaries.

- [ ] Extend the existing shell with Tailwind styling and typed reusable layout components.
- [ ] Keep server configuration separate from browser-visible values.
- [ ] Verify the build, responsive layout and absence of credentials in client assets.
- [ ] **Acceptance criteria** · No secret keys in browser bundle.

**Deliverable** · Dashboard app.

<details>
<summary>References and suggested commit</summary>

React accessibility docs, Next.js forms.

`docs: day-087 next.js foundations`

</details>

## Day 088 — Prediction form

**Status** · Planned

Build an accessible customer-feature form.

**Concepts** · Input constraints and UX.

- [ ] Map API fields to labeled controls with units, required flags and allowed ranges.
- [ ] Validate a synthetic example and display field-specific errors linked to controls.
- [ ] Test keyboard submission, missing values and boundary cases against the API contract.
- [ ] **Acceptance criteria** · Validation mirrors contract. Explain required fields.

**Deliverable** · UI and component checks.

<details>
<summary>References and suggested commit</summary>

Fetch API, TypeScript, and Next.js error handling docs.

`feat: day-088 prediction form`

</details>

## Day 089 — API client and errors

**Status** · Planned

Handle loading, success, validation, and server failures.

**Concepts** · Async state transitions.

- [ ] Implement a typed client for the documented request and response.
- [ ] Use labeled synthetic mocks for pending, success, validation and network error states.
- [ ] Test recovery after an error and prevent stale responses from replacing newer results.
- [ ] **Acceptance criteria** · No fabricated live prediction.

**Deliverable** · Dashboard integration layer.

<details>
<summary>References and suggested commit</summary>

Plotly docs, accessible data visualization guidance.

`feat: day-089 api client and errors`

</details>

## Day 090 — Analytics presentation

**Status** · Planned

Present measured aggregate outputs transparently.

**Concepts** · Rates, intervals, thresholds.

- [ ] Define empty, loading and populated views using supported response fields.
- [ ] Label probabilities, thresholds, units and model provenance when available.
- [ ] Verify that missing data never appears as a zero measurement or invented prediction.
- [ ] **Acceptance criteria** · Only backed-by-data outputs shown.

**Deliverable** · Dashboard views.

<details>
<summary>References and suggested commit</summary>

Next.js and Axum docs, CORS specification.

`feat: day-090 analytics presentation`

</details>

## Day 091 — Frontend/backend integration

**Status** · Planned

Connect UI to locally running Rust service.

**Concepts** · CORS, request lifecycle.

- [ ] Confirm parity and configure the local frontend origin and backend address.
- [ ] Send a synthetic request through the form and compare the displayed result with the API response.
- [ ] Exercise a rejected request and an unavailable service without exposing a public endpoint.
- [ ] **Acceptance criteria** · No public unauthenticated production exposure.

**Deliverable** · Integration evidence.

<details>
<summary>References and suggested commit</summary>

Docker getting-started guide.

`feat: day-091 frontend/backend integration`

</details>

## Day 092 — Docker basics

**Status** · Planned

Containerize components for local reproducibility.

**Concepts** · Image layers and runtime config.

- [ ] Define minimal API and dashboard build stages with explicit inputs and ignore rules.
- [ ] Build locally and supply runtime configuration separately from the images.
- [ ] Start each container, verify expected behavior and inspect layers for accidental sensitive files.
- [ ] **Acceptance criteria** · No secret baked into image.

**Deliverable** · Dockerfiles.

<details>
<summary>References and suggested commit</summary>

GitHub Actions security hardening, Dependabot docs.

`feat: day-092 docker basics`

</details>

## Day 093 — CI/CD hardening

**Status** · Planned

Extend quality and integration workflows.

**Concepts** · Least privilege and supply chain.

- [ ] Review workflow permissions and pin the actions and tool versions used by the checks.
- [ ] Key dependency caches to lockfiles and limit generated artifacts to approved outputs.
- [ ] Test a clean build and verify that failed checks stop dependent steps.
- [ ] **Acceptance criteria** · Pin/review actions and permissions.

**Deliverable** · Workflow updates.

<details>
<summary>References and suggested commit</summary>

MLflow tracking docs.

`feat: day-093 ci/cd hardening`

</details>

## Day 094 — Experiment tracking

**Status** · Planned

Track configuration, hashes, and outcomes.

**Concepts** · Lineage and reproducibility.

- [ ] Configure MLflow for local storage and identify the dataset, code and model versions.
- [ ] Log a reproducible run with parameters, seed, metrics and reviewed artifacts.
- [ ] Retrieve the run by ID and verify that no private records or credentials were logged.
- [ ] **Acceptance criteria** · No data/secrets uploaded externally.

**Deliverable** · Experiment records.

<details>
<summary>References and suggested commit</summary>

NIST AI RMF, Evidently drift documentation for study.

`feat: day-094 experiment tracking`

</details>

## Day 095 — Monitoring and drift simulation

**Status** · Planned

Simulate schema, feature, and score drift safely.

**Concepts** · Distribution shift.

- [ ] Create a synthetic reference distribution and controlled shifts in schema, feature values and model scores.
- [ ] Define a drift statistic, threshold and minimum sample size before running the simulation.
- [ ] Test unchanged and shifted samples and record the response to a trigger and the limits of the simulation.
- [ ] **Acceptance criteria** · No claim of production detection.

**Deliverable** · Drift simulation tests and trigger definitions.

<details>
<summary>References and suggested commit</summary>

Pytest, SQLx and API contract testing docs.

`feat: day-095 monitoring and drift simulation`

</details>

## Day 096 — Integration testing

**Status** · Planned

Exercise Python export → Rust API → UI contracts.

**Concepts** · Contract and failure testing.

- [ ] Prepare deterministic synthetic inputs and the expected output contract for the full flow.
- [ ] Run the valid case across the frontend, API and reviewed inference path.
- [ ] Check invalid input and unavailable dependencies. Verify safe responses and fixture isolation.
- [ ] **Acceptance criteria** · No private data. Expected errors covered.

**Deliverable** · Integration test suite.

<details>
<summary>References and suggested commit</summary>

OWASP ASVS/API Security Top 10, data privacy guidance.

`feat: day-096 integration testing`

</details>

## Day 097 — Security and privacy review

**Status** · Planned

Review auth, authorization, logging, limits, data retention.

**Concepts** · Threat boundaries.

- [ ] Map trust boundaries, sensitive fields and intended access for each implemented route.
- [ ] Review authentication, authorization, request limits, dependencies, logs and data retention. Record findings by severity.
- [ ] Test each correction and keep deployment blocked while high-risk findings remain unresolved.
- [ ] **Acceptance criteria** · No deployment until high-risk findings resolved.

**Deliverable** · Security checklist/evidence.

<details>
<summary>References and suggested commit</summary>

Docker Compose docs, deployment provider docs to be reviewed at decision time.

`docs: day-097 security and privacy review`

</details>

## Day 098 — Deployment readiness

**Status** · Planned

Assess environment and costs before selecting hosting.

**Concepts** · Capacity and operational tradeoffs.

- [ ] List runtime requirements, configuration, capacity assumptions and operating costs.
- [ ] Rehearse startup, health checks, shutdown and rollback locally.
- [ ] Record the readiness decision and open blockers. Leave provisioning and public exposure for separate approval.
- [ ] **Acceptance criteria** · No paid provisioning without separate approval.

**Deliverable** · Readiness decision.

<details>
<summary>References and suggested commit</summary>

Diátaxis documentation framework, model/data cards literature.

`feat: day-098 deployment readiness`

</details>

## Day 099 — Final documentation

**Status** · Planned

Reconcile docs, roadmap, data/model cards, limitations.

**Concepts** · Evidence quality.

- [ ] Write setup and usage steps that work from a clean checkout with synthetic inputs.
- [ ] Reproduce the documented commands and check internal links and examples.
- [ ] Match README, roadmap, data card and model card claims to evidence and list limitations and deferred features.
- [ ] **Acceptance criteria** · No fabricated scores or unsupported claims.

**Deliverable** · Release documentation.

<details>
<summary>References and suggested commit</summary>

Semantic Versioning, Keep a Changelog, GitHub Releases docs.

`docs: day-099 final documentation`

</details>

## Day 100 — Final release

**Status** · Planned

Tag an evidence-backed educational release.

**Concepts** · Versioning and changelog.

- [ ] Run the final checks and reconcile the candidate version, changelog and evidence.
- [ ] Review release gates, list unresolved work and prepare accurate release notes.
- [ ] Record the release decision. Tag or publish only after the gates pass and explicit authorization is available.
- [ ] **Acceptance criteria** · Only release if all gates pass. Unresolved work listed.

**Deliverable** · Release candidate.

<details>
<summary>References and suggested commit</summary>

Official documentation for the named library or concept, record the exact version used.

`feat: day-100 final release`

</details>
