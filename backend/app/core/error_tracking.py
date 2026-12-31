import logging
import os

logger = logging.getLogger("error_tracking")


def capture_exception(exc: Exception, context: dict | None = None) -> None:
    """Capture an exception to Sentry if configured, otherwise log structured details."""
    dsn = os.getenv("SENTRY_DSN")
    if dsn:
        try:
            import sentry_sdk
            sentry_sdk.capture_exception(exc)
            return
        except Exception:
            pass
    logger.error("Unhandled exception: %s | context=%s", exc, context or {})
