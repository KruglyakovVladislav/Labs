import json
from pathlib import Path

from analysis import validate_todos, completion_counts, top_users, select_tasks

folder = Path(__file__).resolve().parent
todos_path = folder / "todos.json"
leaders_path = folder / "leaders.json"
selected_path = folder / "selected.json"


def read_positive_integer():
    """Повторяет ввод, пока не получено целое число больше нуля."""
    while True:
        text = input("Введите идентификатор пользователя: ").strip()
        try:
            value = int(text)
        except ValueError:
            print("Это не целое число.")
            continue
        if value <= 0:
            print("Число должно быть больше нуля.")
            continue
        return value


def main():
    # Чтение и проверка входных данных
    try:
        with open(todos_path, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print(f"Файл {todos_path.name} не найден.")
        return
    except UnicodeError:
        print("Не удалось прочитать файл: неверная кодировка (нужен UTF-8).")
        return
    except json.JSONDecodeError as error:
        # JSONDecodeError — подкласс ValueError, поэтому обрабатываем раньше
        print(f"Некорректный JSON: {error}")
        return
    except ValueError as error:
        print(f"Ошибка структуры данных: {error}")
        return
    except OSError as error:
        print(f"Ошибка доступа к файлу: {error}")
        return

    try:
        validate_todos(data)
    except ValueError as error:
        print(f"Ошибка структуры данных: {error}")
        return

    # Анализ
    counts = completion_counts(data)
    leaders = top_users(counts)

    print("Выполнено задач по пользователям:")
    for user in sorted(counts):
        print(f"  пользователь {user}: {counts[user]}")
    print(f"Лидеры: {leaders}")

    leader_ids = set(leaders)
    leader_task_ids = [
        item["id"]
        for item in data
        if item["completed"] and item["userId"] in leader_ids
    ]

    # Индивидуальный вариант
    user_id = read_positive_integer()
    selected = select_tasks(data, user_id)
    selected_ids = [item["id"] for item in selected]
    print(f"Задачи пользователя {user_id} с нечётным id: {selected_ids}")

    # Все данные проверены и анализ выполнен — только теперь сохраняем
    try:
        with open(leaders_path, "w", encoding="utf-8") as file:
            json.dump(leader_task_ids, file, ensure_ascii=False, indent=2)

        with open(selected_path, "w", encoding="utf-8") as file:
            json.dump(selected, file, ensure_ascii=False, indent=2)
    except OSError as error:
        print(f"Не удалось записать результаты: {error}")
        return

    print(f"Результаты записаны: {leaders_path.name}, {selected_path.name}")


if __name__ == "__main__":
    main()