import time
from fastapi import APIRouter, Response

router = APIRouter(tags=["monitoring"])
_START_TIME = time.monotonic()


@router.get("/metrics")
def prometheus_metrics() -> Response:
    uptime = round(time.monotonic() - _START_TIME, 2)
    body = f"# HELP app_uptime_seconds Application uptime in seconds\n# TYPE app_uptime_seconds gauge\napp_uptime_seconds {uptime}\n"
    return Response(content=body, media_type="text/plain; version=0.0.4")
