# ADR 0001: Python training and Rust serving

- Date: 2026-12-15
- Status: Accepted architecture direction; implementation phased by the roadmap

## Context

The author wants to learn ML engineering, Rust backend engineering, and Next.js.
Python's training ecosystem and Rust's typed, memory-safe service ecosystem have
different responsibilities. The revised requirement replaces the earlier primary
FastAPI backend; it does not request two parallel production backends.

## Decision

Train/evaluate/export in Python. Use a layered Rust REST application for request
validation, application logic, PostgreSQL, inference, security, and observability.
Prefer exporting fitted preprocessing plus estimator into one ONNX graph. Gate
serving on a documented supported-operator/version matrix and Python/Rust parity.
Build only a minimal Cargo binary on Day 001 with no third-party crates.

## Consequences

Cross-language schema, category ordering, precision, thresholds, and error behavior
need explicit contracts. Export support varies by estimator/transform/operator and
cannot be assumed. A stable ort release and compatible runtime must be verified
when selected; a release-candidate latest page is not evidence of stable availability.

## Alternatives if export is unsupported (not pre-approved implementations)

1. Select a compatible baseline that meets measured MVP requirements.
2. Keep the incompatible model as an offline research result, without serving it.
3. Propose a private Python inference worker behind the Rust API, with a documented
   protocol, operational tradeoffs, and explicit approval before implementation.
4. Propose a well-tested custom converter only if its maintenance cost is justified.

Choose and document an alternative before implementing it. Do not silently change
the backend language, refit transformations in Rust, or call pickle loading from an
untrusted request.
