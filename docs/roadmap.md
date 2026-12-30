# 100-day learning roadmap

**Verified progress** · 11/100 days complete (11%) · Days 001–011 completed

[Day 001 checklist](#day-001--initialize-the-learning-workspace) · [Day 002 checklist](#day-002--python-values-and-functions) · [Day 003 checklist](#day-003--python-collections) · [Day 004 checklist](#day-004--control-flow-and-comprehensions) · [Day 005 checklist](#day-005--modules-imports-and-exceptions) · [Day 006 checklist](#day-006--numpy-arrays) · [Day 007 checklist](#day-007--numpy-operations) · [Day 008 checklist](#day-008--pandas-foundations) · [Day 009 checklist](#day-009--dataset-acquisition-and-provenance) · [Day 010 checklist](#day-010--dataset-schema-and-split-reservation) · [Day 011 checklist](#day-011--missingness-and-data-types) · [Phase overview](../ROADMAP.md)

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

**Steps**

1. Read [uv: working on projects](https://docs.astral.sh/uv/guides/projects/) and [The Rust Book: getting started](https://doc.rust-lang.org/book/ch01-00-getting-started.html).
2. Open the repository and write one line on the role of `src/telcora/`, `api/`, `tests/` and `dashboard/`.
3. Run `make install`. It installs the locked development dependencies and the pre-commit hooks.
4. Read [tests/test_project.py](../tests/test_project.py), then run `uv run --locked pytest tests/test_project.py`.
5. Run `make api-run` and `make api-test`. Compare the printed message with [api/tests/startup.rs](../api/tests/startup.rs).
6. Confirm that `data/`, `models/` and `dashboard/` hold no dataset, model or application.
7. Run `uv run --locked pre-commit run --all-files`.
8. On GitHub, verify the public repository, the push to `main`, the CI run and the repository topics.
9. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Reproducible Python and Rust workspace with local checks and CI.

**Acceptance criteria** · The setup checks pass and the initial repository, push, topics and CI run are verified. The Rust executable prints its startup message and exits successfully.

<details>
<summary>References and suggested commit</summary>

- [uv: working on projects](https://docs.astral.sh/uv/guides/projects/)
- [The Rust Book: getting started](https://doc.rust-lang.org/book/ch01-00-getting-started.html)
- [The Cargo Book: guide](https://doc.rust-lang.org/cargo/guide/)
- [pre-commit](https://pre-commit.com/)
- [Python, packaging, uv, Cargo and Rust resources](resources.md)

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

**Steps**

1. Read [Python tutorial: an informal introduction](https://docs.python.org/3/tutorial/introduction.html), the sections on numbers and text, and [Python tutorial: defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions).
2. Calculate by hand the total, annual charge, discount, net charge and tenure in years for 24 months at Rp150,000 with a 10% discount.
3. Open `exercises/day_002_values_functions.py`. Exercises 01–03: declare the six values with type hints, print their values and types, format them with [Python tutorial: formatted string literals](https://docs.python.org/3/tutorial/inputoutput.html#formatted-string-literals) and compute the five results.
4. Exercises 04–08: write each function with parameter and return types. Return the value and keep printing outside the function.
5. Exercise 09: read [Python tutorial: scopes and namespaces](https://docs.python.org/3/tutorial/classes.html#python-scopes-and-namespaces). Predict the value of `monthly_charge` after calling `change_charge`, then run it.
6. Exercise 10: add the assertions, including zero months, zero charge, 0% and 100% discounts and a fractional year.
7. Run `uv run --locked python exercises/day_002_values_functions.py`. Read [tests/test_day_002.py](../tests/test_day_002.py) to see how Pytest runs the exercise.
8. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · [Exercises 01–10](../exercises/day_002_values_functions.py) with runnable examples and assertions.

**Acceptance criteria** · Each function declares its inputs and output. The examples run successfully and all 15 assertions pass.

**Evidence** · [The billing test](../tests/test_day_002.py) runs the exercise and checks the displayed types, currency format and scope example as part of `make check`.

<details>
<summary>References and suggested commit</summary>

- [Python tutorial: an informal introduction](https://docs.python.org/3/tutorial/introduction.html)
- [Python tutorial: defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Python tutorial: formatted string literals](https://docs.python.org/3/tutorial/inputoutput.html#formatted-string-literals)
- [Python tutorial: scopes and namespaces](https://docs.python.org/3/tutorial/classes.html#python-scopes-and-namespaces)
- [typing: support for type hints](https://docs.python.org/3/library/typing.html)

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

**Steps**

1. Read [Python tutorial: data structures](https://docs.python.org/3/tutorial/datastructures.html).
2. Open `exercises/day_003_collections.py`. Exercises 01–02: store the three dictionaries in a list, then pair the first ID and plan in a tuple and unpack it.
3. Exercise 03: predict the unique plans before building the set.
4. Exercise 04: predict the result of `==` and `is` for two separately created dictionaries, for a second name bound to the same dictionary and for a copy. Run it and read [copy: shallow and deep copy operations](https://docs.python.org/3/library/copy.html).
5. Exercise 05: check membership of Ultra in the list and in the set. Print the hashes and read [Built-in function hash](https://docs.python.org/3/library/functions.html#hash). Write why set membership is faster on average.
6. Run `uv run --locked python exercises/day_003_collections.py`. Compare your results with [tests/test_day_003.py](../tests/test_day_003.py).
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · [Collection exercises 01–05](../exercises/day_003_collections.py) and [checks for the transformations](../tests/test_day_003.py).

<details>
<summary>References and suggested commit</summary>

- [Python tutorial: data structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Built-in function hash](https://docs.python.org/3/library/functions.html#hash)
- [copy: shallow and deep copy operations](https://docs.python.org/3/library/copy.html)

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

**Steps**

1. Read [Python tutorial: more control flow tools](https://docs.python.org/3/tutorial/controlflow.html) through the `for` statement, then [Python tutorial: list comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions).
2. Open `exercises/day_004_control_flow.py`. Exercise 01: add the `is_active` values.
3. Trace the mixed example by hand. After each iteration, write both counts and check that their sum equals the number of records processed.
4. Exercise 02: write `count_subscriptions` with a `for` loop and `if/else`.
5. Exercise 03: write `select_active` with a list comprehension.
6. Exercise 04: add assertions for the empty input, C002 alone and the mixed input.
7. Run `uv run --locked python exercises/day_004_control_flow.py`.
8. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · A working script and tests. Run `uv run --locked python exercises/day_004_control_flow.py` to check the examples, then run `make check`.

**Evidence** · [The subscription test](../tests/test_day_004.py) runs the three examples and checks an all-active list in reverse ID order with a different plan.

<details>
<summary>References and suggested commit</summary>

- [Python tutorial: more control flow tools](https://docs.python.org/3/tutorial/controlflow.html)
- [Python tutorial: list comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions)
- [Truth value testing](https://docs.python.org/3/library/stdtypes.html#truth-value-testing)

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

**Steps**

1. Read [Python tutorial: modules](https://docs.python.org/3/tutorial/modules.html) and [Python tutorial: errors and exceptions](https://docs.python.org/3/tutorial/errors.html), the sections on handling and raising exceptions.
2. Exercise 01: move `calculate_total_charges` to `src/telcora/billing.py`. Import it from `telcora.billing` in the Day 002 and Day 005 exercises.
3. Exercise 02: open `exercises/day_005_modules_imports_exceptions.py`. Raise `ValueError` for negative months in the billing function. Catch it in `show_total`.
4. Exercise 03: predict the output for 24 months, a negative month count and zero months, in that order. Run `uv run --locked python exercises/day_005_modules_imports_exceptions.py`.
5. From a directory outside the project, run the exercise with the project's `.venv/bin/python -I`. Read [Python command line: isolated mode](https://docs.python.org/3/using/cmdline.html#cmdoption-I) to see what isolated mode excludes.
6. Read [tests/test_day_005.py](../tests/test_day_005.py).
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · [Day 005 exercise](../exercises/day_005_modules_imports_exceptions.py) and [billing and import tests](../tests/test_day_005.py). Run `uv run --locked python exercises/day_005_modules_imports_exceptions.py`.

<details>
<summary>References and suggested commit</summary>

- [Python tutorial: modules](https://docs.python.org/3/tutorial/modules.html)
- [Python tutorial: errors and exceptions](https://docs.python.org/3/tutorial/errors.html)
- [Python command line: isolated mode](https://docs.python.org/3/using/cmdline.html#cmdoption-I)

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

**Steps**

1. Read the basics in [NumPy quickstart](https://numpy.org/doc/stable/user/quickstart.html) and the general broadcasting rules in [NumPy broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html).
2. Open `exercises/day_006_numpy_arrays.py`. Exercise 01: predict the shape, build the array with an explicit integer dtype and read the second customer's tenure by index.
3. On paper, align the shapes `(3, 2)` and `(2,)` with the broadcasting rule. Compute the first adjusted row by hand.
4. Exercise 02: multiply the array by the two factors. Print the dtype of the result and explain why it changed.
5. Exercise 03: assert the first row against your hand values, the output shape and the unchanged original array.
6. Run `uv run --locked python exercises/day_006_numpy_arrays.py`.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · [Day 006 exercise](../exercises/day_006_numpy_arrays.py). Run `uv run --locked python exercises/day_006_numpy_arrays.py`.

**Evidence** · [The broadcasting test](../tests/test_day_006.py) checks the array shapes, input dtype, unchanged original values and all three adjusted rows.

<details>
<summary>References and suggested commit</summary>

- [NumPy quickstart](https://numpy.org/doc/stable/user/quickstart.html)
- [NumPy broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html)
- [NumPy indexing on ndarrays](https://numpy.org/doc/stable/user/basics.indexing.html)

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

**Steps**

1. Select the project kernel following [Notebook setup instructions](../notebooks/README.md). Open `notebooks/day-007-numpy-operations.ipynb`.
2. Run the guided example and read the explanation of reduction axes.
3. Exercise 01: reshape the six values with [numpy.reshape](https://numpy.org/doc/stable/reference/generated/numpy.reshape.html), build the mask and count the missing entries.
4. Exercise 02: write the predicted shape of each result first. Compute the means per month with [numpy.nanmean](https://numpy.org/doc/stable/reference/generated/numpy.nanmean.html) and the recorded sums per customer. Use the mask to find the incomplete totals.
5. Exercise 03: calculate one mean and one sum by hand. Compare them with [numpy.testing.assert_allclose](https://numpy.org/doc/stable/reference/generated/numpy.testing.assert_allclose.html) at a stated tolerance.
6. Restart the kernel and run all cells.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · [Day 007 notebook](../notebooks/day-007-numpy-operations.ipynb). Select the project kernel using the [notebook setup instructions](../notebooks/README.md).

<details>
<summary>References and suggested commit</summary>

- [numpy.reshape](https://numpy.org/doc/stable/reference/generated/numpy.reshape.html)
- [numpy.nanmean](https://numpy.org/doc/stable/reference/generated/numpy.nanmean.html)
- [numpy.testing.assert_allclose](https://numpy.org/doc/stable/reference/generated/numpy.testing.assert_allclose.html)
- [Notebook setup instructions](../notebooks/README.md)

`feat: day-007 numpy operations`

</details>

## Day 008 — Pandas foundations

**Status** · Completed

Inspect DataFrames, dtypes, selection, and summaries.

**Concepts** · Tabular schema and cardinality.

- [x] **01** Read a synthetic CSV with an ID, plan and monthly charge. Preserve leading zeros in IDs.
- [x] **02** Inspect the column types, missing values and number of distinct plans.
- [x] **03** Compare row counts and one category count with the fixture. Keep real data out of this exercise.
- [x] **Acceptance criteria** · No real dataset download before scheduled day.

**Steps**

1. Read [Read and write tabular data](https://pandas.pydata.org/docs/getting_started/intro_tutorials/02_read_write.html). Find the `read_csv` argument that sets column types.
2. Open [the Day 008 notebook](../notebooks/day-008-pandas-foundations.ipynb). Before running any cell, write your predictions in a markdown cell: each column's type with and without explicit types, the row count, missing values per column and the number of distinct plans.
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

**Deliverable** · [Day 008 notebook](../notebooks/day-008-pandas-foundations.ipynb) with an inline synthetic CSV.

**Evidence** · The notebook verifies five subscriptions across three plans. Three subscriptions use Basic and two of those have recorded charges, including one zero.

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

**Status** · Completed. See the [local educational use policy](../data/README.md#local-educational-use).

Review terms and acquire the chosen dataset.

**Concepts** · Sampling frame, unit of observation, target.

- [x] **01** Review the source terms and document unresolved permissions and local-use limits.
- [x] **02** Save the source CSV in `data/raw/` and verify that Git ignores it.
- [x] **03** Record the source, terms, retrieval date, version, SHA-256, schema, observation unit and population limits in the data documentation.
- [x] **Acceptance criteria** · Source notices and limitations recorded. Git ignores the local CSV. No data or trained models committed or redistributed.

**Steps**

1. Read the acquisition plan in [data/README.md](../data/README.md). Then open [Telco Customer Churn dataset page](https://www.kaggle.com/datasets/blastchar/telco-customer-churn) and read the license and the provider notices.
2. Record the exact license notice, attribution, verified permissions and uncertainties in `data/README.md`. Follow the source terms and limit use to local, noncommercial education. Stop if the terms prohibit the intended use.
3. Download the versioned archive through Kaggle’s website or API. Extract the CSV into `data/raw/` and leave that copy unchanged.
4. Run `git status --ignored data/` and confirm that the CSV is listed as ignored.
5. Compute the hash with `shasum -a 256 data/raw/<file>.csv`. Read only the header and the row count with pandas. Do not explore the values yet.
6. Record the retrieval date, dataset version, filename, hash, column names, row count, observation unit and population limits in `data/README.md`.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · An ignored local CSV and a [provenance record](../data/README.md#day-009-provenance-record).

<details>
<summary>References and suggested commit</summary>

- [Telco Customer Churn dataset page](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)
- [Kaggle CLI documentation](https://github.com/Kaggle/kaggle-cli/blob/main/docs/README.md)
- [hashlib: secure hashes](https://docs.python.org/3/library/hashlib.html)

`feat: day-009 dataset acquisition and provenance`

</details>

## Day 010 — Dataset schema and split reservation

**Status** · Completed. See the [notebook](../notebooks/day-010-schema-and-split.ipynb) and [data card](../data/README.md#day-010-data-card).

Validate observed schema and reserve a sealed test split before decision-driving EDA.

**Concepts** · Sampling, stratification, temporal/group split logic.

- [x] Identify the target, positive class, identifiers, time fields and prediction cutoff.
- [x] Choose a group, time or stratified split as the data permits. Reserve validation and test before exploratory decisions.
- [x] Record the seed or cutoff and partition sizes. Verify disjointness and keep test labels sealed.
- [x] **Acceptance criteria** · Split choice justified. Test labels remain sealed.

**Steps**

1. Add scikit-learn with `uv add scikit-learn`. Read [train_test_split](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html), especially the `stratify` and `random_state` arguments.
2. Create `notebooks/day-010-schema-and-split.ipynb`. Load the raw CSV with every column as a string so that nothing is coerced.
3. In a markdown cell, give each column a role: identifier, feature or target. Name the positive class. Check whether a time field or a repeated customer exists.
4. Choose the split type from that evidence. Write the reason, the seed and the partition fractions before running the split.
5. Split the identifiers into train, validation and test. Save the assignment to `data/interim/split_manifest.csv`, which Git ignores.
6. Assert that the three partitions are disjoint and cover every row. Look at partition sizes only. Do not summarize test labels.
7. Add a data card section to `data/README.md` with the schema, split type, seed, sizes and manifest hash.
8. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Data card and split metadata.

<details>
<summary>References and suggested commit</summary>

- [train_test_split](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html)
- [Cross-validation iterators for stratified and grouped data](https://scikit-learn.org/stable/modules/cross_validation.html)
- [pandas dtypes](https://pandas.pydata.org/docs/user_guide/basics.html#dtypes)

`feat: day-010 dataset schema and split reservation`

</details>

## Day 011 — Missingness and data types

**Status** · Completed. The [conversion checks](../notebooks/day-011-missingness-and-types.ipynb#Exercise-03--Conversion-checks) retained 4,930 training rows. Seven whitespace-only entries in `TotalCharges` became missing. No nonblank numeric input failed parsing.

Identify invalid and missing values without guessing.

**Concepts** · Missingness mechanisms and measurement scales.

- [x] On training data, count nulls, blanks and numeric parse failures separately.
- [x] List allowed categories and measurement scales. Define a [conversion rule for each affected field](../notebooks/day-011-missingness-and-types.ipynb#Training-schema-and-conversion-rules).
- [x] Check a synthetic blank and malformed number. Compare missing counts before and after conversion.
- [x] **Acceptance criteria** · Every conversion has explicit evidence/rule.

**Steps**

1. Read [pandas.to_numeric](https://pandas.pydata.org/docs/reference/api/pandas.to_numeric.html), especially the `errors` argument.
2. Create `notebooks/day-011-missingness-and-types.ipynb`. Load the raw CSV as strings and keep only the rows marked as training in `data/interim/split_manifest.csv`.
3. For each column, count nulls, blank or whitespace-only strings, and values that fail numeric parsing. Keep the three counts separate.
4. Write a table in a markdown cell: column, measurement scale, allowed categories and conversion rule.
5. Build a synthetic frame with one blank and one malformed number. Apply your rules and assert the result.
6. Apply the rules to the training rows. Compare the missing counts before and after and explain each difference. Restart the kernel and run all cells.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Validation rules and conversion counts.

<details>
<summary>References and suggested commit</summary>

- [Working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html)
- [pandas.to_numeric](https://pandas.pydata.org/docs/reference/api/pandas.to_numeric.html)
- [Level of measurement](https://en.wikipedia.org/wiki/Level_of_measurement)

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

**Steps**

1. Read [pytest: parametrize tests](https://docs.pytest.org/en/stable/how-to/parametrize.html).
2. Write the contract first as a table in the module docstring: required fields, types, ranges and allowed categories, taken from the Day 011 rules.
3. Create `src/telcora/data/__init__.py` and `src/telcora/data/validation.py`. Write one function that takes a row as a `dict` and returns a list of field-specific errors. Each message names the field and the rule, never the value.
4. Create `tests/test_day_012.py`. Test a valid synthetic row, a missing field, a wrong type and a value outside the allowed range.
5. Run `uv run --locked pytest tests/test_day_012.py`. Validate the same row twice and confirm identical output.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Validator and tests.

<details>
<summary>References and suggested commit</summary>

- [pytest: parametrize tests](https://docs.pytest.org/en/stable/how-to/parametrize.html)
- [dataclasses](https://docs.python.org/3/library/dataclasses.html)
- [pandera, for design review only](https://pandera.readthedocs.io/en/stable/)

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

**Steps**

1. Read [DataFrame.duplicated](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.duplicated.html), especially the `subset` and `keep` arguments.
2. Create `notebooks/day-013-duplicates-and-identifiers.ipynb`. Load the training rows only.
3. Count exact duplicate rows. Separately count identifiers that occur more than once.
4. Use the observation unit from `data/README.md` to decide whether a repeat is a second observation or an accidental copy. Write the reasoning.
5. Load the split manifest and assert that no identifier appears in two partitions.
6. Write `reports/day-013-duplicate-audit.md` with aggregate counts only and the list of columns excluded from predictors.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Audit report.

<details>
<summary>References and suggested commit</summary>

- [DataFrame.duplicated](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.duplicated.html)
- [collections.Counter](https://docs.python.org/3/library/collections.html#collections.Counter)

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

**Steps**

1. Read [Working with text data](https://pandas.pydata.org/docs/user_guide/text.html), the section on string methods.
2. List the rules in the module docstring before coding: whitespace, missing markers and invalid values. No rule may use a mean, median or any other learned statistic.
3. Create `src/telcora/data/cleaning.py` with a function that takes a DataFrame and returns a cleaned copy.
4. Create `tests/test_day_014.py` with a synthetic fixture. Assert that the input frame is unchanged after the call.
5. Assert the before and after counts for each rule. Clean the output a second time and assert that nothing changes.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Cleaning module and tests.

<details>
<summary>References and suggested commit</summary>

- [Working with text data](https://pandas.pydata.org/docs/user_guide/text.html)
- [Working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html)
- [Copy-on-Write](https://pandas.pydata.org/docs/user_guide/copy_on_write.html)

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

**Steps**

1. Skim [Datasheets for Datasets](https://arxiv.org/abs/1803.09010), the composition and collection questions.
2. Create `notebooks/day-015-validation-report.ipynb`. Check the raw file's SHA-256 against `data/README.md`, then load the training rows.
3. Run the Day 012 validator and the Day 014 cleaning. Count rows, missing fields and violations per rule.
4. For each rate, write its numerator, denominator and exclusions. Recompute one rate by hand.
5. Write `reports/day-015-validation-report.md` with the dataset version, hash, counts, rates and limitations.
6. Read the report once more and remove any raw row or identifier.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Report in reports/.

<details>
<summary>References and suggested commit</summary>

- [Datasheets for Datasets](https://arxiv.org/abs/1803.09010)
- [Data Cards Playbook](https://sites.research.google/datacardsplaybook/)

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

**Steps**

1. Add Matplotlib with `uv add matplotlib`. Read [Matplotlib quick start](https://matplotlib.org/stable/users/explain/quick_start.html), the parts of a figure.
2. Create `notebooks/day-016-eda-target-numeric.ipynb`. Load the training rows and assert that no validation or test identifier is present.
3. Count the target classes and compute the churn fraction. Write the numerator and denominator.
4. Choose one numeric feature. Predict whether its mean or its median is larger. Plot a histogram with axis labels, units and the sample size in the title.
5. Compute the mean, median, standard deviation and quartiles. Assert that the plotted count equals the nonmissing row count. Note any outliers.
6. Save the figure to `reports/figures/day-016-<feature>.png`. Restart the kernel and run all cells.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Notebook and figures.

<details>
<summary>References and suggested commit</summary>

- [Matplotlib quick start](https://matplotlib.org/stable/users/explain/quick_start.html)
- [How do I create plots in pandas?](https://pandas.pydata.org/docs/getting_started/intro_tutorials/04_plotting.html)
- [DataFrame.describe](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.describe.html)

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

**Steps**

1. Read [Series.value_counts](https://pandas.pydata.org/docs/reference/api/pandas.Series.value_counts.html), especially the `dropna` argument.
2. Create `notebooks/day-017-eda-categorical.ipynb` with the training rows only.
3. Count customers per contract category and per one service category. Include missing values in the counts.
4. Build one table per feature with the churn count, group size and churn fraction of each category.
5. Recalculate one fraction by hand in a markdown cell.
6. Choose a minimum group size and flag the groups below it. Plot the fractions as a bar chart that shows each group size. Save it under `reports/figures/`. Restart the kernel and run all cells.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Notebook figures.

<details>
<summary>References and suggested commit</summary>

- [Categorical data](https://pandas.pydata.org/docs/user_guide/categorical.html)
- [Series.value_counts](https://pandas.pydata.org/docs/reference/api/pandas.Series.value_counts.html)
- [Group by: split-apply-combine](https://pandas.pydata.org/docs/user_guide/groupby.html)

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

**Steps**

1. Read the introduction of [Confounding](https://en.wikipedia.org/wiki/Confounding).
2. Create `notebooks/day-018-eda-relationships.ipynb` with the training rows only. Write the relationship you expect between two features before plotting.
3. Plot the two features together. Repeat the plot separately for each churn group.
4. For each feature, write when its value becomes known relative to the prediction moment. Flag any feature known only after the outcome.
5. Report the association as a number with its sample size. Name one plausible confounder and how it could produce the pattern.
6. Reread your text and replace causal wording with associative wording. Restart the kernel and run all cells.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Notebook with aggregate comparisons.

<details>
<summary>References and suggested commit</summary>

- [DataFrame.corr](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.corr.html)
- [SciPy statistics tutorial](https://docs.scipy.org/doc/scipy/tutorial/stats.html)
- [Confounding](https://en.wikipedia.org/wiki/Confounding)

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

**Steps**

1. Read [pandas.cut](https://pandas.pydata.org/docs/reference/api/pandas.cut.html), especially the `bins` and `right` arguments.
2. Create `notebooks/day-019-eda-churn-slices.ipynb` with the training rows only. Define the tenure band edges in a markdown cell before computing any rate.
3. Compute the churn count, denominator and rate for each tenure band and each contract group.
4. Assert that the denominators sum to the training row count and the churn counts sum to the total churn count.
5. Set a suppression threshold. Replace the rate of each sparse cell with a suppression marker.
6. Write `reports/day-019-churn-slices.md` with the aggregate table only.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Aggregate report.

<details>
<summary>References and suggested commit</summary>

- [pandas.cut](https://pandas.pydata.org/docs/reference/api/pandas.cut.html)
- [Group by: split-apply-combine](https://pandas.pydata.org/docs/user_guide/groupby.html)
- [Binomial proportion confidence interval](https://en.wikipedia.org/wiki/Binomial_proportion_confidence_interval)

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

**Steps**

1. Reread the notebooks and reports from Days 016–019.
2. Create `reports/day-020-eda-synthesis.md` with a table: observation, figure or table, sample and calculation.
3. Mark each row as a finding that was measured or a hypothesis still to be tested.
4. Read [Common pitfalls: data leakage](https://scikit-learn.org/stable/common_pitfalls.html). For each supported pattern, propose one transformation and name one leakage risk.
5. State which partitions were read during Days 016–019. Verify the statement by checking the manifest filter in each notebook.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · EDA report and figures.

<details>
<summary>References and suggested commit</summary>

- [Common pitfalls: data leakage](https://scikit-learn.org/stable/common_pitfalls.html)
- [Preprocessing data](https://scikit-learn.org/stable/modules/preprocessing.html)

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

**Steps**

1. Review conditional probability in [Khan Academy: probability](https://www.khanacademy.org/math/statistics-probability/probability-library).
2. On paper, build a 2 × 2 table of synthetic counts with totals: churned or retained by monthly or yearly contract.
3. Calculate P(churn), P(churn | monthly) and P(monthly | churn) by hand.
4. Create `exercises/day_021_probability.py`. Store the counts, compute the three probabilities and assert them against the hand values written as comments.
5. Recover P(monthly | churn) from P(churn | monthly) with Bayes' rule. Assert that both routes agree.
6. Create `tests/test_day_021.py` following the pattern in [tests/test_day_006.py](../tests/test_day_006.py).
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Probability exercises with hand calculations.

<details>
<summary>References and suggested commit</summary>

- [Khan Academy: probability](https://www.khanacademy.org/math/statistics-probability/probability-library)
- [pandas.crosstab](https://pandas.pydata.org/docs/reference/api/pandas.crosstab.html)
- [Bayes' theorem](https://en.wikipedia.org/wiki/Bayes%27_theorem)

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

**Steps**

1. Read the chapter on the sampling distribution of a proportion in [OpenIntro Statistics](https://www.openintro.org/book/os/).
2. Choose a synthetic sample: the number of customers and the number who churned. Write the sampling assumptions as comments.
3. Compute the sample proportion, its standard error and the 95% interval by hand.
4. Create `exercises/day_022_sampling_uncertainty.py`. Compute the same values and assert them against the hand calculation.
5. Quadruple the sample size at the same proportion. Predict the new interval width, then compare.
6. Create `tests/test_day_022.py`.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Interval calculations with assumptions.

<details>
<summary>References and suggested commit</summary>

- [OpenIntro Statistics](https://www.openintro.org/book/os/)
- [Binomial proportion confidence interval](https://en.wikipedia.org/wiki/Binomial_proportion_confidence_interval)
- [statistics.NormalDist](https://docs.python.org/3/library/statistics.html#normaldist-objects)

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

**Steps**

1. Add SciPy with `uv add scipy`. Read the chapter on inference for categorical data in [OpenIntro Statistics](https://www.openintro.org/book/os/).
2. Create `exercises/day_023_hypothesis_test.py`. At the top, write the question, the null hypothesis, the alternative and the significance level as comments before any computation.
3. Build a synthetic 2 × 2 table. Check the expected-count assumption of the test.
4. Compute the statistic and p-value with [scipy.stats.chi2_contingency](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html). Compute the expected count of one cell by hand and assert it.
5. Print the decision, the number of comparisons made and one sentence on why the result cannot establish causation.
6. Create `tests/test_day_023.py` that checks the statistic and the expected counts.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Test results and interpretation.

<details>
<summary>References and suggested commit</summary>

- [OpenIntro Statistics](https://www.openintro.org/book/os/)
- [scipy.stats.chi2_contingency](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html)
- [Multiple comparisons problem](https://en.wikipedia.org/wiki/Multiple_comparisons_problem)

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

**Steps**

1. Read the definition in [Odds ratio](https://en.wikipedia.org/wiki/Odds_ratio).
2. Create `notebooks/day-024-effect-sizes.ipynb`. Build a synthetic contingency table with explicit group totals and event counts.
3. In a markdown cell, calculate by hand the risk per group, the risk difference, the odds per group and the odds ratio.
4. Compute the same values in code and compare them with a stated tolerance.
5. Compute Cramér's V with [scipy.stats.contingency.association](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.contingency.association.html). Write its range and what the two ends of the range mean.
6. Restart the kernel and run all cells.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Notebook.

<details>
<summary>References and suggested commit</summary>

- [Contingency table functions](https://docs.scipy.org/doc/scipy/reference/stats.contingency.html)
- [scipy.stats.contingency.association](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.contingency.association.html)
- [Odds ratio](https://en.wikipedia.org/wiki/Odds_ratio)
- [Cramér's V](https://en.wikipedia.org/wiki/Cram%C3%A9r%27s_V)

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

**Steps**

1. Reread the deliverables of Days 021–024.
2. Create `reports/day-025-statistical-review.md` with a table: analysis, sample, estimate, uncertainty and assumptions.
3. Pick one estimate, rerun its script or notebook and confirm the same value. Record the command.
4. Read [Selection bias](https://en.wikipedia.org/wiki/Selection_bias). Use `data/README.md` to describe how the sample was collected and which populations the findings can describe.
5. Check each claim in the report against a computed value. Delete claims without one.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Statistical analysis report and test results.

<details>
<summary>References and suggested commit</summary>

- [OpenIntro Statistics](https://www.openintro.org/book/os/)
- [Selection bias](https://en.wikipedia.org/wiki/Selection_bias)
- [External validity](https://en.wikipedia.org/wiki/External_validity)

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

**Steps**

1. Read the data leakage section of [Common pitfalls: data leakage](https://scikit-learn.org/stable/common_pitfalls.html).
2. Create `src/telcora/data/splits.py`. Write a function that takes identifiers, a seed and the fractions and returns one partition per identifier, using the Day 010 method.
3. Create `tests/test_day_026.py` with synthetic identifiers. Test that every identifier is assigned exactly once, that partitions do not overlap and that the sizes match the fractions.
4. Add a test that two calls with the same seed return the same assignment.
5. On your machine only, run the function on the real identifiers and compare the result with `data/interim/split_manifest.csv`. Compare assignments only. Do not load held-out outcomes.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Split module/tests.

<details>
<summary>References and suggested commit</summary>

- [Common pitfalls: data leakage](https://scikit-learn.org/stable/common_pitfalls.html)
- [Cross-validation iterators](https://scikit-learn.org/stable/modules/cross_validation.html)
- [pytest fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html)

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

**Steps**

1. Read [OneHotEncoder](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.OneHotEncoder.html), especially `handle_unknown` and `categories_`.
2. Create `notebooks/day-027-categorical-encoding.ipynb`. Build a synthetic training column with three categories and a validation column that contains an unseen one.
3. Predict the output columns. Fit the encoder on the training column and list the output names.
4. Transform the validation column once with `handle_unknown="error"` and once with `handle_unknown="ignore"`. Describe each result.
5. Assert that the training and validation outputs have the same column order and count, and that `categories_` is unchanged after transforming.
6. Repeat the fit on one real categorical column from the training rows. Restart the kernel and run all cells.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Encoding comparison and unknown-category example.

<details>
<summary>References and suggested commit</summary>

- [Encoding categorical features](https://scikit-learn.org/stable/modules/preprocessing.html#encoding-categorical-features)
- [OneHotEncoder](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.OneHotEncoder.html)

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

**Steps**

1. Read [Imputation of missing values](https://scikit-learn.org/stable/modules/impute.html), the section on univariate imputation.
2. Create `src/telcora/features/__init__.py` and `src/telcora/features/numeric.py`. Write a function that returns a pipeline of imputation followed by scaling. State the order in the docstring.
3. Take a synthetic column of four values with one missing. Calculate the imputed value and one standardized value by hand.
4. Create `tests/test_day_028.py` and assert both hand values.
5. Add a test that transforms an extreme validation value and asserts that the fitted statistics are unchanged.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Pipeline tests.

<details>
<summary>References and suggested commit</summary>

- [Imputation of missing values](https://scikit-learn.org/stable/modules/impute.html)
- [Standardization](https://scikit-learn.org/stable/modules/preprocessing.html#standardization-or-mean-removal-and-variance-scaling)
- [Pipelines and composite estimators](https://scikit-learn.org/stable/modules/compose.html)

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

**Steps**

1. Write the definition of one candidate feature. For each input field, write when its value is known.
2. Create `src/telcora/features/engineering.py` with a function that takes a DataFrame and returns the new column.
3. Create `tests/test_day_029.py` with synthetic inputs: a normal case, a missing input and a zero denominator. Decide and document the result of each.
4. Create `notebooks/day-029-feature-ablation.ipynb`. Score one simple model on the same training folds with and without the feature, using [cross_val_score](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.cross_val_score.html).
5. Record both lists of fold scores, their difference and the leakage review in `docs/experiments/day-029-feature-ablation.md`.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Feature module.

<details>
<summary>References and suggested commit</summary>

- [Common pitfalls: data leakage](https://scikit-learn.org/stable/common_pitfalls.html)
- [FunctionTransformer](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.FunctionTransformer.html)
- [cross_val_score](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.cross_val_score.html)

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

**Steps**

1. Read [Column Transformer with Mixed Types](https://scikit-learn.org/stable/auto_examples/compose/plot_column_transformer_mixed_types.html).
2. Create `src/telcora/pipelines/__init__.py` and `src/telcora/pipelines/churn.py`. List the numeric and categorical column names as constants.
3. Write a function that returns a ColumnTransformer with the Day 028 numeric branch and the Day 027 encoder as the categorical branch.
4. Create `tests/test_day_030.py` with a synthetic frame. Predict the output width, then assert the shape, feature names and order.
5. Add a test that fits on the training rows of one fold and transforms held-out rows with an unseen category. Assert the same output width.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Pipeline and tests.

<details>
<summary>References and suggested commit</summary>

- [ColumnTransformer for heterogeneous data](https://scikit-learn.org/stable/modules/compose.html#columntransformer-for-heterogeneous-data)
- [Pipeline: chaining estimators](https://scikit-learn.org/stable/modules/compose.html#pipeline-chaining-estimators)
- [Column Transformer with Mixed Types](https://scikit-learn.org/stable/auto_examples/compose/plot_column_transformer_mixed_types.html)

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

**Steps**

1. Review vectors and dot products in the first lectures of [MIT OpenCourseWare 18.06 Linear Algebra](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/).
2. On paper, choose a feature vector with two entries, matching weights and an intercept. Calculate the dot product, the vector norm and the linear score.
3. Create `exercises/day_031_linear_algebra.py`. Build the arrays, print their shapes and compare the results with your hand values within a stated tolerance.
4. Stack three customers into a 3 × 2 matrix. Predict the shape of the matrix–vector product, then assert it.
5. Create `tests/test_day_031.py`.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Worked vector and matrix examples.

<details>
<summary>References and suggested commit</summary>

- [MIT OpenCourseWare 18.06 Linear Algebra](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/)
- [numpy.dot](https://numpy.org/doc/stable/reference/generated/numpy.dot.html)
- [numpy.linalg.norm](https://numpy.org/doc/stable/reference/generated/numpy.linalg.norm.html)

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

**Steps**

1. Watch or read [3Blue1Brown: gradient descent](https://www.3blue1brown.com/lessons/gradient-descent).
2. Create `notebooks/day-032-gradient-descent.ipynb`. In a markdown cell, choose a quadratic loss of one parameter and derive its gradient.
3. Compute one update by hand from a chosen starting value and learning rate.
4. Run a loop of about 20 steps and record the parameter and the loss at each step. Assert that the first step equals your hand value and that the final loss is lower than the starting loss.
5. Rerun with a much larger learning rate. Describe what changes and explain the effect of the step size.
6. Restart the kernel and run all cells.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Notebook exercise.

<details>
<summary>References and suggested commit</summary>

- [3Blue1Brown: gradient descent](https://www.3blue1brown.com/lessons/gradient-descent)
- [Gradient descent](https://en.wikipedia.org/wiki/Gradient_descent)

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

**Steps**

1. Read [Logistic regression](https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression), including the regularization parameter.
2. Create `notebooks/day-033-logistic-regression.ipynb`. State the positive class and choose one validation metric before fitting.
3. Fit [DummyClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.dummy.DummyClassifier.html) on the training rows as the reference prediction. Score it on the validation rows.
4. Build a pipeline of the Day 030 transformer and logistic regression with a fixed seed. Fit it on the training rows only.
5. Take the linear score of one validation row, apply the sigmoid by hand and compare the result with the predicted probability.
6. Compare the model with the reference on the same metric. Record the run in `docs/experiments/day-033-logistic-baseline.md` using the fields in [docs/experiments/README.md](experiments/README.md). Leave the test partition untouched.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Baseline report.

<details>
<summary>References and suggested commit</summary>

- [Logistic regression](https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression)
- [LogisticRegression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html)
- [DummyClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.dummy.DummyClassifier.html)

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

**Steps**

1. Read [Tuning the decision threshold for class prediction](https://scikit-learn.org/stable/modules/classification_threshold.html).
2. Create `notebooks/day-034-thresholds.ipynb`. Write the metric, the hypothetical cost of each error type and about five thresholds before computing anything.
3. For each threshold, compute a confusion matrix from the validation probabilities with explicit labels. Label the rows, the columns and the positive class.
4. Check one matrix by counting a ten-row subset by hand.
5. Build the same table for the constant baseline.
6. Choose a provisional threshold. Record the trade-off in `docs/experiments/day-034-threshold-comparison.md`.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Validation threshold comparison.

<details>
<summary>References and suggested commit</summary>

- [Tuning the decision threshold for class prediction](https://scikit-learn.org/stable/modules/classification_threshold.html)
- [confusion_matrix](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html)
- [DummyClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.dummy.DummyClassifier.html)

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

**Steps**

1. Read [Common pitfalls in the interpretation of coefficients of linear models](https://scikit-learn.org/stable/auto_examples/inspection/plot_linear_model_coefficient_interpretation.html).
2. Create `notebooks/day-035-model-diagnosis.ipynb`. With the Day 034 threshold, label each validation row as a true positive, false positive, true negative or false negative.
3. Compare aggregate feature summaries of the false positives and the false negatives. Use counts and means only.
4. Pick one coefficient. State the scale of its feature after preprocessing, compute the odds ratio and write a one-sentence interpretation with its caveat.
5. Write `docs/experiments/day-035-model-diagnosis.md` with one failure pattern and one limitation, using aggregates only.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Error analysis.

<details>
<summary>References and suggested commit</summary>

- [Common pitfalls in the interpretation of coefficients of linear models](https://scikit-learn.org/stable/auto_examples/inspection/plot_linear_model_coefficient_interpretation.html)
- [Odds ratio](https://en.wikipedia.org/wiki/Odds_ratio)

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

**Steps**

1. Read [Nearest neighbors](https://scikit-learn.org/stable/modules/neighbors.html), the classification section.
2. Compute the Euclidean distance between two synthetic scaled points by hand.
3. Create `notebooks/day-036-knn.ipynb`. Write three neighbor counts and the distance metric before fitting.
4. Build a pipeline of the Day 030 transformer and the classifier. Reuse one fold object for every neighbor count so that scaling is refit inside each fold.
5. Build a table with the mean and spread of the validation score for each neighbor count.
6. Record the run in `docs/experiments/day-036-knn.md`.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Experiment record.

<details>
<summary>References and suggested commit</summary>

- [Nearest neighbors](https://scikit-learn.org/stable/modules/neighbors.html)
- [KNeighborsClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.neighbors.KNeighborsClassifier.html)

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

**Steps**

1. Read [Decision trees](https://scikit-learn.org/stable/modules/tree.html) and the impurity definitions in [Decision trees: mathematical formulation](https://scikit-learn.org/stable/modules/tree.html#mathematical-formulation).
2. Compute the Gini impurity of a synthetic node with six churned and four retained customers by hand.
3. Create `notebooks/day-037-decision-tree.ipynb`. Set the depth limit, split criterion and seed before fitting. Fit on the training rows.
4. Print the tree with [export_text](https://scikit-learn.org/stable/modules/generated/sklearn.tree.export_text.html). Trace one synthetic row through the splits by hand and compare with the prediction.
5. Compute the root impurity from the class counts and compare it with the value stored in the fitted tree.
6. Record the depth, leaf count and validation metric in `docs/experiments/day-037-decision-tree.md`.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Tree report.

<details>
<summary>References and suggested commit</summary>

- [Decision trees](https://scikit-learn.org/stable/modules/tree.html)
- [Decision trees: mathematical formulation](https://scikit-learn.org/stable/modules/tree.html#mathematical-formulation)
- [export_text](https://scikit-learn.org/stable/modules/generated/sklearn.tree.export_text.html)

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

**Steps**

1. Read [Validation curves](https://scikit-learn.org/stable/modules/learning_curve.html).
2. Create `notebooks/day-038-tree-overfitting.ipynb`. Write the depth range and the metric. Predict where the gap between the curves will grow.
3. Compute training and validation scores for each depth with the same partitions.
4. Plot both curves on one labeled figure. Save it to `reports/figures/day-038-tree-depth.png`.
5. Mark the depth where the validation score stops improving while the training score keeps rising. Record the evidence in `docs/experiments/day-038-tree-overfitting.md`.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Training and validation curves.

<details>
<summary>References and suggested commit</summary>

- [Validation curves](https://scikit-learn.org/stable/modules/learning_curve.html)
- [validation_curve](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.validation_curve.html)
- [Underfitting vs. overfitting](https://scikit-learn.org/stable/auto_examples/model_selection/plot_underfitting_overfitting.html)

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

**Steps**

1. Read [Support vector machines](https://scikit-learn.org/stable/modules/svm.html) through the section on scores and probabilities.
2. Create `notebooks/day-039-linear-svm.ipynb`. Build a pipeline of the Day 030 transformer and [LinearSVC](https://scikit-learn.org/stable/modules/generated/sklearn.svm.LinearSVC.html) with a seed. Fit it on the training rows.
3. Create one synthetic row and compute its decision score. State which side of the boundary it falls on from the sign, then compare with the prediction.
4. Report the validation metric. State whether the metric uses class predictions or decision scores.
5. Write whether this project needs probabilities and what calibration would require. Record the run in `docs/experiments/day-039-linear-svm.md`.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Experiment record.

<details>
<summary>References and suggested commit</summary>

- [Support vector machines](https://scikit-learn.org/stable/modules/svm.html)
- [LinearSVC](https://scikit-learn.org/stable/modules/generated/sklearn.svm.LinearSVC.html)
- [Probability calibration](https://scikit-learn.org/stable/modules/calibration.html)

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

**Steps**

1. Read [RBF SVM parameters](https://scikit-learn.org/stable/auto_examples/svm/plot_rbf_parameters.html).
2. Create `notebooks/day-040-svm-kernels.ipynb`. Write the grid of kernels, C and gamma values. Calculate the total number of fits before running.
3. Run the search with the pipeline as the estimator so that scaling is fit inside each fold. Use the same folds as Day 036.
4. Record the mean score, spread and fit time of each configuration.
5. Compare the best RBF configuration with the linear model on score and runtime. Record the run in `docs/experiments/day-040-svm-kernels.md`.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Experiment record.

<details>
<summary>References and suggested commit</summary>

- [SVM kernel functions](https://scikit-learn.org/stable/modules/svm.html#kernel-functions)
- [RBF SVM parameters](https://scikit-learn.org/stable/auto_examples/svm/plot_rbf_parameters.html)
- [GridSearchCV](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GridSearchCV.html)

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

**Steps**

1. Read [Random forests and other randomized tree ensembles](https://scikit-learn.org/stable/modules/ensemble.html#random-forests-and-other-randomized-tree-ensembles).
2. Create `notebooks/day-041-random-forest.ipynb`. Write the tree count, depth limit, seed and time budget before fitting.
3. Build a pipeline of the Day 030 transformer and the forest. Fit it on the training rows and measure the wall-clock time.
4. Score it on the validation rows with the same metric as the Day 037 tree.
5. Record both scores, the runtime and the seed in `docs/experiments/day-041-random-forest.md`.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Experiment report.

<details>
<summary>References and suggested commit</summary>

- [Random forests and other randomized tree ensembles](https://scikit-learn.org/stable/modules/ensemble.html#random-forests-and-other-randomized-tree-ensembles)
- [RandomForestClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html)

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

**Steps**

1. Read [Permutation importance with multicollinear or correlated features](https://scikit-learn.org/stable/auto_examples/inspection/plot_permutation_importance_multicollinear.html).
2. Create `notebooks/day-042-forest-diagnostics.ipynb`. Define the slices and a minimum slice size before computing.
3. For each slice, compute the validation error count, denominator and error rate. Plot a calibration curve for each slice that is large enough.
4. Compute permutation importance on the validation rows with repeats and a seed. Report the mean and standard deviation.
5. Find two correlated predictors and describe how their importance is shared.
6. Record the diagnostics in `docs/experiments/day-042-forest-diagnostics.md`. Flag sparse slices and use no causal wording.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Validation diagnostics.

<details>
<summary>References and suggested commit</summary>

- [Permutation feature importance](https://scikit-learn.org/stable/modules/permutation_importance.html)
- [Permutation importance with multicollinear or correlated features](https://scikit-learn.org/stable/auto_examples/inspection/plot_permutation_importance_multicollinear.html)
- [Calibration curves](https://scikit-learn.org/stable/modules/calibration.html#calibration-curves)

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

**Steps**

1. Read [Introduction to boosted trees](https://xgboost.readthedocs.io/en/stable/tutorials/model.html).
2. Add XGBoost with `uv add xgboost`. Check the platform notes in [XGBoost installation guide](https://xgboost.readthedocs.io/en/stable/install.html).
3. Create `notebooks/day-043-xgboost.ipynb`. Record the XGBoost version, Python version and platform in the first cell.
4. Write the tree count, depth, learning rate and seed before training.
5. Build a pipeline of the Day 030 transformer and the classifier from [Using the scikit-learn estimator interface](https://xgboost.readthedocs.io/en/stable/python/sklearn_estimator.html). Fit it on the training rows.
6. Compare the validation score with the Day 033 baseline on the same metric. Record the run in `docs/experiments/day-043-xgboost.md`.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Experiment report.

<details>
<summary>References and suggested commit</summary>

- [Introduction to boosted trees](https://xgboost.readthedocs.io/en/stable/tutorials/model.html)
- [Using the scikit-learn estimator interface](https://xgboost.readthedocs.io/en/stable/python/sklearn_estimator.html)
- [XGBoost installation guide](https://xgboost.readthedocs.io/en/stable/install.html)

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

**Steps**

1. Read [Notes on parameter tuning](https://xgboost.readthedocs.io/en/stable/tutorials/param_tuning.html), the sections on overfitting and imbalanced data.
2. Create `notebooks/day-044-xgboost-validation.ipynb`. Write the candidate values for regularization, class weighting and learning rate. Calculate the fit budget.
3. Evaluate each candidate on the fixed folds from Day 036 with the pipeline as the estimator.
4. Build a table: configuration, mean score, spread, fit time and status. Include failed runs.
5. Compare two candidates that differ only in learning rate and explain the effect of shrinkage. Save the table in `docs/experiments/day-044-xgboost-validation.md`.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Comparison table.

<details>
<summary>References and suggested commit</summary>

- [XGBoost parameters](https://xgboost.readthedocs.io/en/stable/parameter.html)
- [Notes on parameter tuning](https://xgboost.readthedocs.io/en/stable/tutorials/param_tuning.html)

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

**Steps**

1. Read [LightGBM features](https://lightgbm.readthedocs.io/en/stable/Features.html), the section on leaf-wise tree growth.
2. Add LightGBM with `uv add lightgbm`. Check the platform notes in [LightGBM installation guide](https://lightgbm.readthedocs.io/en/stable/Installation-Guide.html).
3. Create `notebooks/day-045-lightgbm.ipynb`. Record the LightGBM version and platform in the first cell.
4. Write the leaf count, minimum leaf size, tree count and seed before training.
5. Fit the pipeline on the training rows. Compute the training and validation scores with the same metric.
6. Compare the gap between the two scores and read [LightGBM parameters tuning](https://lightgbm.readthedocs.io/en/stable/Parameters-Tuning.html) on overfitting. Record the run in `docs/experiments/day-045-lightgbm.md`.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Experiment report.

<details>
<summary>References and suggested commit</summary>

- [LightGBM features](https://lightgbm.readthedocs.io/en/stable/Features.html)
- [LightGBM Python quick start](https://lightgbm.readthedocs.io/en/stable/Python-Intro.html)
- [LightGBM parameters tuning](https://lightgbm.readthedocs.io/en/stable/Parameters-Tuning.html)
- [LightGBM installation guide](https://lightgbm.readthedocs.io/en/stable/Installation-Guide.html)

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

**Steps**

1. Read [Statistical comparison of models using grid search](https://scikit-learn.org/stable/auto_examples/model_selection/plot_grid_search_stats.html), the section on comparing two models.
2. Create `notebooks/day-046-boosting-comparison.ipynb`. Define one fold object with a fixed seed, one metric and the four pipelines.
3. Run [cross_validate](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.cross_validate.html) for each pipeline with the same folds. Keep the per-fold scores and fit times.
4. For each candidate, compute the per-fold difference from the linear baseline, then the mean and standard deviation of the differences.
5. Write `reports/day-046-model-comparison.md`. Every number must come from this run. Record the run date and the Git commit.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Model comparison report.

<details>
<summary>References and suggested commit</summary>

- [Statistical comparison of models using grid search](https://scikit-learn.org/stable/auto_examples/model_selection/plot_grid_search_stats.html)
- [cross_validate](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.cross_validate.html)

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

**Steps**

1. Before opening the Day 046 table, write the selection criteria and their priority in `reports/day-047-model-selection.md`.
2. Read [Multiple comparisons problem](https://en.wikipedia.org/wiki/Multiple_comparisons_problem). Apply the criteria to the table.
3. Freeze a shortlist of at most two candidates. Give a one-line reason for each exclusion.
4. Save the shortlisted configurations to `configs/day-047-shortlist.toml`.
5. Add a paragraph on selection bias: how many candidates were compared and why the best validation score is optimistic. Confirm that no test row was read.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Model comparison report and experiment configuration.

<details>
<summary>References and suggested commit</summary>

- [Model selection and evaluation](https://scikit-learn.org/stable/model_selection.html)
- [Multiple comparisons problem](https://en.wikipedia.org/wiki/Multiple_comparisons_problem)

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

**Steps**

1. Read [Classification metrics](https://scikit-learn.org/stable/modules/model_evaluation.html#classification-metrics), the section on precision, recall and F-measures.
2. On paper, write eight synthetic labels and scores, a threshold and the positive label. Derive the confusion counts, accuracy, precision, recall and F1.
3. Create `src/telcora/evaluation/__init__.py` and `src/telcora/evaluation/metrics.py`. Write functions for the confusion counts and the four metrics. Make the positive label an explicit argument.
4. Decide what each metric returns when its denominator is zero. Document the policy in the docstring.
5. Create `tests/test_day_048.py`. Test the hand values, the zero-denominator case and agreement with the scikit-learn functions on the fixture.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Metric module/tests.

<details>
<summary>References and suggested commit</summary>

- [Classification metrics](https://scikit-learn.org/stable/modules/model_evaluation.html#classification-metrics)
- [precision_recall_fscore_support](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_recall_fscore_support.html)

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

**Steps**

1. Read [Precision-Recall](https://scikit-learn.org/stable/auto_examples/model_selection/plot_precision_recall.html).
2. Create `notebooks/day-049-pr-and-roc.ipynb`. Get the positive-class scores of one shortlisted model on the validation rows.
3. Compute both curves. State the positive prevalence, the PR summary method from [average_precision_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html) and the ROC-AUC definition.
4. Pick one threshold on the curves. Compute its confusion matrix with the Day 048 module and check that the precision, recall and false positive rate match the curve points.
5. Label both figures, show the prevalence as the baseline of the PR figure and save them under `reports/figures/`.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Figures/report.

<details>
<summary>References and suggested commit</summary>

- [Precision-Recall](https://scikit-learn.org/stable/auto_examples/model_selection/plot_precision_recall.html)
- [Multiclass Receiver Operating Characteristic (ROC)](https://scikit-learn.org/stable/auto_examples/model_selection/plot_roc.html)
- [average_precision_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html)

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

**Steps**

1. Read [Cross-validation: evaluating estimator performance](https://scikit-learn.org/stable/modules/cross_validation.html), the section on cross-validation iterators.
2. Create `configs/cross_validation.toml` with the fold type, fold count, shuffle setting, seed and metric. Justify the fold type from the Day 010 data card.
3. Create `notebooks/day-050-cross-validation.ipynb`. Read the configuration with `tomllib` and build the folds.
4. Run cross-validation with the full pipeline as the estimator. Explain in a markdown cell why this refits the preprocessing inside each fold.
5. Report each fold score, the mean and the standard deviation. Run it again and assert identical scores.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Experiment config.

<details>
<summary>References and suggested commit</summary>

- [Cross-validation: evaluating estimator performance](https://scikit-learn.org/stable/modules/cross_validation.html)
- [StratifiedKFold](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedKFold.html)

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

**Steps**

1. Read [Probability calibration](https://scikit-learn.org/stable/modules/calibration.html).
2. Compute the Brier score of three synthetic predictions by hand.
3. Create `notebooks/day-051-calibration.ipynb`. Fit the uncalibrated pipeline on the training rows. Fit sigmoid and isotonic candidates with [CalibratedClassifierCV](https://scikit-learn.org/stable/modules/generated/sklearn.calibration.CalibratedClassifierCV.html) on training folds only.
4. Compute the Brier score of all three models on the validation rows.
5. Plot the reliability curves with fixed bins. Print the row count of each bin and mark the bins with little evidence.
6. Write `docs/experiments/day-051-calibration.md`.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Calibration report.

<details>
<summary>References and suggested commit</summary>

- [Probability calibration](https://scikit-learn.org/stable/modules/calibration.html)
- [CalibratedClassifierCV](https://scikit-learn.org/stable/modules/generated/sklearn.calibration.CalibratedClassifierCV.html)
- [brier_score_loss](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.brier_score_loss.html)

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

**Steps**

1. Read [Post-tuning the decision threshold for cost-sensitive learning](https://scikit-learn.org/stable/auto_examples/model_selection/plot_cost_sensitive_learning.html).
2. Create `notebooks/day-052-cost-sensitive-threshold.ipynb`. Define a hypothetical cost in rupiah for a false positive and a false negative. Label both as hypothetical.
3. For a grid of thresholds, count both error types on the validation rows and compute the total cost. Check one row of the table by hand.
4. Repeat for three cost ratios. Record the preferred threshold for each.
5. Write the table to `docs/experiments/day-052-cost-sensitivity.md`.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Cost sensitivity table.

<details>
<summary>References and suggested commit</summary>

- [Post-tuning the decision threshold for cost-sensitive learning](https://scikit-learn.org/stable/auto_examples/model_selection/plot_cost_sensitive_learning.html)
- [Tuning the decision threshold for class prediction](https://scikit-learn.org/stable/modules/classification_threshold.html)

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

**Steps**

1. Define the eligible subgroups and the minimum cell size before computing.
2. Create `notebooks/day-053-error-subgroups.ipynb`. For each subgroup, compute the false positive and false negative counts, the denominators, the rates and an interval with the Day 022 method.
3. Suppress every cell below the minimum size.
4. Write `reports/day-053-error-subgroup-analysis.md` with aggregates only. List the limits: sample sizes, multiple comparisons and the attributes this dataset lacks.
5. Reread the report for raw rows and for claims without a computed value.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Fairness/error report.

<details>
<summary>References and suggested commit</summary>

- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [Binomial proportion confidence interval](https://en.wikipedia.org/wiki/Binomial_proportion_confidence_interval)
- [Fairlearn assessment guide, for study only](https://fairlearn.org/main/user_guide/assessment/index.html)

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

**Steps**

1. Read [Nested versus non-nested cross-validation](https://scikit-learn.org/stable/auto_examples/model_selection/plot_nested_cross_validation_iris.html).
2. On paper, draw the outer folds and the inner folds of one outer fold.
3. Write `docs/experiments/day-054-nested-selection-protocol.md`: outer folds, inner folds, seeds and where preprocessing, tuning and threshold selection are fit.
4. Trace one outer fold. List which rows each step may read. If you run it, assert that the outer evaluation rows never appear in an inner fit.
5. State at the top of the record whether the protocol was planned or executed.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Protocol report.

<details>
<summary>References and suggested commit</summary>

- [Nested versus non-nested cross-validation](https://scikit-learn.org/stable/auto_examples/model_selection/plot_nested_cross_validation_iris.html)
- [Cross-validation: evaluating estimator performance](https://scikit-learn.org/stable/modules/cross_validation.html)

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

**Steps**

1. Read [Model persistence](https://scikit-learn.org/stable/model_persistence.html), the sections on security and version compatibility.
2. Fit the selected pipeline on the agreed development rows. Save it under `models/`, which Git ignores, and compute its SHA-256.
3. Create `docs/experiments/day-055-evaluation-freeze.md` with the Git commit, data hash, manifest hash, artifact hash, library versions, class order, metric definitions and threshold.
4. Add the test access procedure, the uncertainty method with its seed and an empty reporting template.
5. Recompute the hashes and compare them with the record. Check that no notebook has scored test rows. Commit the freeze record before Day 056 if a commit is authorized.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Signed-off local plan.

<details>
<summary>References and suggested commit</summary>

- [Model persistence](https://scikit-learn.org/stable/model_persistence.html)
- [Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html)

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

**Steps**

1. Recompute the artifact and data hashes and compare them with the Day 055 record. Stop if they differ.
2. Create `notebooks/day-056-final-evaluation.ipynb`. Load the frozen pipeline and the test partition. Score the test partition once.
3. Fill the reporting template: accuracy, precision, recall, F1, ROC-AUC, the PR summary and a labeled confusion matrix at the frozen threshold.
4. Add the calibration curve, the intervals, the test sample size and the class counts.
5. Write `reports/day-056-final-evaluation.md` with provenance and limitations. Do not rerun with changed settings. Later experiments go in separate records.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Final evaluation report.

<details>
<summary>References and suggested commit</summary>

- [Metrics and scoring](https://scikit-learn.org/stable/modules/model_evaluation.html)
- [Bootstrapping](https://en.wikipedia.org/wiki/Bootstrapping_(statistics))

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

**Steps**

1. Read [Tuning the hyper-parameters of an estimator](https://scikit-learn.org/stable/modules/grid_search.html), the section on randomized parameter optimization.
2. Create `configs/day-057-search.toml` with the estimator, parameter ranges, distributions, iteration count, folds, seed and metric.
3. Calculate the fit budget from the iteration count and the folds. Estimate the time from the Day 046 fit times.
4. State in the file which rows the search may read. The Day 056 result stays attributed to the frozen model.
5. Create `tests/test_day_057.py` that loads the file and asserts the stated fit budget.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Search configuration.

<details>
<summary>References and suggested commit</summary>

- [Tuning the hyper-parameters of an estimator](https://scikit-learn.org/stable/modules/grid_search.html)
- [RandomizedSearchCV](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.RandomizedSearchCV.html)
- [scipy.stats.loguniform](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.loguniform.html)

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

**Steps**

1. Read [Successive halving](https://scikit-learn.org/stable/modules/grid_search.html#searching-for-optimal-parameters-with-successive-halving) and the first page of [Optuna tutorial](https://optuna.readthedocs.io/en/stable/tutorial/index.html). Choose one method. Add Optuna with `uv add optuna` only if you choose it.
2. Create `notebooks/day-058-tuning.ipynb`. Write the method and the stopping rule before running.
3. Run the search from the Day 057 configuration. Use training folds and validation scores only.
4. Log each trial: seed, parameters, score, duration and final state.
5. Record the run in `docs/experiments/day-058-tuning.md`, including failed trials and total compute.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Experiment record.

<details>
<summary>References and suggested commit</summary>

- [Optuna tutorial](https://optuna.readthedocs.io/en/stable/tutorial/index.html)
- [Successive halving](https://scikit-learn.org/stable/modules/grid_search.html#searching-for-optimal-parameters-with-successive-halving)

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

**Steps**

1. Read [Tuning the decision threshold for class prediction](https://scikit-learn.org/stable/modules/classification_threshold.html).
2. Create `notebooks/day-059-threshold-optimization.ipynb`. Define a hypothetical utility function and one operational constraint.
3. Compute the utility at each threshold from the validation predictions of the new candidate. Check one value by hand.
4. Select the best threshold that meets the constraint.
5. Record the frozen threshold in `docs/experiments/day-059-threshold-optimization.md`. Note that the Day 056 result belongs to the earlier model.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Threshold analysis.

<details>
<summary>References and suggested commit</summary>

- [Tuning the decision threshold for class prediction](https://scikit-learn.org/stable/modules/classification_threshold.html)
- [TunedThresholdClassifierCV](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TunedThresholdClassifierCV.html)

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

**Steps**

1. Write the perturbations before running: for example three alternative split seeds and small noise on one feature.
2. Create `notebooks/day-060-robustness.ipynb`. Compute the reference score, then repeat the evaluation under each condition.
3. Build a table: condition, score and change from the reference.
4. Report the spread. Keep the conditions where the model performed worse.
5. Record the comparison and its limiting assumptions in `docs/experiments/day-060-robustness.md`.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Robustness comparison.

<details>
<summary>References and suggested commit</summary>

- [RepeatedStratifiedKFold](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.RepeatedStratifiedKFold.html)
- [Cross-validation: evaluating estimator performance](https://scikit-learn.org/stable/modules/cross_validation.html)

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

**Steps**

1. List every run in the Day 058 log by final state. Reconcile the count with the Day 057 budget.
2. Compare the best tuned configuration with the baseline on the predeclared metric. Report the mean difference and the variation across folds.
3. Decide whether the gain exceeds the fold variation and write the reasoning.
4. Write `reports/day-061-tuning-review.md` with the chosen configuration, total compute and selection uncertainty. Save the configuration to `configs/day-061-selected.toml`.
5. Confirm that no test row has been read since Day 056.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Tuning results and selected configuration.

<details>
<summary>References and suggested commit</summary>

- [Model selection and evaluation](https://scikit-learn.org/stable/model_selection.html)
- [Multiple comparisons problem](https://en.wikipedia.org/wiki/Multiple_comparisons_problem)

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

**Steps**

1. Read the overview of [Clustering](https://scikit-learn.org/stable/modules/clustering.html).
2. Create `exercises/day_062_clustering_foundations.py`. Define four synthetic points with a monthly charge in rupiah and a tenure in months.
3. Compute one distance by hand, then all pairwise distances in code.
4. Standardize both features and recompute. Print the nearest neighbor of each point before and after.
5. Explain in a comment why the grouping changed and why a cluster describes the data without labeling a customer.
6. Create `tests/test_day_062.py`.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Synthetic clustering exercise.

<details>
<summary>References and suggested commit</summary>

- [Clustering](https://scikit-learn.org/stable/modules/clustering.html)
- [pairwise_distances](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise_distances.html)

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

**Steps**

1. Read [K-means](https://scikit-learn.org/stable/modules/clustering.html#k-means).
2. Create `notebooks/day-063-kmeans.ipynb`. Write the cluster count, its rationale and the seed. Fit the scaler on training features only.
3. Fit K-means on the scaled training features. Print the centroids and the inertia.
4. Scale one synthetic point with the fitted scaler. Compute its distance to each centroid by hand and compare the nearest centroid with the prediction.
5. Record the run in `docs/experiments/day-063-kmeans.md`.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Experiment.

<details>
<summary>References and suggested commit</summary>

- [K-means](https://scikit-learn.org/stable/modules/clustering.html#k-means)
- [KMeans](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.KMeans.html)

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

**Steps**

1. Read [Selecting the number of clusters with silhouette analysis](https://scikit-learn.org/stable/auto_examples/cluster/plot_kmeans_silhouette_analysis.html).
2. Create `notebooks/day-064-cluster-counts.ipynb`. Write a small range of cluster counts and three seeds.
3. Compute the inertia and silhouette score for each count and seed.
4. Plot both against the cluster count. Check whether the preferred count is the same for every seed.
5. Write `reports/day-064-cluster-count.md` with the choice, its justification and any ambiguity.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Cluster report.

<details>
<summary>References and suggested commit</summary>

- [Selecting the number of clusters with silhouette analysis](https://scikit-learn.org/stable/auto_examples/cluster/plot_kmeans_silhouette_analysis.html)
- [Clustering performance evaluation](https://scikit-learn.org/stable/modules/clustering.html#clustering-performance-evaluation)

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

**Steps**

1. Create `notebooks/day-065-segment-profiles.ipynb`. Assign the training rows to clusters and count each cluster.
2. Aggregate the feature values of each cluster in original units.
3. Convert the scaled centroids back to original units with the fitted scaler from [StandardScaler](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html). Check one value by hand.
4. Suppress clusters below a minimum size.
5. Write the table to `reports/day-065-segment-profiles.md` and save one figure under `reports/figures/`.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Aggregate table/figure.

<details>
<summary>References and suggested commit</summary>

- [StandardScaler](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html)
- [Group by: split-apply-combine](https://pandas.pydata.org/docs/user_guide/groupby.html)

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

**Steps**

1. Read [adjusted_rand_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.adjusted_rand_score.html).
2. Create `notebooks/day-066-segment-limitations.ipynb`. Fit K-means with five seeds and compute the score from [adjusted_rand_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.adjusted_rand_score.html) for each pair of fits.
3. Assign a held-out development sample with the fitted scaler and the fitted centroids. Assert that neither was refit.
4. Count the rows whose cluster changes across seeds.
5. Write `reports/day-066-cluster-evaluation.md` with the plots and the limits of treating segments as persistent identities.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Cluster evaluation report and plots.

<details>
<summary>References and suggested commit</summary>

- [adjusted_rand_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.adjusted_rand_score.html)
- [Clustering performance evaluation](https://scikit-learn.org/stable/modules/clustering.html#clustering-performance-evaluation)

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

**Steps**

1. Read the chapter of [Interpretable Machine Learning](https://christophm.github.io/interpretable-ml-book/) that separates global from local methods.
2. Create `exercises/day_067_explainability_foundations.py`. Fit a small classifier on seeded synthetic data with two correlated features.
3. Pick one row and a reference row. Score both.
4. Change one input at a time from the reference value to the row's value. Print each score change.
5. Compare the sum of the changes with the total difference. Comment on correlated features and on why the effect is not causal.
6. Create `tests/test_day_067.py`.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Synthetic classifier explanation.

<details>
<summary>References and suggested commit</summary>

- [Interpretable Machine Learning](https://christophm.github.io/interpretable-ml-book/)
- [Partial dependence and individual conditional expectation plots](https://scikit-learn.org/stable/modules/partial_dependence.html)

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

**Steps**

1. Read [Permutation feature importance](https://scikit-learn.org/stable/modules/permutation_importance.html).
2. Create `notebooks/day-068-permutation-importance.ipynb`. Choose the metric and compute the unpermuted validation score.
3. Shuffle one feature yourself with a seeded generator and compute the score drop.
4. Run [permutation_importance](https://scikit-learn.org/stable/modules/generated/sklearn.inspection.permutation_importance.html) with repeats and a seed. Build a table of the mean and standard deviation per feature.
5. Compare your manual drop with the function's result for that feature.
6. Write `reports/day-068-permutation-importance.md`, including how correlated inputs affect the ranking.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Importance report.

<details>
<summary>References and suggested commit</summary>

- [Permutation feature importance](https://scikit-learn.org/stable/modules/permutation_importance.html)
- [permutation_importance](https://scikit-learn.org/stable/modules/generated/sklearn.inspection.permutation_importance.html)
- [Permutation importance with multicollinear or correlated features](https://scikit-learn.org/stable/auto_examples/inspection/plot_permutation_importance_multicollinear.html)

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

**Steps**

1. Read [An introduction to explainable AI with Shapley values](https://shap.readthedocs.io/en/latest/example_notebooks/overviews/An%20introduction%20to%20explainable%20AI%20with%20Shapley%20values.html).
2. Add SHAP with `uv add shap`. Check that an explainer supports the selected model type.
3. Create `notebooks/day-069-shap.ipynb`. Declare the explainer, the output scale and the background sample with its size and seed.
4. Compute the contributions for one synthetic example.
5. Assert that the base value plus the contributions equals the model output on the declared scale within a stated tolerance.
6. Record the configuration and result in `docs/experiments/day-069-shap.md`.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Explainer configuration and results.

<details>
<summary>References and suggested commit</summary>

- [An introduction to explainable AI with Shapley values](https://shap.readthedocs.io/en/latest/example_notebooks/overviews/An%20introduction%20to%20explainable%20AI%20with%20Shapley%20values.html)
- [shap.Explainer](https://shap.readthedocs.io/en/latest/generated/shap.Explainer.html)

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

**Steps**

1. Create `notebooks/day-070-local-explanations.ipynb`. Build one synthetic customer row. Compute its prediction and the reference prediction.
2. Build a table of features sorted by absolute contribution, with the sign of each.
3. Draw the plot from [SHAP waterfall plot](https://shap.readthedocs.io/en/latest/example_notebooks/api_examples/plots/waterfall.html) and save it under `reports/figures/`.
4. Assert that the contributions reconcile with the prediction.
5. Check that no cell output shows a real customer row before saving the notebook.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Explanation examples.

<details>
<summary>References and suggested commit</summary>

- [SHAP waterfall plot](https://shap.readthedocs.io/en/latest/example_notebooks/api_examples/plots/waterfall.html)
- [Interpretable Machine Learning](https://christophm.github.io/interpretable-ml-book/)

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

**Steps**

1. Put the Day 068 ranking and the mean absolute SHAP ranking side by side for the same model version.
2. List the features whose ranks disagree. Check whether they are correlated.
3. Write `reports/day-071-explainability-review.md`. Each conclusion cites its figure.
4. Separate measured associations from proposed interventions. Mark every intervention as untested.
5. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Explainability report and figures.

<details>
<summary>References and suggested commit</summary>

- [Interpretable Machine Learning](https://christophm.github.io/interpretable-ml-book/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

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

**Steps**

1. Add PyTorch with `uv add torch`. Read [PyTorch tutorial: tensors](https://docs.pytorch.org/tutorials/beginner/basics/tensorqs_tutorial.html).
2. Create `notebooks/day-072-pytorch-tensors.ipynb`. Set the seed. Create a synthetic tensor with an explicit shape and dtype.
3. Predict the shape of a matrix product. Compute one entry by hand and compare.
4. Read [PyTorch tutorial: automatic differentiation](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html). Define a small scalar function, derive its derivative by hand and compare it with the automatic gradient.
5. Restart the kernel and run all cells.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Notebook.

<details>
<summary>References and suggested commit</summary>

- [PyTorch tutorial: tensors](https://docs.pytorch.org/tutorials/beginner/basics/tensorqs_tutorial.html)
- [PyTorch tutorial: automatic differentiation](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html)
- [PyTorch reproducibility notes](https://docs.pytorch.org/docs/stable/notes/randomness.html)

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

**Steps**

1. Read [PyTorch tutorial: build the neural network](https://docs.pytorch.org/tutorials/beginner/basics/buildmodel_tutorial.html).
2. Write the architecture: input width, hidden units, activation and output shape. Count the trainable parameters by hand.
3. Create `src/telcora/models/__init__.py` and `src/telcora/models/network.py` with the module.
4. Create `tests/test_day_073.py`. Assert the output shape for a synthetic batch and the parameter count from your hand calculation.
5. Create `notebooks/day-073-network.ipynb`. Train on seeded synthetic data and evaluate on a separate validation sample.
6. Record the run in `docs/experiments/day-073-network.md`.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Model code/report.

<details>
<summary>References and suggested commit</summary>

- [PyTorch tutorial: build the neural network](https://docs.pytorch.org/tutorials/beginner/basics/buildmodel_tutorial.html)
- [torch.nn.Linear](https://docs.pytorch.org/docs/stable/generated/torch.nn.Linear.html)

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

**Steps**

1. Read [PyTorch tutorial: optimizing model parameters](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html).
2. Create `src/telcora/models/training.py`. Write a training function with a gradient reset, a backward pass and an optimizer update. Write a separate evaluation function that uses evaluation mode.
3. Make the batch size, epoch limit, checkpoint policy and stopping rule explicit arguments.
4. Create `tests/test_day_074.py`. Test that one update changes the parameters and lowers the loss on a tiny synthetic batch. Test that the same seed gives the same loss.
5. Run the training twice. Log the losses and seeds and note any difference between the runs.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Training module/tests.

<details>
<summary>References and suggested commit</summary>

- [PyTorch tutorial: optimizing model parameters](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html)
- [PyTorch tutorial: save and load the model](https://docs.pytorch.org/tutorials/beginner/basics/saveloadrun_tutorial.html)
- [PyTorch reproducibility notes](https://docs.pytorch.org/docs/stable/notes/randomness.html)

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

**Steps**

1. Read [torch.nn.Dropout](https://docs.pytorch.org/docs/stable/generated/torch.nn.Dropout.html).
2. Choose exactly one change: dropout or weight decay. Write what stays fixed: split, seed, epochs and metric.
3. Create `notebooks/day-075-regularization.ipynb`. Train with and without the change using the Day 074 functions.
4. Compute the gap between the training and validation scores for both runs.
5. Record the comparison and any adverse effect in `docs/experiments/day-075-regularization.md`.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Experiment report.

<details>
<summary>References and suggested commit</summary>

- [torch.nn.Dropout](https://docs.pytorch.org/docs/stable/generated/torch.nn.Dropout.html)
- [torch.optim.AdamW](https://docs.pytorch.org/docs/stable/generated/torch.optim.AdamW.html)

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

**Steps**

1. Read [The Rust Book: what is ownership?](https://doc.rust-lang.org/book/ch04-01-what-is-ownership.html).
2. On paper, draw which binding owns a `String` before and after a move and where the value is dropped.
3. Create `api/examples/day_076_ownership.rs` with small functions for a move, a clone, a shared borrow and a mutable borrow.
4. Read [The Rust Book: references and borrowing](https://doc.rust-lang.org/book/ch04-02-references-and-borrowing.html). Write a conflicting borrow and read the compiler error. Keep the failing lines only as a comment with the error code and your explanation.
5. Read [The Rust Book: validating references with lifetimes](https://doc.rust-lang.org/book/ch10-03-lifetime-syntax.html). Add one function that needs an explicit lifetime.
6. Run `cargo run --manifest-path api/Cargo.toml --example day_076_ownership`.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Compilable ownership and borrowing examples.

<details>
<summary>References and suggested commit</summary>

- [The Rust Book: what is ownership?](https://doc.rust-lang.org/book/ch04-01-what-is-ownership.html)
- [The Rust Book: references and borrowing](https://doc.rust-lang.org/book/ch04-02-references-and-borrowing.html)
- [The Rust Book: validating references with lifetimes](https://doc.rust-lang.org/book/ch10-03-lifetime-syntax.html)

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

**Steps**

1. Read [The Rust Book: structs](https://doc.rust-lang.org/book/ch05-00-structs.html) and [The Rust Book: enums and pattern matching](https://doc.rust-lang.org/book/ch06-00-enums.html).
2. Create `api/tests/day_077_types_errors.rs`. Define a struct for a subscription and an enum for its plan. Use `Option` for a charge that may be absent.
3. Read [The Rust Book: recoverable errors with Result](https://doc.rust-lang.org/book/ch09-02-recoverable-errors-with-result.html). Write a pure function that returns a `Result` with your own error enum.
4. Add tests for one success and one error. Handle both variants with `match`.
5. Read [The Rust Book: traits](https://doc.rust-lang.org/book/ch10-02-traits.html). Note in a comment where a trait or a generic parameter would help.
6. Run `cargo test --manifest-path api/Cargo.toml --test day_077_types_errors`.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Rust types and tests for both Result variants.

<details>
<summary>References and suggested commit</summary>

- [The Rust Book: structs](https://doc.rust-lang.org/book/ch05-00-structs.html)
- [The Rust Book: enums and pattern matching](https://doc.rust-lang.org/book/ch06-00-enums.html)
- [The Rust Book: recoverable errors with Result](https://doc.rust-lang.org/book/ch09-02-recoverable-errors-with-result.html)
- [The Rust Book: traits](https://doc.rust-lang.org/book/ch10-02-traits.html)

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

**Steps**

1. Read the first chapters of [Tokio tutorial](https://tokio.rs/tokio/tutorial), up to spawning.
2. Check the current stable axum and Tokio versions. Add both to `api/Cargo.toml` with `cargo add` and record the versions.
3. Create `api/src/lib.rs` with a function that builds the router with `GET /health` and minimal shared state. Keep `api/src/main.rs` thin: bind a local address and serve.
4. Trace one request through the async calls in a comment.
5. Create `api/tests/health.rs`. Start the service on an ephemeral port, request the health route and assert the status and body. Update `api/tests/startup.rs`, because the binary no longer exits on its own.
6. Add graceful shutdown following [axum graceful shutdown example](https://github.com/tokio-rs/axum/tree/main/examples/graceful-shutdown). Verify that the service exits cleanly on an interrupt.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Health handler and integration test.

<details>
<summary>References and suggested commit</summary>

- [axum documentation](https://docs.rs/axum/latest/axum/)
- [Tokio tutorial](https://tokio.rs/tokio/tutorial)
- [axum graceful shutdown example](https://github.com/tokio-rs/axum/tree/main/examples/graceful-shutdown)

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

**Steps**

1. Read [SQLx CLI](https://github.com/launchbadge/sqlx/blob/main/sqlx-cli/README.md), the section on migrations.
2. Start a local PostgreSQL database. Put the connection string in `api/.env`, which Git ignores. Put only a placeholder in `api/.env.example`.
3. Add SQLx to `api/Cargo.toml`. Create a versioned migration under `api/migrations/` with the SQLx CLI.
4. Apply the migration to an empty database. Implement one query with bind parameters in a repository module under `api/src/`.
5. Add a test under `api/tests/` that uses a synthetic record. Drop the database, create it again and repeat the setup.
6. Run `git status` and confirm that no credential file is listed.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · SQL migration, repository operation and test.

<details>
<summary>References and suggested commit</summary>

- [SQLx documentation](https://docs.rs/sqlx/latest/sqlx/)
- [SQLx CLI](https://github.com/launchbadge/sqlx/blob/main/sqlx-cli/README.md)
- [PostgreSQL tutorial](https://www.postgresql.org/docs/current/tutorial.html)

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

**Steps**

1. Read [REST API target plan](architecture/api-plan.md) and [axum extractors](https://docs.rs/axum/latest/axum/extract/index.html).
2. Define the request type for the planned churn prediction route under `api/src/`, with allowed ranges for each field. Define one error envelope type.
3. Implement the validation. Invalid input returns a stable client error. A valid request returns a clear "model not available" response, never a prediction.
4. Create `api/tests/validation.rs`. Test the health response and valid, missing and invalid inputs.
5. Assert that no error body contains internal details such as type names, paths or stack traces.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Request and error types and contract tests.

<details>
<summary>References and suggested commit</summary>

- [HTTP response status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status)
- [axum extractors](https://docs.rs/axum/latest/axum/extract/index.html)
- [validator crate](https://docs.rs/validator/latest/validator/)
- [REST API target plan](architecture/api-plan.md)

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

**Steps**

1. Read [Training–inference contract](architecture/inference-contract.md) and [ONNX concepts](https://onnx.ai/onnx/intro/concepts.html).
2. Create `docs/experiments/day-081-onnx-compatibility.md` with a table: pipeline step, converter, support status, operators and opset.
3. Check each step against [sklearn-onnx supported converters](https://onnx.ai/sklearn-onnx/supported.html). If any step is unsupported, stop, document the alternatives and do not export.
4. For a supported pipeline, add the converter and runtime packages with `uv add`. Write `scripts/export_onnx.py` that exports to `models/`, which Git ignores.
5. Record the artifact SHA-256, input schema, class order and the outputs of the Python pipeline and ONNX Runtime on synthetic rows.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Compatibility record and artifact contract if supported.

<details>
<summary>References and suggested commit</summary>

- [sklearn-onnx supported converters](https://onnx.ai/sklearn-onnx/supported.html)
- [sklearn-onnx: convert a pipeline](https://onnx.ai/sklearn-onnx/pipeline.html)
- [ONNX concepts](https://onnx.ai/onnx/intro/concepts.html)
- [ONNX Runtime: get started with Python](https://onnxruntime.ai/docs/get-started/with-python.html)
- [Training–inference contract](architecture/inference-contract.md)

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

**Steps**

1. Read the setup pages of [ort documentation](https://ort.pyke.io/). Check that a stable release supports your platform and record the versions.
2. Add `ort` to `api/Cargo.toml`.
3. Create `api/tests/onnx_runtime.rs`. Load the reviewed artifact from a path given by an environment variable. Skip with a clear message when the variable is unset.
4. Build a fixed synthetic input tensor with the dtype and dimensions from the Day 081 record.
5. Compare the output shape, class order and probability with the recorded ONNX fixture within a stated tolerance.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Runtime fixture and output comparison.

<details>
<summary>References and suggested commit</summary>

- [ort documentation](https://ort.pyke.io/)
- [ort API reference](https://docs.rs/ort/latest/ort/)
- [ONNX Runtime compatibility](https://onnxruntime.ai/docs/reference/compatibility.html)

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

**Steps**

1. Reread the Day 081 and Day 082 evidence. Stop if either is incomplete.
2. Load the model session once at startup and keep it in the shared state.
3. In the Day 080 handler, validate the input, map the fields to a tensor in the contract's feature order and run inference as bounded blocking work with [tokio::task::spawn_blocking](https://docs.rs/tokio/latest/tokio/task/fn.spawn_blocking.html).
4. Add tests under `api/tests/` for a synthetic valid request and for a runtime failure that returns a safe error.
5. Keep the route behind a configuration flag that is off by default until the Day 084 parity check passes.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Validated handler and integration tests after prerequisite checks.

<details>
<summary>References and suggested commit</summary>

- [tokio::task::spawn_blocking](https://docs.rs/tokio/latest/tokio/task/fn.spawn_blocking.html)
- [axum State extractor](https://docs.rs/axum/latest/axum/extract/struct.State.html)
- [Training–inference contract](architecture/inference-contract.md)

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

**Steps**

1. Read the parity gate in [Training–inference contract](architecture/inference-contract.md).
2. Create `tests/fixtures/parity_cases.json` with synthetic cases: typical values, boundaries, missing inputs and unknown categories.
3. Write the absolute and relative tolerances and their justification in `docs/experiments/day-084-parity.md`.
4. Create `tests/test_day_084.py` that compares the Python pipeline with ONNX Runtime on the fixture and writes the expected outputs for the Rust test.
5. Create `api/tests/parity.rs` that compares the Rust outputs with the expected outputs under the same tolerance. Check the class order and labels.
6. Record the maximum and mean probability error. If any required case disagrees, leave serving disabled.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Cross-runtime parity test results.

<details>
<summary>References and suggested commit</summary>

- [numpy.testing.assert_allclose](https://numpy.org/doc/stable/reference/generated/numpy.testing.assert_allclose.html)
- [ONNX Runtime: get started with Python](https://onnxruntime.ai/docs/get-started/with-python.html)
- [Training–inference contract](architecture/inference-contract.md)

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

**Steps**

1. Read the crate overview in [utoipa documentation](https://docs.rs/utoipa/latest/utoipa/).
2. Add `utoipa` to `api/Cargo.toml`. Derive the schema on the request, response and error types. Annotate implemented handlers only.
3. Generate the OpenAPI document and save it to `docs/architecture/openapi.json`.
4. Add a test that compares the documented paths, required fields and statuses with the route tests.
5. Check that every example is synthetic. Decide whether the interactive documentation is served and keep it local.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Reviewed OpenAPI document.

<details>
<summary>References and suggested commit</summary>

- [utoipa documentation](https://docs.rs/utoipa/latest/utoipa/)
- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html)
- [utoipa-swagger-ui](https://docs.rs/utoipa-swagger-ui/latest/utoipa_swagger_ui/)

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

**Steps**

1. Read [Next.js installation](https://nextjs.org/docs/app/getting-started/installation).
2. Create the app in `dashboard/` with TypeScript and the App Router, following [Next.js installation](https://nextjs.org/docs/app/getting-started/installation). Remove `dashboard/.gitkeep`.
3. Read [Next.js server and client components](https://nextjs.org/docs/app/getting-started/server-and-client-components). Write in `dashboard/README.md` which parts run on the server and which in the browser.
4. Build the shell: a header, a main landmark and a labeled placeholder form for the prediction flow.
5. Run the production build inside `dashboard/`.
6. Move through the page with the keyboard only at a narrow and a wide width. Note the focus order.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Typed shell and a build and keyboard check.

<details>
<summary>References and suggested commit</summary>

- [Next.js installation](https://nextjs.org/docs/app/getting-started/installation)
- [Next.js server and client components](https://nextjs.org/docs/app/getting-started/server-and-client-components)
- [WCAG quick reference](https://www.w3.org/WAI/WCAG22/quickref/)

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

**Steps**

1. Read [Next.js environment variables](https://nextjs.org/docs/app/guides/environment-variables), especially which variables reach the browser.
2. Set up Tailwind following [Tailwind CSS with Next.js](https://tailwindcss.com/docs/installation/framework-guides/nextjs) if it was not selected on Day 086.
3. Move the layout parts into typed components under `dashboard/components/`.
4. Keep the API address in a server-only variable. Put only a placeholder in `dashboard/.env.example`.
5. Run the build. Search the generated client assets for every secret name and value. Check the layout at a narrow and a wide width.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Dashboard app.

<details>
<summary>References and suggested commit</summary>

- [Tailwind CSS with Next.js](https://tailwindcss.com/docs/installation/framework-guides/nextjs)
- [Next.js environment variables](https://nextjs.org/docs/app/guides/environment-variables)
- [Next.js layouts and pages](https://nextjs.org/docs/app/getting-started/layouts-and-pages)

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

**Steps**

1. Read [W3C forms tutorial](https://www.w3.org/WAI/tutorials/forms/), the pages on labels and notifications.
2. From the Day 085 OpenAPI document, list each request field with its type, unit, required flag and allowed range.
3. Build the form under `dashboard/`. Give every control a label with its unit and mark the required fields.
4. Validate in the browser with the same rules as the contract. Link each error message to its control.
5. Add a component test runner and record the choice. Test a valid synthetic example, a missing value and the boundary cases.
6. Submit the form with the keyboard only.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · UI and component checks.

<details>
<summary>References and suggested commit</summary>

- [W3C forms tutorial](https://www.w3.org/WAI/tutorials/forms/)
- [Next.js forms](https://nextjs.org/docs/app/guides/forms)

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

**Steps**

1. Read [Using the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch).
2. Create `dashboard/lib/api-client.ts` with request and response types that match the OpenAPI document.
3. Model the interface state as a union: idle, pending, success, validation error and network error.
4. Test each state with mocks that are labeled as synthetic.
5. Test recovery after an error. Test that a slow early response cannot replace a newer result, using [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController).
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Dashboard integration layer.

<details>
<summary>References and suggested commit</summary>

- [Using the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch)
- [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController)
- [Next.js error handling](https://nextjs.org/docs/app/getting-started/error-handling)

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

**Steps**

1. List the response fields that the API actually returns.
2. Build the empty, loading and populated views of the result panel under `dashboard/`.
3. Label the probability with its definition, the threshold, the units and the model version when the API returns it.
4. Test that a missing field is shown as unavailable and never as zero.
5. Give every chart a text alternative, following [W3C tutorial: complex images](https://www.w3.org/WAI/tutorials/images/complex/).
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Dashboard views.

<details>
<summary>References and suggested commit</summary>

- [W3C tutorial: complex images](https://www.w3.org/WAI/tutorials/images/complex/)
- [ARIA live regions](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Guides/Live_regions)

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

**Steps**

1. Confirm that the Day 084 parity check passed. Read [Cross-Origin Resource Sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS).
2. Allow only the local frontend origin in the API configuration. Bind the API to a local address.
3. Start both services. Submit a synthetic request through the form and compare the displayed result with the raw API response.
4. Submit a request that the API rejects. Stop the API and submit again. Note what the interface shows in each case.
5. Record the evidence in `docs/experiments/day-091-integration.md`.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Integration evidence.

<details>
<summary>References and suggested commit</summary>

- [Cross-Origin Resource Sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS)
- [tower-http CORS middleware](https://docs.rs/tower-http/latest/tower_http/cors/index.html)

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

**Steps**

1. Read [Docker multi-stage builds](https://docs.docker.com/build/building/multi-stage/).
2. Create `api/Dockerfile` and `dashboard/Dockerfile`, each with a build stage and a minimal runtime stage.
3. Add a `.dockerignore` for each that excludes environment files, data, models and build output, following [Docker build context and .dockerignore](https://docs.docker.com/build/concepts/context/).
4. Build both images locally.
5. Run each container with its configuration passed at runtime. Check the health route and the dashboard page.
6. Inspect the image layers and file list. Confirm that no environment file, dataset or credential is present.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Dockerfiles.

<details>
<summary>References and suggested commit</summary>

- [Docker: get started](https://docs.docker.com/get-started/)
- [Docker multi-stage builds](https://docs.docker.com/build/building/multi-stage/)
- [Docker build context and .dockerignore](https://docs.docker.com/build/concepts/context/)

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

**Steps**

1. Read [Security hardening for GitHub Actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions), the sections on permissions and third-party actions.
2. Open `.github/workflows/ci.yml`. Set the minimum workflow permissions. Pin each action to a full commit SHA and pin the tool versions.
3. Key each dependency cache to its lockfile.
4. Limit uploaded artifacts to approved outputs.
5. Push the branch only with authorization. Verify a clean run and verify that a failing check stops the dependent steps.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Workflow updates.

<details>
<summary>References and suggested commit</summary>

- [Security hardening for GitHub Actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)
- [Dependabot](https://docs.github.com/en/code-security/dependabot)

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

**Steps**

1. Read [MLflow Tracking](https://mlflow.org/docs/latest/ml/tracking/).
2. Add MLflow with `uv add mlflow`. Point the tracking location at the local `mlruns/` directory, which Git ignores. Do not configure a remote server.
3. Create `scripts/track_experiment.py`. Tag the run with the data hash, the Git commit and the model version.
4. Log one run with its parameters, seed, metrics and reviewed artifacts.
5. Retrieve the run by ID and assert the logged values. Inspect `mlruns/` for raw rows and credentials.
6. Record the run ID in `docs/experiments/day-094-tracking.md`.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Experiment records.

<details>
<summary>References and suggested commit</summary>

- [MLflow Tracking](https://mlflow.org/docs/latest/ml/tracking/)
- [MLflow Tracking quickstart](https://mlflow.org/docs/latest/ml/tracking/quickstart/)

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

**Steps**

1. Read [scipy.stats.ks_2samp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ks_2samp.html).
2. Write the drift statistic, its threshold and the minimum sample size before coding.
3. Create `src/telcora/evaluation/drift.py` with a schema check and the statistic.
4. Create `tests/test_day_095.py` with a seeded synthetic reference. Test that an unchanged sample does not trigger and that a shifted feature, a shifted score and a changed schema do.
5. Document the response to a trigger and the limits of the simulation in `docs/experiments/day-095-drift-simulation.md`. State that this is a simulation.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Drift simulation tests and trigger definitions.

<details>
<summary>References and suggested commit</summary>

- [scipy.stats.ks_2samp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ks_2samp.html)
- [Evidently documentation, for study only](https://docs.evidentlyai.com/)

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

**Steps**

1. Define the synthetic inputs and the expected outputs of the full flow under `tests/fixtures/`.
2. Choose how to drive the interface and record the choice. Add one command that starts the API and the dashboard locally.
3. Test the valid case from the form through the API to the reviewed inference path.
4. Test an invalid input and an unavailable API. Assert the safe responses.
5. Confirm that the tests read only fixtures and leave no state behind.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Integration test suite.

<details>
<summary>References and suggested commit</summary>

- [pytest fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html)
- [Playwright, one option for driving the interface](https://playwright.dev/docs/intro)
- [Training–inference contract](architecture/inference-contract.md)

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

**Steps**

1. Read [OWASP API Security Top 10 (2023)](https://owasp.org/API-Security/editions/2023/en/0x11-t10/).
2. Create `docs/architecture/security-review.md`. For each implemented route, list its trust boundary, sensitive fields and intended access.
3. Review authentication, authorization, request limits, dependencies, logs and data retention. Record each finding with a severity.
4. Check the dependencies for advisories and record the tool and its version.
5. Fix each finding you can and test the correction.
6. State that deployment stays blocked while a high-risk finding is open. List the areas you did not review.
7. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Security checklist/evidence.

<details>
<summary>References and suggested commit</summary>

- [OWASP API Security Top 10 (2023)](https://owasp.org/API-Security/editions/2023/en/0x11-t10/)
- [OWASP Application Security Verification Standard](https://owasp.org/www-project-application-security-verification-standard/)
- [Security policy](../SECURITY.md)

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

**Steps**

1. Create `docs/architecture/deployment-readiness.md` with the runtime requirements, configuration variables, capacity assumptions and cost estimates with their sources and dates.
2. Create `compose.yaml` for a local rehearsal, following [Docker Compose](https://docs.docker.com/compose/).
3. Rehearse the startup, health checks, shutdown and a rollback to the previous image. Record the commands and results.
4. Record the readiness decision and the open blockers.
5. Do not create paid resources or a public endpoint.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Readiness decision.

<details>
<summary>References and suggested commit</summary>

- [Docker Compose](https://docs.docker.com/compose/)
- [The Twelve-Factor App: config](https://12factor.net/config)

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

**Steps**

1. Read the four documentation types in [Diátaxis](https://diataxis.fr/).
2. Clone the repository into a temporary directory. Follow the README setup step by step and fix each step that fails.
3. Run every documented command. Check that every internal link resolves.
4. Write `docs/model-card.md` following [Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993) and update the data card. Each number cites its report.
5. List the limitations and deferred features in the README. Reconcile the progress line in `docs/roadmap.md`.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Release documentation.

<details>
<summary>References and suggested commit</summary>

- [Diátaxis](https://diataxis.fr/)
- [Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993)
- [Datasheets for Datasets](https://arxiv.org/abs/1803.09010)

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

**Steps**

1. Run `make check` and the dashboard build and tests on a clean checkout.
2. Choose the version following [Semantic Versioning](https://semver.org/). Update `CHANGELOG.md` following [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
3. Go through the [phase gates](../ROADMAP.md#phase-gates). Mark each as passed or failed with a link to its evidence.
4. Draft the release notes, including unresolved work.
5. Record the release decision. Tag or publish only after the gates pass and you have given explicit authorization.
6. Run `make check`. Check off each verified task and update the day status.

**Deliverable** · Release candidate.

<details>
<summary>References and suggested commit</summary>

- [Semantic Versioning](https://semver.org/)
- [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
- [About releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)

`feat: day-100 final release`

</details>
