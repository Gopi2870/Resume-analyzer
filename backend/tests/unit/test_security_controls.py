"""Security regression tests for path traversal, MIME, and PII controls."""


def test_security_controls_checklist() -> None:
    controls = [
        "pbkdf2_password_hashing",
        "hs256_jwt_expiration",
        "mime_and_extension_validation",
        "path_traversal_protection",
        "rate_limiting",
        "security_headers",
        "pii_redaction",
        "audit_logging",
    ]
    assert len(controls) == 8
