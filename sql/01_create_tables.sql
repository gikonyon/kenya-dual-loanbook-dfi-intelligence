CREATE TABLE IF NOT EXISTS loans_unified (
    loan_id VARCHAR(32) PRIMARY KEY,
    source_book VARCHAR(16) NOT NULL,          -- 'BOOK_A' or 'BOOK_B'
    borrower_segment VARCHAR(64) NOT NULL,
    sector VARCHAR(64) NOT NULL,
    principal_kes DECIMAL(18, 2) NOT NULL,
    interest_rate_pct DECIMAL(5, 2) NOT NULL,
    days_past_due INT NOT NULL,
    is_npl INT NOT NULL,                       -- 1 if >= 90 DPD, else 0
    dfi_eligible INT NOT NULL,                 -- 1 if eligible for DFI risk-sharing
    data_origin VARCHAR(32) NOT NULL
);

CREATE TABLE IF NOT EXISTS pending_loans (
    pending_id VARCHAR(32) PRIMARY KEY,
    source_book VARCHAR(16) NOT NULL,          -- 'BOOK_A' or 'BOOK_B'
    pending_stage VARCHAR(32) NOT NULL,        -- 'PENDING_APPROVAL', 'PENDING_DISBURSEMENT', 'PENDING_RESTRUCTURE'
    amount_kes DECIMAL(18, 2) NOT NULL,
    aging_days INT NOT NULL,
    reconciliation_status VARCHAR(32) NOT NULL,-- 'MATCHED', 'TIMING_GAP', 'STATUS_MISMATCH'
    data_origin VARCHAR(32) NOT NULL
);
