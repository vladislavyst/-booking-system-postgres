import os
import inspect
from contextlib import AbstractContextManager
from datetime import datetime
from typing import Any, Iterable, Optional, Sequence, Type

import psycopg2
from dotenv import load_dotenv


load_dotenv()
os.environ["PGCLIENTENCODING"] = "WIN1251"


class PostgresSQLDriver(AbstractContextManager):
    """Простой драйвер для работы с Postgres через контекстный менеджер."""

    def __init__(self) -> None:
        self._conn: Optional[psycopg2.extensions.connection] = None
        self._cursor: Optional[psycopg2.extensions.cursor] = None

    def __enter__(self) -> "PostgresSQLDriver":
        """Открывает подключение к базе, читая настройки из .env."""
        host = os.getenv("DB_HOST")
        port = os.getenv("DB_PORT")
        dbname = os.getenv("DB_NAME")
        user = os.getenv("DB_USER")
        password = os.getenv("DB_PASSWORD")

        # Временный вывод для отладки: что именно прочиталось из .env
        print("DB_HOST =", repr(host))
        print("DB_PORT =", repr(port))
        print("DB_NAME =", repr(dbname))
        print("DB_USER =", repr(user))

        # Явно укажем кодировку клиента, чтобы не падать на русских сообщениях об ошибках
        dsn = (
            f"host={host} port={port} dbname={dbname} user={user} "
            f"password={password} options='-c client_encoding=WIN1251'"
        )

        try:
            self._conn = psycopg2.connect(dsn)
        except Exception as e:  # noqa: BLE001
            print("CONNECT ERROR TYPE:", type(e))
            print("CONNECT ERROR REPR:", repr(e))
            raise

        self._cursor = self._conn.cursor()
        return self

    def __exit__(self, exc_type, exc, exc_tb) -> None:  # type: ignore[override]
        if self._cursor is not None:
            self._cursor.close()
        if self._conn is not None:
            if exc is None:
                self._conn.commit()
            else:
                self._conn.rollback()
            self._conn.close()

    # ---------- Базовые методы ----------
    def select(self, query: str, params: Optional[Sequence[Any]] = None) -> list[tuple[Any, ...]]:
        assert self._cursor is not None
        self._cursor.execute(query, params or ())
        return self._cursor.fetchall()

    def execute(self, query: str, params: Optional[Sequence[Any]] = None) -> None:
        assert self._cursor is not None
        self._cursor.execute(query, params or ())

    # ---------- Работа с таблицами ----------
    def _check_table_exists(self, table_name: str) -> bool:
        sql = """
        SELECT EXISTS (
            SELECT FROM information_schema.tables
            WHERE table_schema = 'public'
              AND table_name = %s
        );
        """
        result = self.select(sql, (table_name,))
        return bool(result[0][0]) if result else False

    def create_table_from_model(self, model_cls: Type[Any]) -> bool:
        """Создаёт таблицу для переданной модели, если таблица ещё не существует.

        Ожидается, что у класса есть аннотации типов (`__annotations__`)
        и, опционально, атрибут `__tablename__`.
        """
        table_name = getattr(model_cls, "__tablename__", f"{model_cls.__name__.lower()}s")

        if self._check_table_exists(table_name):
            return False

        sql = self._generate_create_table_sql(model_cls, table_name)
        self.execute(sql)
        return True

    def _generate_create_table_sql(self, model_cls: Type[Any], table_name: str) -> str:
        fields: list[str] = []
        annotations = getattr(model_cls, "__annotations__", {})

        for name, py_type in annotations.items():
            pg_type = self._python_type_to_postgres(py_type)

            if name == "id":
                fields.append("id SERIAL PRIMARY KEY")
            else:
                fields.append(f"{name} {pg_type}")

        fields_sql = ", ".join(fields)
        return f"CREATE TABLE IF NOT EXISTS {table_name} ({fields_sql});"

    def _python_type_to_postgres(self, py_type: Any) -> str:
        """Очень простой маппинг типов Python -> Postgres."""
        origin = getattr(py_type, "__origin__", None)
        args: Iterable[Any] = getattr(py_type, "__args__", [])  # для Optional[int] и т.п.

        # Обработка Optional[T] / Union[T, None]
        if origin is list or origin is tuple:
            # Для простоты храним как TEXT
            return "TEXT"

        if origin is not None and type(None) in args:
            # Берём первый не-None тип
            real_type = next((a for a in args if a is not type(None)), str)  # noqa: E721
            return self._python_type_to_postgres(real_type)

        if py_type in (int,):
            return "INTEGER"
        if py_type in (float,):
            return "REAL"
        if py_type in (bool,):
            return "BOOLEAN"
        if py_type in (datetime,):
            return "TIMESTAMP"

        # По умолчанию — строка
        return "VARCHAR"


