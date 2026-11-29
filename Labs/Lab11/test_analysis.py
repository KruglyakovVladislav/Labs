import json
from pathlib import Path
from tempfile import TemporaryDirectory

from analysis import validate_todos, completion_counts, top_users, select_tasks

SAMPLE = [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
    {"id": 3, "userId": 10, "title": "Строки", "completed": True},
    {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
    {"id": 5, "userId": 5, "title": "Списки", "completed": True},
]

assert completion_counts(SAMPLE) == {5: 2, 10: 2}
assert top_users(completion_counts(SAMPLE)) == [5, 10]
print("OK количества и лидеры")

assert completion_counts([]) == {}
assert top_users({}) == []
print("OK пустой список")

no_done = [
    {"id": 1, "userId": 5, "title": "Циклы", "completed": False},
    {"id": 2, "userId": 10, "title": "Строки", "completed": False},
]
counts = completion_counts(no_done)
assert counts == {5: 0, 10: 0}
assert top_users(counts) == []
print("OK только completed=false")

single = SAMPLE + [{"id": 6, "userId": 7, "title": "Доп", "completed": True}]
counts = completion_counts(single)
assert counts[7] == 1
assert top_users(counts) == [5, 10]

single_leader = [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    {"id": 2, "userId": 10, "title": "Строки", "completed": False},
]
assert top_users(completion_counts(single_leader)) == [5]
print("OK единственный лидер")

tie = [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    {"id": 2, "userId": 10, "title": "Строки", "completed": True},
]
assert top_users(completion_counts(tie)) == [5, 10]
print("OK несколько лидеров")

assert [t["id"] for t in select_tasks(SAMPLE, 5, None)] == [1, 5]
assert [t["id"] for t in select_tasks(SAMPLE, 10, None)] == [3]

assert select_tasks(SAMPLE, 999, None) == []

evens_only = [
    {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
    {"id": 4, "userId": 5, "title": "Файлы", "completed": True},
]
assert select_tasks(evens_only, 5, None) == []
print("OK вариант: [1, 5], неизвестный → [], без совпадений → []")

assert SAMPLE == [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
    {"id": 3, "userId": 10, "title": "Строки", "completed": True},
    {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
    {"id": 5, "userId": 5, "title": "Списки", "completed": True},
]
print("OK исходные записи не изменены")

def expect_value_error(data, label):
    try:
        validate_todos(data)
    except ValueError:
        pass
    else:
        assert False, f"Ошибка не обнаружена: {label}"

expect_value_error({"id": 1}, "объект вместо списка")
expect_value_error([{"id": 1, "userId": 5, "title": "Ввод", "completed": True},
                    {"id": 1, "userId": 5, "title": "Дубль", "completed": False}],
                   "повторный id")
expect_value_error([{"id": 1, "title": "Ввод", "completed": True}],
                   "отсутствующий userId")
expect_value_error([{"id": 1, "userId": 5, "title": "Ввод", "completed": "false"}],
                   'completed="false"')
expect_value_error([{"id": True, "userId": 5, "title": "Ввод", "completed": True}],
                   "id=true")
print("OK пять ошибок структуры дают ValueError")
with TemporaryDirectory() as directory:
    path = Path(directory) / "selected.json"
    selection = select_tasks(SAMPLE, 5, None)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(selection, file, ensure_ascii=False, indent=2)
    with open(path, "r", encoding="utf-8") as file:
        restored = json.load(file)
    assert restored == selection
print("OK запись и чтение JSON возвращают ту же структуру")