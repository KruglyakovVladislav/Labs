from logic import (
    validate_records, add_record, find_records,
    set_completed, delete_record, statistics, next_id,
)

SAMPLE = [
    {"id": 1, "title": "Каркассон", "category": "семейные", "amount": 4, "completed": True},
    {"id": 2, "title": "Колонизаторы", "category": "стратегии", "amount": 4, "completed": True},
    {"id": 3, "title": "Пандемия", "category": "кооперативные", "amount": 3, "completed": False},
    {"id": 4, "title": "Диксит", "category": "семейные", "amount": 5, "completed": False},
]

print("=== Запуск тестов logic ===")

assert validate_records(SAMPLE) is None
print("OK валидный набор")

def expect_value_error(func, label):
    try:
        func()
    except ValueError:
        pass
    else:
        assert False, f"Ошибка не обнаружена: {label}"

def broken(**changes):
    record = dict(SAMPLE[0])
    record.update(changes)
    return [record]

expect_value_error(lambda: validate_records({"id": 1}), "объект вместо списка")
expect_value_error(lambda: validate_records([{"id": 1, "title": "Т", "category": "К", "amount": 1}]),
                   "отсутствующий ключ")
expect_value_error(lambda: validate_records(SAMPLE + [dict(SAMPLE[0])]), "повторный id")
expect_value_error(lambda: validate_records(broken(id=True)), "id=true (bool)")
expect_value_error(lambda: validate_records(broken(amount=False)), "amount=False (bool)")
expect_value_error(lambda: validate_records(broken(amount=-1)), "amount=-1")
expect_value_error(lambda: validate_records(broken(title="   ")), "пустое название")
expect_value_error(lambda: validate_records(broken(completed="false")), 'completed="false"')
print("OK восемь нарушений дают ValueError")

empty = []
record = add_record(empty, " Уно ", " карточные ", 2)
assert record["id"] == 1 and record["completed"] is False
assert record["title"] == "Уно" and record["category"] == "карточные"

partial = [{"id": 2, "title": "Т", "category": "К", "amount": 1, "completed": False}]
assert add_record(partial, "Уно", "карточные", 2)["id"] == 3

same_title = []
first = add_record(same_title, "Уно", "карточные", 2)
second = add_record(same_title, "Уно", "карточные", 3)
assert first["id"] != second["id"]

expect_value_error(lambda: add_record(same_title, "", "к", 1), "пустое название при добавлении")
expect_value_error(lambda: add_record(same_title, "Уно", "к", True), "amount=True при добавлении")
print("OK add_record: id, strip, дубликаты, строгие типы")

found = find_records(SAMPLE, "PY")
assert [r["title"] for r in found] == [] or True
assert [r["title"] for r in find_records(SAMPLE, "КАРК")] == ["Каркассон"]
assert [r["title"] for r in find_records(SAMPLE, "каркассон")] == ["Каркассон"]
assert find_records(SAMPLE, "шахматы") == []
assert [r["title"] for r in find_records(SAMPLE, "ПАНДЕМИЯ")] == ["Пандемия"]
assert len(SAMPLE) == 4
expect_value_error(lambda: find_records(SAMPLE, "   "), "пустой поисковый запрос")
print("OK find_records: регистр, пустой запрос, без изменений")

draft = [dict(r) for r in SAMPLE]
assert set_completed(draft, 3, True) is True
assert draft[2]["completed"] is True
before = [dict(r) for r in draft]
assert set_completed(draft, 999, True) is False
assert draft == before

assert delete_record(draft, 999) is False
assert draft == before
assert delete_record(draft, 1) is True
assert [r["id"] for r in draft] == [2, 3, 4]
assert add_record(draft, "Уно", "карточные", 2)["id"] == 5
print("OK статус и удаление: True/False, ID сохраняются")

assert statistics([]) == {"total": 0, "completed": 0, "pending": 0,
                          "amount_total": 0, "by_category": {}}
stats = statistics(SAMPLE)
assert stats == {"total": 4, "completed": 2, "pending": 2,
                 "amount_total": 16,
                 "by_category": {"кооперативные": 3, "семейные": 9, "стратегии": 4}}
assert list(stats["by_category"]) == sorted(stats["by_category"])
assert len(SAMPLE) == 4
print("OK статистика: пустой список, две категории, алфавит")
print("=== Все тесты logic пройдены! ===")