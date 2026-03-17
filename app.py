import tkinter as tk
from tkinter import messagebox, ttk

from backend import create_user, create_table, create_booking, get_all_bookings


def run_app() -> None:
    root = tk.Tk()
    root.title("Система бронирования столиков")
    root.geometry("800x600")

    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True)

    # Вкладки
    users_frame = ttk.Frame(notebook)
    tables_frame = ttk.Frame(notebook)
    bookings_frame = ttk.Frame(notebook)

    notebook.add(users_frame, text="Пользователи")
    notebook.add(tables_frame, text="Столы")
    notebook.add(bookings_frame, text="Бронирования")

    # --- Вкладка Пользователи ---
    tk.Label(users_frame, text="Имя").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    first_name_entry = tk.Entry(users_frame)
    first_name_entry.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(users_frame, text="Фамилия").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    last_name_entry = tk.Entry(users_frame)
    last_name_entry.grid(row=1, column=1, padx=5, pady=5)

    tk.Label(users_frame, text="Email").grid(row=2, column=0, sticky="w", padx=5, pady=5)
    email_entry = tk.Entry(users_frame)
    email_entry.grid(row=2, column=1, padx=5, pady=5)

    tk.Label(users_frame, text="Пароль").grid(row=3, column=0, sticky="w", padx=5, pady=5)
    password_entry = tk.Entry(users_frame, show="*")
    password_entry.grid(row=3, column=1, padx=5, pady=5)

    tk.Label(users_frame, text="Роль").grid(row=4, column=0, sticky="w", padx=5, pady=5)
    role_entry = tk.Entry(users_frame)
    role_entry.insert(0, "user")
    role_entry.grid(row=4, column=1, padx=5, pady=5)

    tk.Label(users_frame, text="Статус").grid(row=5, column=0, sticky="w", padx=5, pady=5)
    status_entry = tk.Entry(users_frame)
    status_entry.insert(0, "active")
    status_entry.grid(row=5, column=1, padx=5, pady=5)

    def on_create_user() -> None:
        try:
            create_user(
                email=email_entry.get(),
                first_name=first_name_entry.get(),
                last_name=last_name_entry.get(),
                password=password_entry.get(),
                role=role_entry.get(),
                status=status_entry.get(),
            )
            messagebox.showinfo("Успех", "Пользователь создан")
        except Exception as exc:  # noqa: BLE001
            messagebox.showerror("Ошибка", str(exc))

    tk.Button(users_frame, text="Создать пользователя", command=on_create_user).grid(
        row=6, column=0, columnspan=2, pady=10
    )

    # --- Вкладка Столы ---
    tk.Label(tables_frame, text="Номер стола").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    table_number_entry = tk.Entry(tables_frame)
    table_number_entry.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(tables_frame, text="Вместимость").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    seats_entry = tk.Entry(tables_frame)
    seats_entry.grid(row=1, column=1, padx=5, pady=5)

    tk.Label(tables_frame, text="Расположение").grid(row=2, column=0, sticky="w", padx=5, pady=5)
    location_entry = tk.Entry(tables_frame)
    location_entry.insert(0, "hall")
    location_entry.grid(row=2, column=1, padx=5, pady=5)

    tk.Label(tables_frame, text="Статус").grid(row=3, column=0, sticky="w", padx=5, pady=5)
    table_status_entry = tk.Entry(tables_frame)
    table_status_entry.insert(0, "available")
    table_status_entry.grid(row=3, column=1, padx=5, pady=5)

    def on_create_table() -> None:
        try:
            create_table(
                number=int(table_number_entry.get()),
                seats=int(seats_entry.get()),
                location=location_entry.get(),
                status=table_status_entry.get(),
            )
            messagebox.showinfo("Успех", "Стол создан")
        except Exception as exc:  # noqa: BLE001
            messagebox.showerror("Ошибка", str(exc))

    tk.Button(tables_frame, text="Создать стол", command=on_create_table).grid(
        row=4, column=0, columnspan=2, pady=10
    )

    # --- Вкладка Бронирования ---
    tk.Label(bookings_frame, text="ID пользователя").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    booking_user_id_entry = tk.Entry(bookings_frame)
    booking_user_id_entry.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(bookings_frame, text="ID стола").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    booking_table_id_entry = tk.Entry(bookings_frame)
    booking_table_id_entry.grid(row=1, column=1, padx=5, pady=5)

    tk.Label(bookings_frame, text="Начало (YYYY-MM-DD HH:MM)").grid(
        row=2, column=0, sticky="w", padx=5, pady=5
    )
    start_time_entry = tk.Entry(bookings_frame)
    start_time_entry.grid(row=2, column=1, padx=5, pady=5)

    tk.Label(bookings_frame, text="Окончание (YYYY-MM-DD HH:MM)").grid(
        row=3, column=0, sticky="w", padx=5, pady=5
    )
    end_time_entry = tk.Entry(bookings_frame)
    end_time_entry.grid(row=3, column=1, padx=5, pady=5)

    tk.Label(bookings_frame, text="Количество гостей").grid(row=4, column=0, sticky="w", padx=5, pady=5)
    guests_entry = tk.Entry(bookings_frame)
    guests_entry.grid(row=4, column=1, padx=5, pady=5)

    tk.Label(bookings_frame, text="Статус").grid(row=5, column=0, sticky="w", padx=5, pady=5)
    booking_status_entry = tk.Entry(bookings_frame)
    booking_status_entry.insert(0, "active")
    booking_status_entry.grid(row=5, column=1, padx=5, pady=5)

    bookings_list = tk.Text(bookings_frame, height=10, width=60)
    bookings_list.grid(row=7, column=0, columnspan=2, padx=5, pady=5)

    def on_create_booking() -> None:
        try:
            create_booking(
                user_id=int(booking_user_id_entry.get()),
                table_id=int(booking_table_id_entry.get()),
                start_time_str=start_time_entry.get(),
                end_time_str=end_time_entry.get(),
                guests=int(guests_entry.get()),
                status=booking_status_entry.get(),
            )
            messagebox.showinfo("Успех", "Бронирование создано")
        except Exception as exc:  # noqa: BLE001
            messagebox.showerror("Ошибка", str(exc))

    def on_show_bookings() -> None:
        try:
            rows = get_all_bookings()
        except Exception as exc:  # noqa: BLE001
            messagebox.showerror("Ошибка", str(exc))
            return

        bookings_list.delete("1.0", tk.END)
        for row in rows:
            bookings_list.insert(tk.END, f"{row}\n")

    tk.Button(bookings_frame, text="Создать бронирование", command=on_create_booking).grid(
        row=6, column=0, pady=10
    )
    tk.Button(bookings_frame, text="Показать все бронирования", command=on_show_bookings).grid(
        row=6, column=1, pady=10
    )

    root.mainloop()


if __name__ == "__main__":
    run_app()

