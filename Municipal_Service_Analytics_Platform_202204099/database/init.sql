CREATE TABLE IF NOT EXISTS departments (
    id SERIAL PRIMARY KEY,
    department_code VARCHAR(32) UNIQUE NOT NULL,
    department_name VARCHAR(150) NOT NULL
);

CREATE TABLE IF NOT EXISTS service_categories (
    id SERIAL PRIMARY KEY,
    service_code VARCHAR(32) UNIQUE NOT NULL,
    service_title VARCHAR(180) NOT NULL,
    sla_target_hours NUMERIC(6,2) NOT NULL DEFAULT 24.00
);

CREATE TABLE IF NOT EXISTS service_requests (
    id BIGSERIAL PRIMARY KEY,
    request_reference_id VARCHAR(64) UNIQUE NOT NULL,
    department_id INT NOT NULL REFERENCES departments(id),
    category_id INT NOT NULL REFERENCES service_categories(id),
    status VARCHAR(32) NOT NULL,
    sla_breached BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMPTZ NOT NULL,
    resolved_at TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS sync_audit_logs (
    id BIGSERIAL PRIMARY KEY,
    started_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    finished_at TIMESTAMPTZ,
    records_processed INT NOT NULL DEFAULT 0,
    records_rejected INT NOT NULL DEFAULT 0,
    status VARCHAR(24) NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_service_requests_dept_created_status
ON service_requests (department_id, created_at DESC, status);
