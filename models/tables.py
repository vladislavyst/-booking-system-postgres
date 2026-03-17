from typing import Optional


class Table:
    """Модель стола для бронирования в ресторане."""

    __tablename__ = "tables"

    id: Optional[int]
    number: int
    seats: int
    location: str
    status: str

    def __init__(
        self,
        number: int,
        seats: int,
        location: str = "hall",
        status: str = "available",
        table_id: Optional[int] = None,
    ) -> None:
        self.id = table_id
        self.number = number
        self.seats = seats
        self.location = location
        self.status = status

