from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.repositories.user_repository import UserRepository
from app.schemas.auth import (
    EmailVerificationRequest,
    LoginRequest,
    PasswordResetConfirm,
    PasswordResetRequest,
    RefreshTokenRequest,
    RegisterRequest,
    TokenResponse,
)
from app.schemas.user import UserResponse
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["authentication"])


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(payload: RegisterRequest, db: Session = Depends(get_db)) -> UserResponse:
    service = AuthService(UserRepository(db))
    user = service.register(payload.email, payload.password, payload.full_name)
    return UserResponse.model_validate(user)


@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)) -> TokenResponse:
    service = AuthService(UserRepository(db))
    return service.login(payload.email, payload.password)


@router.post("/refresh", response_model=TokenResponse)
def refresh_token(payload: RefreshTokenRequest, db: Session = Depends(get_db)) -> TokenResponse:
    service = AuthService(UserRepository(db))
    return service.refresh(payload.refresh_token)


@router.post("/logout", status_code=status.HTTP_200_OK)
def logout() -> dict[str, str]:
    return {"message": "Logged out successfully."}


@router.post("/password-reset", status_code=status.HTTP_200_OK)
def request_password_reset(
    payload: PasswordResetRequest, db: Session = Depends(get_db)
) -> dict[str, str]:
    service = AuthService(UserRepository(db))
    service.create_password_reset_token(payload.email)
    return {"message": "If an account exists for that email, a reset link has been issued."}


@router.post("/password-reset/confirm", status_code=status.HTTP_200_OK)
def confirm_password_reset(
    payload: PasswordResetConfirm, db: Session = Depends(get_db)
) -> dict[str, str]:
    service = AuthService(UserRepository(db))
    service.reset_password(payload.token, payload.new_password)
    return {"message": "Password has been reset successfully."}


@router.post("/verify-email", response_model=UserResponse)
def verify_email(payload: EmailVerificationRequest, db: Session = Depends(get_db)) -> UserResponse:
    service = AuthService(UserRepository(db))
    user = service.verify_email(payload.token)
    return UserResponse.model_validate(user)
