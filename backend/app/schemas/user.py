from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class UserProfileUpdate(BaseModel):
    headline: str | None = Field(default=None, max_length=200)
    bio: str | None = None
    target_role: str | None = Field(default=None, max_length=120)
    experience_years: int = Field(default=0, ge=0, le=60)
    location: str | None = Field(default=None, max_length=120)


class UserProfileResponse(UserProfileUpdate):
    id: str
    user_id: str
    model_config = ConfigDict(from_attributes=True)


class UserResponse(BaseModel):
    id: str
    email: str
    full_name: str
    is_active: bool
    is_verified: bool
    created_at: datetime
    profile: UserProfileResponse | None = None
    model_config = ConfigDict(from_attributes=True)
