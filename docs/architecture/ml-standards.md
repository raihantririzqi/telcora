# Machine learning standards

These are requirements for future work, not completed experiment claims.

## Reproducibility and partitioning

Record Python/Rust/library/runtime versions, code commit, configuration, seeds,
input hashes, split membership, hardware, and measured nondeterminism. Lockfiles
reduce dependency drift but do not guarantee bitwise equality across platforms.
Reserve an untouched test set on Day 010 **before decision-driving EDA**. Create a
training/validation split then; stratify only when justified by the actual sample.
Use group/temporal splits if repeated customers or time dependence are discovered.
Keep identifiers out of predictors. Metadata/schema checks before splitting must
be deterministic and must not inform tuned modeling decisions.

## Leakage prevention and feature engineering

Fit imputers, scalers, encoders, bins, feature selection, resampling, and learned
transformations on training rows only, and refit them within each training fold.
Use scikit-learn Pipeline/ColumnTransformer when introduced. Apply fitted transforms
to validation/test without fit. Remove post-outcome or unavailable-at-decision-time
features. Train-only feature ideas must have provenance and ablation tests. Do not
inspect held-out labels or tune thresholds on the test set.

## Baselines, selection, and imbalance

Establish a naive baseline (e.g. DummyClassifier) before interpreting a learned
model. Start with interpretable logistic regression; compare all candidates on the
same splits and metric definitions. Report stratified cross-validation variability
when appropriate. Class weights/thresholds/resampling are candidates, not automatic
improvements; fit samplers inside training folds, never before splitting. Tune
hyperparameters against cross-validation or the designated validation data within
bounded budgets. Use nested CV or clearly disclose selection bias when reporting
CV results after repeated tuning.

## Metrics and numerical definitions

The positive class is churn; validate label encoding explicitly.

| Metric | Definition / interpretation |
| --- | --- |
| Accuracy | (TP+TN)/(TP+TN+FP+FN); can hide minority-class errors |
| Precision | TP/(TP+FP); fraction of flagged customers who churn |
| Recall | TP/(TP+FN); fraction of churners found |
| F1 | 2PR/(P+R), with explicit zero-denominator policy |
| ROC-AUC | Ranking across thresholds; report class balance/context |
| PR-AUC | Precision–recall area; label whether average precision or trapezoidal area is used |
| Confusion matrix | Counts TP/FP/TN/FN at a stated threshold and class order |
| Probability calibration | Reliability curve plus Brier score/log loss where appropriate |

Manual example, **synthetic, not an experiment**: TP=8, FP=2, FN=4, TN=6 gives
accuracy=14/20=0.70, precision=8/10=0.80, recall=8/12≈0.667, F1=16/22≈0.727.
Probabilities and class labels are different outputs. A calibrated probability of
0.7 means roughly 70% positive frequency among comparable scored examples under
the calibration population, not certainty about a specific individual.

Choose a primary metric and threshold policy before model selection. Validate
calibration using training-fold/validation predictions, not held-out test fitting.
Report uncertainty, split sizes, class balance, thresholds, and error slices rather
than a single flattering score. Freeze model, transformations, and threshold before
the final test evaluation. Subsequent changes require a new evaluation protocol.

## Interpretation, business use, and limitations

Use coefficient, permutation, and SHAP explanations with their assumptions. Neither
feature importance nor correlation identifies causation. Retention recommendations
are hypotheses for human review and controlled evaluation, not proven interventions.
Review demographic proxies and subgroup errors; the dataset may not support fair,
current, real-world deployment claims. Sample representativeness and missing temporal
information limit conclusions. Never use internal company data or publish raw rows.

## Versioning, tracking, and promotion

Introduce structured experiment reports first, then MLflow and DVC when scheduled.
Track runs with data/code/config/model/schema fingerprints; do not upload secrets or
customer records. Assign model versions to immutable reviewed artifacts and retain
rollback candidates. Run Python→ONNX→Rust parity before serving promotion. A model
that cannot export remains an offline candidate until an alternative is approved.

References: [scikit-learn common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html),
[model evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html),
[calibration](https://scikit-learn.org/stable/modules/calibration.html).
