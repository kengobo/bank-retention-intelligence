## 2026-12-11 — Initial transaction data-quality checks

I ran `scripts/check_transactions.sql` against all 1,056,320 rows in `raw.trans`.

| Observation | Rows | Share of transactions | Implication |
|---|---:|---:|---|
| The operation code was NULL, empty or contained only spaces. | 183,114 | 17.3% | These transactions still count as account activity under the all-transactions definition. Their operation type is unknown from this field alone. |
| The transaction purpose (`k_symbol`) contained only spaces. | 53,433 | 5.1% | A check for NULL alone misses these entries. In staging, trim the field and convert empty results to NULL. |
| Both the counterparty bank and counterparty account were missing. | 760,931 | 72.0% | Some transaction types may have no counterparty. Check which types require these fields before treating their absence as an error. |

The checks can overlap. Adding their counts would double-count any
transaction flagged by more than one check.