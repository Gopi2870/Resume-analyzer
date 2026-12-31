from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from app.ai.generation.provider import get_ai_provider
from app.dependencies.auth import get_current_user
from app.models.user import User

router = APIRouter(prefix="/ai/chat", tags=["ai-chatbot"])


class ChatMessageRequest(BaseModel):
    message: str = Field(..., min_length=2, max_length=2000)
    resume_context: str | None = None


@router.post("")
def chat_with_career_assistant(
    payload: ChatMessageRequest,
    _: User = Depends(get_current_user),
) -> dict[str, str]:
    """Respond to career, resume, and ATS questions without fabricating candidate facts."""
    lower = payload.message.lower()
    if "ats" in lower:
        fallback = (
            "To improve your estimated ATS compatibility, align your Skills and Experience "
            "sections with exact keywords from the target job description."
        )
    elif "bullet" in lower or "experience" in lower:
        fallback = (
            "Start each experience bullet with a strong action verb and describe the concrete "
            "technical outcome without inventing metrics."
        )
    else:
        fallback = (
            "Focus on clear section headings (Summary, Skills, Experience, Education) and "
            "tailor your top skills to the target role."
        )
    reply = get_ai_provider().generate(payload.message, fallback)
    return {"reply": reply}
