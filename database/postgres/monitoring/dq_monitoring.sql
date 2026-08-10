CREATE TABLE IF NOT EXISTS dq_runs (
    id BIGSERIAL PRIMARY KEY,
    run_id VARCHAR(255) NOT NULL UNIQUE,
    invocation_id VARCHAR(255),
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    duration_seconds NUMERIC(12,3),
    dbt_version VARCHAR(50),
    total_tests INTEGER NOT NULL DEFAULT 0,
    passed_tests INTEGER NOT NULL DEFAULT 0,
    failed_tests INTEGER NOT NULL DEFAULT 0,
    warning_tests INTEGER NOT NULL DEFAULT 0,
    skipped_tests INTEGER NOT NULL DEFAULT 0,
    overall_status VARCHAR(30) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS dq_test_results (
    id BIGSERIAL PRIMARY KEY,
    run_id VARCHAR(255) NOT NULL REFERENCES dq_runs(run_id),
    test_name VARCHAR(500) NOT NULL,
    test_type VARCHAR(100),
    model_name VARCHAR(255),
    status VARCHAR(30) NOT NULL,
    execution_time_seconds NUMERIC(12,3),
    failure_count INTEGER DEFAULT 0,
    compiled_sql TEXT,
    database_name VARCHAR(255),
    schema_name VARCHAR(255),
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS dq_failures (
    id BIGSERIAL PRIMARY KEY,
    run_id VARCHAR(255) NOT NULL REFERENCES dq_runs(run_id),
    test_result_id BIGINT REFERENCES dq_test_results(id),
    model_name VARCHAR(255),
    column_name VARCHAR(255),
    failure_type VARCHAR(255),
    failure_count INTEGER DEFAULT 0,
    detected_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_dq_runs_started_at
    ON dq_runs(started_at);

CREATE INDEX IF NOT EXISTS idx_dq_runs_status
    ON dq_runs(overall_status);

CREATE INDEX IF NOT EXISTS idx_dq_test_results_run_id
    ON dq_test_results(run_id);

CREATE INDEX IF NOT EXISTS idx_dq_test_results_status
    ON dq_test_results(status);

CREATE INDEX IF NOT EXISTS idx_dq_failures_run_id
    ON dq_failures(run_id);

CREATE INDEX IF NOT EXISTS idx_dq_failures_model
    ON dq_failures(model_name);
