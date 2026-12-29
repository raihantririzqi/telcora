# Dataset policy and acquisition plan

Start with the [Day 009 checklist](../docs/roadmap.md#day-009--dataset-acquisition-and-provenance).
Keep the raw file local. Record only source information and metadata here.

## Day 009 provenance record

### Local educational use

Telcora limits this dataset to personal, noncommercial study on the local
machine. Review the source terms before acquisition and record any gaps below.
This project policy grants no additional rights. Follow the provider's terms
and stop if they prohibit the intended use.

- Keep archives, raw and processed data, and trained models local. Do not
  commit, upload or redistribute them, including through experiment trackers.
- Share code, documentation and notebooks only after removing dataset rows,
  customer identifiers and embedded artifacts. Use synthetic examples.
- Preserve the source credit and license notice. Review rights separately
  before any change in scope, including deployment or commercial use.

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

On 2026-12-28, the [Kaggle download API](https://api.kaggle.com/v1/datasets/download/blastchar/telco-customer-churn?datasetVersionNumber=1)
provided version 1. The extracted CSV matched the archive member byte for byte.

- Local path: `data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv`
- Size: 977,501 bytes
- SHA-256: `88be4b93fbe0cc83421af1c503794c97c342eca914c1576db7c276e61d61358a`
- Git status: ignored by `*.csv` and absent from the index

To verify the local copy again, run these commands from the repository root.

```sh
git status --ignored data/
git check-ignore -v -- "data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv"
shasum -a 256 "data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv"
```

### 03 — Dataset description

The local dimensions match the Kaggle listing. The listing supplies the row and target definitions.

| Field | Source description |
| --- | --- |
| Dimensions | 7,043 data rows and 21 columns, including the target |
| Unit of observation | One customer per row |
| Target | `Churn` indicates whether the customer left during the preceding month. |
| Sampling frame | The listing does not establish the eligible population or selection method. |
| Population limits | Representativeness for any specific operator, region or time period remains unknown. |

Pandas 3.1.2 read the header separately and counted rows in chunks of 1,000,
excluding the header. The columns appear in this order.

```text
customerID,gender,SeniorCitizen,Partner,Dependents,tenure,PhoneService,
MultipleLines,InternetService,OnlineSecurity,OnlineBackup,DeviceProtection,
TechSupport,StreamingTV,StreamingMovies,Contract,PaperlessBilling,PaymentMethod,
MonthlyCharges,TotalCharges,Churn
```

## Day 010 data card

The [Day 010 notebook](../notebooks/day-010-schema-and-split.ipynb) reads the
unchanged Day 009 version 1 CSV as strings, preserving blanks. Exercise 02
lists each column and its semantic type.

| Field | Verified record |
| --- | --- |
| Schema | 7,043 rows, 21 columns. `customerID` identifies customers, `Churn` is the target, and the other 19 columns are candidate features. |
| Observation unit | One row per customer, 7,043 unique IDs, zero blank or repeated IDs. |
| Prediction task | Positive class `Yes` means churn during the preceding month. Require features available before that month. Their actual measurement times are unknown. |
| Strategy | Assume independent customers. Unique IDs require no customer grouping. No observation timestamp supports a temporal split. Stratify by churn to preserve approximate class proportions. Future performance remains untested. |
| Reproduction | Python 3.12.16, pandas 3.1.2, NumPy 2.5.5, scikit-learn 1.10.0. Keep source order. Use seed 42 twice, training on 70% and dividing the remaining 30% equally for validation and test. |
| Partition sizes | 4,930 training, 1,056 validation, 1,057 test. |
| Integrity | All three pairs are disjoint. All 7,043 IDs occur exactly once in the manifest and match their original assignments. Two runs produced identical manifest bytes. |
| Manifest SHA-256 | `a3a008261572487af657ae97af6e39f111bd4526da7380d41addfccd5821134d` |
| Test isolation | After stratification, checks use IDs and partition sizes only. Keep test labels sealed until the frozen evaluation. |

Git ignores both `data/interim/split_manifest.csv` and
`data/interim/split_metadata.json`. Keep both local.

## Optional CLI reference

The same source review and local-use limits apply to the CLI.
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
