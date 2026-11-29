#main.py
import json
import sys
from pathlib import Path
from logic import (
    validate_records, add_record, find_records,
    set_completed, delete_record, statistics,
)
from storage import load_records, save_records

folder = Path(__file__).resolve().parent
data_path = folder / "data.json"

def plural(number):
    if number % 10 == 1 and number % 100 != 11:
        return "участник"
    if number % 10 in (2, 3, 4) and number % 100 not in (12, 13, 14):
        return "участника"
    return "участников"

def show_records(records):
    if not records:
        print("Нет записей")
        return
    for record in sorted(records, key=lambda r: r["id"]):
        status = "проведена" if record["completed"] else "не проведена"
        print(
            f"  {record['id']}. {record['title']} — {record['category']}, "
            f"{record['amount']} {plural(record['amount'])}, {status}"
        )

def read_non_empty(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Значение не должно быть пустым.")

def read_amount():
    while True:
        text = input("Количество участников: ").strip()
        try:
            value = int(text)
        except ValueError:
            print("Это не целое число.")
            continue
        if value < 0:
            print("Количество не должно быть отрицательным.")
            continue
        return value

def read_id(prompt):
    while True:
        text = input(prompt).strip()
        try:
            return int(text)
        except ValueError:
            print("ID должен быть целым числом.")

def print_menu():
    print("\n=== План настольных игр ===")
    print("1 — Показать записи")
    print("2 — Добавить запись")
    print("3 — Найти записи")
    print("4 — Изменить статус")
    print("5 — Удалить запись")
    print("6 — Показать статистику")
    print("7 — Сохранить данные")
    print("8 — Выйти")

def load_start():
    if not data_path.exists():
        print("Файл data.json не найден — начинаем с пустого списка.")
        return []
    try:
        records = load_records(data_path)
    except UnicodeError:
        print("Файл data.json: неверная кодировка (нужен UTF-8). Запуск прерван.")
        sys.exit(1)
    except json.JSONDecodeError as error:
        print(f"Файл data.json повреждён (некорректный JSON): {error}. Запуск прерван.")
        sys.exit(1)
    except OSError as error:
        print(f"Не удалось прочитать data.json: {error}. Запуск прерван.")
        sys.exit(1)
    try:
        validate_records(records)
    except ValueError as error:
        print(f"Данные в data.json не прошли проверку: {error}. Запуск прерван.")
        sys.exit(1)
    return records

def main():
    records = load_start()

    while True:
        print_menu()
        command = input("Команда: ").strip()

        if command == "1":
            show_records(records)

        elif command == "2":
            title = read_non_empty("Название игры: ")
            category = read_non_empty("Категория: ")
            amount = read_amount()
            try:
                record = add_record(records, title, category, amount)
            except ValueError as error:
                print(error)
            else:
                print(f"Добавлена запись с ID {record['id']}.")

        elif command == "3":
            query = input("Введите фрагмент названия: ")
            try:
                found = find_records(records, query)
            except ValueError as error:
                print(error)
            else:
                if found:
                    show_records(found)
                else:
                    print("Ничего не найдено.")

        elif command == "4":
            record_id = read_id("ID записи: ")
            answer = input("Статус («выполнено» или «не выполнено»): ").strip().lower()
            if answer == "выполнено":
                completed = True
            elif answer == "не выполнено":
                completed = False
            else:
                print("Нужно «выполнено» или «не выполнено».")
                continue
            if set_completed(records, record_id, completed):
                print("Статус изменён.")
            else:
                print("Запись с таким ID не найдена.")

        elif command == "5":
            record_id = read_id("ID записи для удаления: ")
            exists = any(record["id"] == record_id for record in records)
            if not exists:
                print("Запись с таким ID не найдена.")
                continue
            answer = input(f"Удалить запись {record_id}? (да/нет): ").strip().lower()
            if answer == "да":
                delete_record(records, record_id)
                print("Запись удалена.")
            else:
                print("Удаление отменено, запись сохранена.")

        elif command == "6":
            stats = statistics(records)
            print(f"Всего записей: {stats['total']}")
            print(f"Проведено игр: {stats['completed']}")
            print(f"Не проведено: {stats['pending']}")
            print(f"Сумма участников: {stats['amount_total']}")
            print("По категориям:")
            for category, amount in stats["by_category"].items():
                print(f"  {category}: {amount}")

        elif command == "7":
            try:
                save_records(data_path, records)
            except OSError as error:
                print(f"Не удалось сохранить данные: {error}")
            else:
                print("Данные сохранены.")

        elif command == "8":
            while True:
                answer = input("Сохранить данные перед выходом? (да/нет): ").strip().lower()
                if answer == "да":
                    try:
                        save_records(data_path, records)
                    except OSError as error:
                        print(f"Не удалось сохранить данные: {error}")
                        break  # остаёмся в меню
                    print("Данные сохранены.")
                    return
                if answer == "нет":
                    return
                print("Ответьте «да» или «нет».")

        else:
            print("Неизвестная команда. Выберите пункт меню от 1 до 8.")


if __name__ == "__main__":
    main()