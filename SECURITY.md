# Security policy

## Current support

TelcoMind is an educational pre-release project. Only the latest development state
is reviewed; no production support or response-time SLA is promised. Day 001 has
no HTTP listener, credentials, database, model loading, or external deployment.

## Reporting

Do not publish exploit details, access tokens, customer data, or private files in a
public issue. After GitHub publication, use the repository Security tab's private
vulnerability-reporting option **if it has been enabled and is available**. Its
availability has not been verified on Day 001. Otherwise open a minimal issue asking
for a private reporting channel, without sensitive details, and wait for one before
sending them. No personal email or other unverified contact is provided here.

A useful private report identifies affected versions/commits, synthetic reproduction,
impact, and mitigations. Use a local environment you control; do not test third-party
systems. If a credential is exposed, revoke/rotate it with the provider immediately;
removing it in a later commit does not remove it from history.

## Development requirements

Never commit `.env`, Kaggle tokens, private keys, raw/processed customer data, local
DBs, or fitted model binaries. Review staged diffs and artifact provenance. Do not
load untrusted pickle/joblib/ONNX files. Bound inference input sizes and resources,
validate schemas, redact logs, and test errors before introducing network endpoints.
Use least-privilege CI permissions and do not expose secrets to untrusted pull-request
code. Local smoke tests do not establish that a service is secure for public use.
