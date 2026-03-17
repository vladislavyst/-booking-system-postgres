from datetime import datetime
from typing import Optional


class Booking:
    """Модель бронирования стола пользователем."""

    __tablename__ = "bookings"

    id: Optional[int]
    user_id: int
    table_id: int
    start_time: datetime
    end_time: datetime
    guests: int
    status: str

    def __init__(
        self,
        user_id: int,
        table_id: int,
        start_time: datetime,
        end_time: datetime,
        guests: int,
        status: str = "active",
        booking_id: Optional[int] = None,
    ) -> None:
        self.id = booking_id
        self.user_id = user_id
        self.table_id = table_id
        self.start_time = start_time
        self.end_time = end_time
        self.guests = guests
        self.status = status

