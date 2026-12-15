# Training–inference contract (design only)

## Artifact boundary

Prefer one ONNX graph containing the fitted preprocessing and estimator. Export only
from the training-fitted pipeline. A serving bundle must identify: model ID/version,
training-code commit, input schema version, feature order, dtypes, category vocabulary
and unknown handling, missing-value policy, output shapes, positive-class mapping,
threshold, calibration state, exporter version, opset, runtime version, provider,
training-data fingerprint, and SHA-256 of artifacts. Never bundle raw customer rows.
No actual model or bundle is created on Day 001.

If a transform cannot be exported, document its deterministic behavior and frozen
parameters, evaluate alternatives, and approve the contract before a Rust duplicate
is implemented. Never relearn scalers, imputers, bins, encoders, or feature selectors
in Rust. Input validation is not a substitute for trained preprocessing.

## Parity gate planned for Days 081–084

1. Use small synthetic fixtures spanning normal, boundary, missing, unseen-category,
   reordered-input, and invalid-input cases. Never publish private fixture records.
2. Compare the original Python pipeline with Python ONNX Runtime first.
3. Compare Python ONNX Runtime with Rust ort using the same artifact/provider.
4. Compare output shape, class order, finite probabilities, and feature semantics.
5. Proposed starting tolerance for float32 CPU probabilities: `atol=1e-6`,
   `rtol=1e-5`, using `abs(a-b) <= atol + rtol*abs(b)`. These are acceptance targets,
   not measured achievements. Adjust only with evidence and a documented review.
6. Require matching labels away from the decision boundary. For scores within the
   documented numerical tolerance of the threshold, specify an explicit boundary
   policy and test it rather than silently hiding mismatches.
7. Reject NaN/Infinity, mismatched schemas, corrupted hashes, and untrusted models.
8. Record max/mean probability error, fixture coverage, runtime/platform versions,
   inference timings if measured, and discrepancies. Do not widen tolerance merely
   to make a broken conversion pass.

## Compatibility gate

Review [sklearn-onnx supported converters](https://onnx.ai/sklearn-onnx/supported.html)
and the exact transforms, opset, XGBoost/LightGBM converter requirements, PyTorch
export path, and calibration wrappers. Check Apple Silicon CPU and Linux targets.
[ort documentation](https://docs.rs/ort/latest/ort/) showed `2.0.0-rc.15` at review on
2026-12-15. Do not treat that as stable. Record a supported stable selection or an
ADR blocker when Day 082 arrives. No pre-release override is assumed authorized.

For unsupported combinations, apply [ADR 0001](adr-0001-python-training-rust-serving.md)
before building serving code. “The model trains” does not mean “the model exports,”
and “the model exports” does not mean “the predictions agree.”
