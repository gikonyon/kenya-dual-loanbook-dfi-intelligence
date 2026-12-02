# 02 | Data Dictionary & Governance

## Governance Principles
* **No Real Borrower Data:** Only public macro/institutional benchmarks and synthetic demonstration records are stored in this repository.
* **Explicit Provenance:** Every synthetic record carries `data_origin = 'SYNTHETIC_DEMO'`, and public benchmarks include period and source metadata.

## `loans_unified` Schema
| Column | Type | Description |
| :--- | :--- | :--- |
| `loan_id` | VARCHAR(32) | Unique synthetic loan identifier (`BA-xxxx` or `BB-xxxx`). |
| `source_book` | VARCHAR(16) | Origin book (`BOOK_A` or `BOOK_B`). |
| `borrower_segment` | VARCHAR(64) | Segment classification (`Core / Standard` or `MSME / Higher-Friction`). |
| `sector` | VARCHAR(64) | Economic sector (`Trade & Retail`, `Agribusiness`, `Manufacturing`, `Services & Transport`). |
| `principal_kes` | DECIMAL(18,2) | Synthetic principal balance in KES. |
| `interest_rate_pct` | DECIMAL(5,2) | Synthetic nominal annual interest rate (%). |
| `days_past_due` | INT | Synthetic days past due. |
| `is_npl` | INT | `1` if `days_past_due >= 90`, else `0`. |
| `dfi_eligible` | INT | `1` if eligible for DFI risk-sharing tranche, else `0`. |
| `data_origin` | VARCHAR(32) | Always `SYNTHETIC_DEMO`. |

## `pending_loans` Schema
| Column | Type | Description |
| :--- | :--- | :--- |
| `pending_id` | VARCHAR(32) | Unique synthetic pending item ID (`PND-xxx`). |
| `source_book` | VARCHAR(16) | Origin book (`BOOK_A` or `BOOK_B`). |
| `pending_stage` | VARCHAR(32) | `PENDING_APPROVAL`, `PENDING_DISBURSEMENT`, or `PENDING_RESTRUCTURE`. |
| `amount_kes` | DECIMAL(18,2) | Synthetic pending exposure amount in KES. |
| `aging_days` | INT | Days spent in current pending stage. |
| `reconciliation_status` | VARCHAR(32) | `MATCHED`, `TIMING_GAP`, or `STATUS_MISMATCH`. |
| `data_origin` | VARCHAR(32) | Always `SYNTHETIC_DEMO`. |
