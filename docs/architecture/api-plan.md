# REST API target plan

**Every endpoint below is planned and unimplemented on Day 001.** No public listener
or API response examples should be interpreted as an existing service. JSON schemas
and OpenAPI definitions will be designed alongside real behavior.

| Area | Method | Path | Initial scope |
| --- | --- | --- | --- |
| Health | GET | `/health` | MVP liveness; no sensitive version/config data |
| Authentication | POST | `/api/v1/auth/register` | Post-MVP security milestone |
| Authentication | POST | `/api/v1/auth/login` | Post-MVP security milestone |
| Authentication | POST | `/api/v1/auth/logout` | Post-MVP; requires revocation semantics |
| Authentication | POST | `/api/v1/auth/refresh` | Post-MVP; rotation/reuse detection design |
| Customer | GET | `/api/v1/customers` | Extension; pagination and authorization |
| Customer | GET | `/api/v1/customers/{id}` | Extension; object-level authorization |
| Customer | POST | `/api/v1/customers` | Extension; validated create |
| Customer | PUT | `/api/v1/customers/{id}` | Extension; replacement semantics |
| Customer | DELETE | `/api/v1/customers/{id}` | Extension; deletion/audit policy |
| Prediction | POST | `/api/v1/predictions/churn` | Core MVP single prediction |
| Prediction | POST | `/api/v1/predictions/batch` | Extension; bounded workloads |
| Prediction | GET | `/api/v1/predictions/history` | Minimal local MVP persistence if time permits |
| Segmentation | POST | `/api/v1/segments/predict` | Extension after export compatibility review |
| Segmentation | GET | `/api/v1/segments` | Extension |
| Analytics | GET | `/api/v1/analytics/overview` | Extension; aggregate-only |
| Analytics | GET | `/api/v1/analytics/churn` | Extension |
| Analytics | GET | `/api/v1/analytics/customers` | Extension |
| Models | GET | `/api/v1/models` | Extension; reviewed model metadata |
| Models | GET | `/api/v1/models/{id}` | Extension; no unsafe artifact loading |
| Models | GET | `/api/v1/models/{id}/metrics` | Extension; measured metrics and provenance |

## Common planned rules

Use typed DTOs, JSON validation, bounded request sizes, explicit status codes,
correlation IDs, structured/redacted logs, and a safe error envelope. Use UUIDs where
appropriate, UTC timestamps with documented timezone conventions, parameterized
SQLx queries, migrations, transactions for related writes, and pagination limits.
Inference work must not block Tokio workers without a deliberate bounded execution
strategy. CORS is not authentication; permit only configured frontend origins.

Authentication design must include Argon2 password hashing, JWT algorithm/issuer/
audience/expiry validation, secret rotation, refresh-token storage/revocation,
authorization on each resource, and abuse prevention. Add dependencies only when
that milestone is requested. Local unauthenticated demos are not approved for
public production access. Utoipa/OpenAPI and Swagger UI are planned for Day 085;
restrict interactive documentation appropriately before any real deployment.
