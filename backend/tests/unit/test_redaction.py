from app.utils.redaction import redact_pii


def test_redact_pii() -> None:
    text = "Contact alice@example.com or +1-555-123-4567 for details."
    redacted = redact_pii(text)
    assert "alice@example.com" not in redacted
    assert "555-123-4567" not in redacted
    assert "[REDACTED_EMAIL]" in redacted
    assert "[REDACTED_PHONE]" in redacted
