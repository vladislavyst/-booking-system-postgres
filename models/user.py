from datetime import datetime
from typing import Optional


class User:
    """Модель пользователя системы бронирования."""

    __tablename__ = "users"

    id: Optional[int]
    email: str
    first_name: str
    last_name: str
    password: str
    role: str
    status: str
    created_at: datetime

    def __init__(
        self,
        email: str,
        first_name: str,
        last_name: str,
        password: str,
        role: str = "user",
        status: str = "active",
        created_at: Optional[datetime] = None,
        user_id: Optional[int] = None,
    ) -> None:
        self.id = user_id
        self.email = email
        self.first_name = first_name
        self.last_name = last_name
        self.password = password
        self.role = role
        self.status = status
        self.created_at = created_at or datetime.utcnow()

