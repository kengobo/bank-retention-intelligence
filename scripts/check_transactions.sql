SELECT
    COUNT(*) AS total_transactions,

    COUNT(*) FILTER (
        WHERE NULLIF(TRIM(operation), '') IS NULL
    ) AS missing_operation,

    COUNT(*) FILTER (
        WHERE k_symbol IS NOT NULL
          AND k_symbol <> ''
          AND TRIM(k_symbol) = ''
    ) AS whitespace_only_purpose,

    COUNT(*) FILTER (
        WHERE NULLIF(TRIM(bank), '') IS NULL
          AND NULLIF(TRIM(account), '') IS NULL
    ) AS missing_counterparty_details

FROM raw.trans;