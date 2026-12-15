# TelcoMind Rust backend

## Current scope

Day 001 contains a dependency-free Rust binary, a startup integration test, Cargo
metadata/lockfile, formatting/lint configuration, and this plan. The executable prints
a scope message and exits. There is no listener, endpoint, database connection,
authentication, inference session, or model artifact.

Run from the monorepo root:

```bash
make api-build
make api-run
make api-test
make api-lint
make api-format
```

All commands use `--manifest-path api/Cargo.toml`. `Cargo.lock` is committed for this
application; `target/` is ignored. Stable Rust is selected by `../rust-toolchain.toml`.
Record the exact `rustc --version` with experiments and releases because `stable`
tracks updates. Do not add Axum, Tokio, SQLx, or ort until their scheduled work.

## Target layered architecture (future, not scaffolded)

```text
api/
├── Cargo.toml, Cargo.lock, .env.example, README.md
├── migrations/                  # SQLx migrations when storage is introduced
├── tests/                       # Current startup test; future integration tests
├── src/
│   ├── main.rs                  # Current minimal entrypoint
│   ├── lib.rs                   # Add when a reusable router/library exists
│   ├── config/, database/
│   ├── routes/, handlers/, services/, repositories/
│   ├── models/, dto/, middleware/, errors/
│   └── inference/, utils/
└── Dockerfile                   # Add during containerization
```

Routes → handlers → services → repositories/inference → PostgreSQL/model.
Use domain errors internally, map them to safe HTTP responses at the boundary, and
avoid leaking SQL, input records, stack traces, or secrets. Keep DTOs separate from
storage models when real requirements justify both.

## Planned dependency introduction

| Phase | Candidate dependencies, subject to version/security/platform checks |
| --- | --- |
| Day 078 | Axum, Tokio, Tower, tower-http, Serde, serde_json, tracing, tracing-subscriber |
| Day 079–080 | SQLx, UUID, Chrono, dotenvy, validator, thiserror; anyhow at application boundary if needed |
| Day 082 | ort and matching ONNX Runtime only after compatibility review |
| Day 085 | utoipa and Swagger UI integration |
| Post-MVP security milestone | Argon2, jsonwebtoken with documented token lifecycle |

Never add every candidate simply because it appears here. Prefer stable compatible
versions and verify Apple Silicon plus Linux support at installation time. On
2026-12-15, the public latest ort documentation showed `2.0.0-rc.15`, a release
candidate. This is not a stable-version approval. Day 082 must resolve a supported
stable combination or record a blocker/alternative before implementation.

Read the [endpoint plan](../docs/architecture/api-plan.md),
[inference contract](../docs/architecture/inference-contract.md), and
[architecture decision](../docs/architecture/adr-0001-python-training-rust-serving.md).
