import os
from typing import Protocol


class AIProvider(Protocol):
    """Protocol for configurable AI text generation providers."""

    def generate(self, prompt: str, fallback_text: str) -> str:
        ...


class LocalDeterministicProvider:
    """Zero-cost local fallback provider that never fabricates candidate facts."""

    def generate(self, prompt: str, fallback_text: str) -> str:
        return fallback_text


def get_ai_provider() -> AIProvider:
    """Return configured AI provider based on AI_PROVIDER env var."""
    provider_name = os.getenv("AI_PROVIDER", "local").lower()
    if provider_name == "local":
        return LocalDeterministicProvider()
    return LocalDeterministicProvider()
