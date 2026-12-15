# Architecture and boundaries

## Implemented on Day 001

A Python importable-package skeleton and a Rust binary with one meaningful process
integration test. Documentation and CI are configuration, not a deployed system.
`dashboard/` and the ML subdirectories are reservations with `.gitkeep` files.

## Intended components

| Component | Responsibility | Must not do |
| --- | --- | --- |
| Python package | Ingestion, validation, training-only EDA, feature fitting, training, evaluation, export | Retrain on a request; expose the primary REST API |
| Rust application | HTTP boundary, validation, business rules, persistence, authentication/authorization, inference, tracing, errors, OpenAPI | Refit preprocessing; assume exporter compatibility |
| Next.js dashboard | Typed requests and understandable results/errors | Embed credentials or independently implement feature engineering |
| PostgreSQL | Versioned prediction history and future customer records | Become a hidden source of training leakage |
| Artifact bundle | Fitted transform/model graph, schema, versions, hashes, class mapping, threshold | Contain uncontrolled code or customer data |

Rust is the single primary backend. Keep layers small: routes → handlers → services
→ repositories/inference → database/model. Add modules when exercised by behavior.
No abstract factory, plugin framework, distributed training, or microservice fleet
is required for this educational MVP.

## MVP and scope budget

By Day 100, aim for one validated single-customer churn flow: Python training →
compatible ONNX bundle → Rust prediction endpoint → Next.js form/result → local
container demonstration. Deployment is a separately reviewed gate, not a guarantee.
Segmentation and XAI are learning artifacts first. Full customer CRUD, registration,
token refresh/revocation, batch serving, segment APIs, and an analytics suite may
continue afterward. Authentication is a prerequisite to exposing protected real
records; absent that review, bind demonstrations locally and use synthetic requests.

## Data and model boundaries

Reserve a test partition before decision-driving EDA. Record only aggregate results
in public reports. Never ship raw customer identifiers. Store Python fit artifacts
locally; only reviewed model bundles cross into Rust. `data/` and `models/` are
ignored while DVC/MLflow are introduced later with explicit storage configuration.
No paid service or external infrastructure is provisioned on Day 001.

## Operational gates

Local tests and remote CI have separate statuses. ONNX parity must pass before a
model becomes serving-eligible. API error, resource-limit, and privacy tests precede
deployment. Record measured outcomes; do not invent accuracy, latency, uptime, or
retention benefits. See [ML standards](ml-standards.md) and [inference contract](inference-contract.md).
