from datetime import datetime
from typing import Any, Iterable

from postgres_driver import PostgresSQLDriver
from models.user import User
from models.tables import Table
from models.booking import Booking


def create_tables() -> None:
    """Создаёт таблицы для всех моделей, если они ещё не существуют."""
    with PostgresSQLDriver() as db:
        db.create_table_from_model(User)
        db.create_table_from_model(Table)
        db.create_table_from_model(Booking)


# ---------- CRUD для пользователей ----------
def create_user(
    email: str,
    first_name: str,
    last_name: str,
    password: str,
    role: str = "user",
    status: str = "active",
) -> None:
    user = User(
        email=email,
        first_name=first_name,
        last_name=last_name,
        password=password,
        role=role,
        status=status,
    )

    sql = """
        INSERT INTO users (email, first_name, last_name, password, role, status, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s);
    """
    params: Iterable[Any] = (
        user.email,
        user.first_name,
        user.last_name,
        user.password,
        user.role,
        user.status,
        user.created_at,
    )
    with PostgresSQLDriver() as db:
        db.execute(sql, params)


# ---------- CRUD для столов ----------
def create_table(
    number: int,
    seats: int,
    location: str = "hall",
    status: str = "available",
) -> None:
    table = Table(number=number, seats=seats, location=location, status=status)
    sql = """
        INSERT INTO tables (number, seats, location, status)
        VALUES (%s, %s, %s, %s);
    """
    params: Iterable[Any] = (table.number, table.seats, table.location, table.status)
    with PostgresSQLDriver() as db:
        db.execute(sql, params)


# ---------- CRUD для бронирований ----------
def create_booking(
    user_id: int,
    table_id: int,
    start_time_str: str,
    end_time_str: str,
    guests: int,
    status: str = "active",
) -> None:
    start_time = datetime.fromisoformat(start_time_str)
    end_time = datetime.fromisoformat(end_time_str)

    booking = Booking(
        user_id=user_id,
        table_id=table_id,
        start_time=start_time,
        end_time=end_time,
        guests=guests,
        status=status,
    )

    sql = """
        INSERT INTO bookings (user_id, table_id, start_time, end_time, guests, status)
        VALUES (%s, %s, %s, %s, %s, %s);
    """
    params: Iterable[Any] = (
        booking.user_id,
        booking.table_id,
        booking.start_time,
        booking.end_time,
        booking.guests,
        booking.status,
    )
    with PostgresSQLDriver() as db:
        db.execute(sql, params)


def get_all_bookings(limit: int = 100, offset: int = 0) -> list[tuple[Any, ...]]:
    sql = """
        SELECT id, user_id, table_id, start_time, end_time, guests, status
        FROM bookings
        ORDER BY id
        LIMIT %s OFFSET %s;
    """
    with PostgresSQLDriver() as db:
        return db.select(sql, (limit, offset))


if __name__ == "__main__":
    create_tables()
    print("Таблицы users, tables и bookings проверены/созданы.")


