# Мини‑система бронирования столиков (Postgres + tkinter)

## Запуск проекта

1. Создать и активировать виртуальное окружение:

```bash
python -m venv venv
venv\Scripts\activate
```

2. Установить зависимости:

```bash
pip install -r requirements.txt
```

3. Создать базу данных `booking` в PgAdmin.

4. Создать файл `.env` по образцу `.env.example` и заполнить параметры подключения.

5. Создать таблицы:

```bash
python backend.py
```

6. Запустить графический интерфейс:

```bash
python app.py
```

