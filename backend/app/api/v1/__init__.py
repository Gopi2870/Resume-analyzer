"""API v1 router."""
from fastapi import APIRouter
from app.api.v1.admin import router as admin_router
from app.api.v1.ai_assistant import router as ai_router
from app.api.v1.analysis import router as analysis_router
from app.api.v1.analytics import router as analytics_router
from app.api.v1.ats import router as ats_router
from app.api.v1.auth import router as auth_router
from app.api.v1.bulk import router as bulk_router
from app.api.v1.health import router as health_router
from app.api.v1.jobs import router as jobs_router
from app.api.v1.metrics import router as metrics_router
from app.api.v1.notifications import router as notifications_router
from app.api.v1.recommendations import router as recommendations_router
from app.api.v1.reports import router as reports_router
from app.api.v1.resumes import router as resumes_router
from app.api.v1.skills_analytics import router as skills_analytics_router
from app.api.v1.system_config import router as system_config_router
from app.api.v1.users import router as users_router
from app.api.v1.versions import router as versions_router

api_router = APIRouter()
for r in (
    health_router,
    metrics_router,
    auth_router,
    users_router,
    resumes_router,
    analysis_router,
    ats_router,
    jobs_router,
    ai_router,
    analytics_router,
    skills_analytics_router,
    admin_router,
    system_config_router,
    reports_router,
    bulk_router,
    notifications_router,
    versions_router,
    recommendations_router,
):
    api_router.include_router(r)
