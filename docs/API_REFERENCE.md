# REST API Reference (`/api/v1`)

- `GET /health` — Service health check
- `GET /metrics` — Prometheus metrics
- `POST /auth/register`, `/auth/login`, `/auth/refresh`, `/auth/logout`, `/auth/password-reset`, `/auth/verify-email`
- `GET /users/me`, `PUT /users/me/profile`
- `POST /resumes/upload`, `GET /resumes`, `GET /resumes/{id}`, `DELETE /resumes/{id}`
- `POST /analysis/{resume_id}` — NLP extraction
- `POST /ats/score/{resume_id}` — Estimated ATS compatibility score
- `POST /jobs/match/{resume_id}`, `GET /jobs/recommendations/{resume_id}`
- `POST /ai/summary`, `/ai/bullets`, `/ai/cover-letter`, `/ai/interview-questions`, `/ai/roadmap`
- `GET /analytics/overview`, `GET /analytics/ats-history`
- `GET /reports/{resume_id}/export`
- `GET /admin/stats`, `GET /admin/users` (Admin role required)
