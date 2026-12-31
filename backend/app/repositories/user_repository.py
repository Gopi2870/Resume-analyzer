from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.user import Role, User, UserProfile, UserRole


class UserRepository:
    """Data access operations for users, profiles, and roles."""

    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_id(self, user_id: str) -> User | None:
        return self.db.scalar(select(User).where(User.id == user_id))

    def get_by_email(self, email: str) -> User | None:
        return self.db.scalar(select(User).where(User.email == email.lower()))

    def create_user(self, email: str, hashed_password: str, full_name: str) -> User:
        user = User(
            email=email.lower(),
            hashed_password=hashed_password,
            full_name=full_name,
        )
        self.db.add(user)
        self.db.flush()
        profile = UserProfile(user_id=user.id)
        self.db.add(profile)
        self.db.commit()
        self.db.refresh(user)
        return user

    def update_password(self, user: User, hashed_password: str) -> User:
        user.hashed_password = hashed_password
        self.db.commit()
        self.db.refresh(user)
        return user

    def mark_verified(self, user: User) -> User:
        user.is_verified = True
        self.db.commit()
        self.db.refresh(user)
        return user

    def update_profile(self, user: User, **fields: object) -> UserProfile:
        profile = user.profile or UserProfile(user_id=user.id)
        for key, value in fields.items():
            if hasattr(profile, key) and value is not None:
                setattr(profile, key, value)
        self.db.add(profile)
        self.db.commit()
        self.db.refresh(profile)
        return profile

    def assign_role(self, user: User, role_name: str) -> None:
        role = self.db.scalar(select(Role).where(Role.name == role_name))
        if role is None:
            role = Role(name=role_name)
            self.db.add(role)
            self.db.flush()
        existing = self.db.scalar(
            select(UserRole).where(UserRole.user_id == user.id, UserRole.role_id == role.id)
        )
        if existing is None:
            self.db.add(UserRole(user_id=user.id, role_id=role.id))
            self.db.commit()
