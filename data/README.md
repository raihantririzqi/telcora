# Dataset policy and acquisition plan

**Day 001: documentation only. Do not download or commit the dataset.**

## Source and attribution

- Dataset: **Telco Customer Churn**.
- Kaggle publisher/handle: **BlastChar / `blastchar`**.
- Identifier: `blastchar/telco-customer-churn`.
- Canonical listing: https://www.kaggle.com/datasets/blastchar/telco-customer-churn.
- Expected context: IBM sample customer-churn data redistributed through Kaggle;
  verify original attribution against the source description at acquisition.
- Publisher identity is not proof of ownership of all underlying rights.
- Expected CSV name: `WA_Fn-UseC_-Telco-Customer-Churn.csv`; verify the downloaded
  filename and schema rather than assuming they have remained unchanged.

## Licensing and limitations

The exact current dataset license could not be verified from the accessible Kaggle
listing during Day 001. Do not infer a permissive license from availability, another
project's README, or this repository's MIT license. Before Day 009 acquisition,
record the exact license/terms, retrieval date, dataset version, attribution text,
file hash, and permitted uses in a provenance document. If terms are unclear, pause
acquisition/reuse and resolve them with the publisher; do not redistribute data.

The MIT license applies to TelcoMind's original source code, not this dataset or
third-party artifacts. Treat derived models separately. Sample data may not represent
current customers, a specific operator, geography, or deployment period. There is
no established intervention effect, temporal generalization, or causal identification.
No confidential employer/customer dataset may be substituted.

## Future manual download (Day 009 or later)

1. Open the canonical Kaggle page and authenticate in your own browser if required.
2. Read and record the data license and original-provider notices.
3. Download the dataset archive using Kaggle's download control.
4. Extract the CSV into `data/raw/`; keep that source copy unchanged.
5. Record version, acquisition date, SHA-256, schema, and observed dimensions locally.
6. Verify `git status --ignored data/` before committing documentation.

## Future CLI download (not executed on Day 001)

Install the CLI in an isolated tool environment, then authenticate in your terminal
using Kaggle's supported login flow. Never paste a token into issues, notebooks,
commits, terminal transcripts shared publicly, or chat.

```bash
uv tool install kaggle
kaggle auth login
kaggle datasets download -d blastchar/telco-customer-churn -p data/raw --unzip
```

See the [official Kaggle CLI documentation](https://github.com/Kaggle/kaggle-cli/blob/main/docs/README.md)
for current authentication methods. If using legacy `kaggle.json`, keep it outside
the repository in Kaggle's documented configuration directory with restrictive
permissions. `.gitignore` excludes it, `.env`, and token files as a secondary guard.
The CLI is not a Day 001 project dependency.

## Storage and experiment boundary

| Directory | Role |
| --- | --- |
| `raw/` | Immutable source acquisition, never committed |
| `interim/` | Local deterministic transformations and split manifests |
| `processed/` | Local partitioned features; training-fitted transformations only |
| `external/` | Future separately reviewed external sources |

Before exploratory analysis that guides modeling, reserve the test set and a
validation partition. Use customer/group or temporal separation if required by the
actual data-generating process. Fit imputers, encoders, scalers, feature selectors,
and samplers only on training partitions or training folds. Preserve held-out rows
until the frozen protocol's final evaluation. See [ML standards](../docs/architecture/ml-standards.md).
