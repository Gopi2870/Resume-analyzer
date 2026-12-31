from datetime import timedelta
from fastapi import HTTPException, status
from app.core.config import get_settings
from app.core.security import (
    create_jwt_token,
    decode_jwt_token,
    hash_password,
    verify_password,
)
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.auth import TokenResponse


class AuthService:
    """Authentication and account lifecycle service."""

    def __init__(self, user_repo: UserRepository) -> None:
        self.user_repo = user_repo
        self.settings = get_settings()

    def register(self, email: str, password: str, full_name: str) -> User:
        if self.user_repo.get_by_email(email) is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="An account with this email already exists.",
            )
        user = self.user_repo.create_user(
            email=email,
            hashed_password=hash_password(password),
            full_name=full_name,
        )
        self.user_repo.assign_role(user, "user")
        return user

    def login(self, email: str, password: str) -> TokenResponse:
        user = self.user_repo.get_by_email(email)
        if user is None or not verify_password(password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password.",
            )
        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Account is deactivated.",
            )
        return self._issue_tokens(user.id)

    def refresh(self, refresh_token: str) -> TokenResponse:
        payload = decode_jwt_token(refresh_token, self.settings.secret_key)
        if payload is None or payload.get("type") != "refresh":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or expired refresh token.",
            )
        user = self.user_repo.get_by_id(payload["sub"])
        if user is None or not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found or inactive.",
            )
        return self._issue_tokens(user.id)

    def create_password_reset_token(self, email: str) -> str | None:
        user = self.user_repo.get_by_email(email)
        if user is None:
            return None
        return create_jwt_token(
            user.id,
            self.settings.secret_key,
            timedelta(minutes=30),
            token_type="password_reset",
        )

    def reset_password(self, token: str, new_password: str) -> None:
        payload = decode_jwt_token(token, self.settings.secret_key)
        if payload is None or payload.get("type") != "password_reset":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid or expired password reset token.",
            )
        user = self.user_repo.get_by_id(payload["sub"])
        if user is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
        self.user_repo.update_password(user, hash_password(new_password))

    def verify_email(self, token: str) -> User:
        payload = decode_jwt_token(token, self.settings.secret_key)
        if payload is None or payload.get("type") != "email_verify":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid or expired verification token.",
            )
        user = self.user_repo.get_by_id(payload["sub"])
        if user is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
        return self.user_repo.mark_verified(user)

    def _issue_tokens(self, user_id: str) -> TokenResponse:
        access = create_jwt_token(
            user_id,
            self.settings.secret_key,
            timedelta(minutes=self.settings.access_token_expire_minutes),
            token_type="access",
        )
        refresh = create_jwt_token(
            user_id,
            self.settings.secret_key,
            timedelta(days=self.settings.refresh_token_expire_days),
            token_type="refresh",
        )
        return TokenResponse(access_token=access, refresh_token=refresh)
