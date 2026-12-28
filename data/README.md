# Dataset policy and acquisition plan

Start with the [Day 009 checklist](../docs/roadmap.md#day-009--dataset-acquisition-and-provenance).
Keep the raw file local. Record only source information and metadata here.

## Day 009 provenance record

**Acquisition paused on 2026-12-28.** The available notices do not establish
permission for local educational model training on this version. Obtain applicable
terms or confirmation from the rights holder before downloading the CSV.

### 01 — Source and permitted uses

| Field | Evidence |
| --- | --- |
| Dataset | [Telco Customer Churn](https://www.kaggle.com/datasets/blastchar/telco-customer-churn), uploaded by BlastChar |
| Version and review date | Version 1, checked on 2026-12-28 via the [Kaggle metadata API](https://www.kaggle.com/api/v1/datasets/view/blastchar/telco-customer-churn) |
| Provider attribution | The listing credits IBM Sample Data Sets. The original distribution terms for this CSV remain unverified. |
| License field | “Data files © Original Authors”. The metadata provides no license URL or named license version. |
| Permitted uses | The listing describes a learning purpose. No explicit terms covering local training, model publication or redistribution were verified. |
| Required attribution | No required wording was identified. Keep the source credit above and verify any additional conditions before use. |

The listing links to an [enhanced IBM Cognos sample](https://community.ibm.com/community/user/blogs/steven-macko/2019/07/11/telco-customer-churn-1113).
Its additional fields and population description apply to that release. The
[IBM Labs license statement](https://github.com/IBM-Labs/telco-customer-churn-on-icp4d#license)
covers a code pattern and does not establish a license for the Kaggle CSV.
Telcora's MIT license covers its original code. Keep raw data out of Git.

### 02 — Local file and integrity

The listing names `WA_Fn-UseC_-Telco-Customer-Churn.csv`. A path-only check
matched `*.csv` in `.gitignore`. No file was acquired, so the retrieval date,
downloaded version, local filename and SHA-256 remain pending.

After permission is confirmed, download the archive in your browser and extract
the CSV unchanged into `data/raw/`. Replace `FILENAME.csv` with the actual filename.
Record the retrieval details and digest here and confirm Git ignores the file.

```sh
git status --ignored data/
git check-ignore -v -- "data/raw/FILENAME.csv"
shasum -a 256 "data/raw/FILENAME.csv"
```

### 03 — Dataset description

The following details come from the Kaggle listing. Local verification is pending.

| Field | Source description |
| --- | --- |
| Dimensions | 7,043 data rows and 21 columns, including the target |
| Unit of observation | One customer per row |
| Target | `Churn` indicates whether the customer left during the preceding month. |
| Sampling frame | The listing does not establish the eligible population or selection method. |
| Population limits | Representativeness for any specific operator, region or time period remains unknown. |

After acquisition, use pandas to record the ordered column names and verify
the row and column counts. Exclude the header from the row count. Do not display
customer records or explore values during acquisition.

## Optional CLI reference

The same permission check applies to the CLI. Install the CLI in an isolated tool environment, then authenticate in your terminal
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
