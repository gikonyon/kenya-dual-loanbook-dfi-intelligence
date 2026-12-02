-- 1. Dual-book exposure, weighted rate, NPL share, and DFI eligibility summary
SELECT
    source_book,
    borrower_segment,
    COUNT(*) AS loan_count,
    ROUND(SUM(principal_kes), 2) AS total_principal_kes,
    ROUND(AVG(interest_rate_pct), 2) AS avg_interest_rate_pct,
    ROUND(100.0 * SUM(CASE WHEN is_npl = 1 THEN principal_kes ELSE 0 END) / NULLIF(SUM(principal_kes), 0), 2) AS npl_value_pct,
    ROUND(100.0 * SUM(CASE WHEN dfi_eligible = 1 THEN principal_kes ELSE 0 END) / NULLIF(SUM(principal_kes), 0), 2) AS dfi_eligible_pct
FROM loans_unified
GROUP BY source_book, borrower_segment
ORDER BY source_book;

-- 2. Unified pending-exposure queue by book, stage, and aging tier
SELECT
    source_book,
    pending_stage,
    CASE
        WHEN aging_days <= 7 THEN '0-7d'
        WHEN aging_days <= 15 THEN '8-15d'
        WHEN aging_days <= 30 THEN '16-30d'
        ELSE '30+d'
    END AS aging_bucket,
    COUNT(*) AS item_count,
    ROUND(SUM(amount_kes), 2) AS total_pending_kes
FROM pending_loans
GROUP BY
    source_book,
    pending_stage,
    CASE
        WHEN aging_days <= 7 THEN '0-7d'
        WHEN aging_days <= 15 THEN '8-15d'
        WHEN aging_days <= 30 THEN '16-30d'
        ELSE '30+d'
    END
ORDER BY source_book, pending_stage;

-- 3. Reconciliation exceptions requiring BA/operational review
SELECT
    pending_id,
    source_book,
    pending_stage,
    amount_kes,
    aging_days,
    reconciliation_status
FROM pending_loans
WHERE reconciliation_status <> 'MATCHED'
ORDER BY aging_days DESC, amount_kes DESC;
