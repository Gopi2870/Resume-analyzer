-- Performance indexes for frequently queried columns
CREATE INDEX IF NOT EXISTS idx_resumes_user_updated ON resumes (user_id, updated_at DESC);
CREATE INDEX IF NOT EXISTS idx_ats_reports_user_created ON ats_reports (user_id, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_job_matches_resume ON job_matches (resume_id, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_audit_logs_user_created ON audit_logs (user_id, created_at DESC);
