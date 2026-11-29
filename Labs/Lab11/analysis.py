def validate_todos(data):
    """
    Проверяет структуру набора задач.
    Корень — список; каждая запись — словарь с положительными целыми
    id и userId, непустой строкой title и логическим completed.
    Поле id уникально. Дополнительные ключи допустимы.
    При нарушении выбрасывает ValueError с пояснением.
    """
    if not isinstance(data, list):
        raise ValueError("Корень данных должен быть списком")

    seen_ids = set()
    for index, item in enumerate(data, start=1):
        prefix = f"Запись {index}: "
        if not isinstance(item, dict):
            raise ValueError(prefix + "запись должна быть словарём")

        for key in ("id", "userId"):
            value = item.get(key)
            if type(value) is not int or value <= 0:
                raise ValueError(
                    prefix + f"поле {key} должно быть положительным целым числом"
                )

        title = item.get("title")
        if not isinstance(title, str) or not title:
            raise ValueError(prefix + "поле title должно быть непустой строкой")

        if type(item.get("completed")) is not bool:
            raise ValueError(prefix + "поле completed должно быть логическим значением")

        if item["id"] in seen_ids:
            raise ValueError(prefix + f"повторяющийся id {item['id']}")
        seen_ids.add(item["id"])


def completion_counts(todos):
    """
    Словарь количества выполненных задач для всех пользователей,
    встречающихся в наборе, включая пользователей с нулём.
    """
    counts = {}
    for item in todos:
        user = item["userId"]
        if item["completed"]:
            counts[user] = counts.get(user, 0) + 1
        else:
            counts.setdefault(user, 0)
    return counts


def top_users(counts):
    """
    Отсортированный список идентификаторов с максимальным количеством
    выполненных задач. Для пустого словаря или максимума 0 — [].
    """
    if not counts:
        return []
    best = max(counts.values())
    if best == 0:
        return []
    return sorted(user for user, count in counts.items() if count == best)


def select_tasks(todos, user_id, parameter=None):
    """
    Индивидуальный вариант: задачи указанного пользователя с нечётным id.
    Дополнительный параметр для этого условия не нужен, поэтому None.
    Порядок записей сохраняется.
    """
    return [
        item for item in todos
        if item["userId"] == user_id and item["id"] % 2 == 1
    ]