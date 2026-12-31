from app.api.v1.chatbot import ChatMessageRequest, chat_with_career_assistant
from app.models.user import User


def test_career_chatbot_ats_guidance() -> None:
    user = User(id="u1", email="a@b.com", hashed_password="x", full_name="Alice")
    res = chat_with_career_assistant(ChatMessageRequest(message="How do I improve my ATS score?"), user)
    assert "ATS" in res["reply"]
