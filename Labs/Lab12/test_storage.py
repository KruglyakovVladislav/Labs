import json
from pathlib import Path
from tempfile import TemporaryDirectory

from storage import load_records, save_records

SAMPLE = [
    {"id": 1, "title": "Каркассон", "category": "семейные", "amount": 4, "completed": True},
    {"id": 2, "title": "Колонизаторы", "category": "стратегии", "amount": 4, "completed": True},
    {"id": 3, "title": "Пандемия", "category": "кооперативные", "amount": 3, "completed": False},
    {"id": 4, "title": "Диксит", "category": "семейные", "amount": 5, "completed": False},
]

print("=== Запуск тестов storage ===")

with TemporaryDirectory() as directory:
    path = Path(directory) / "data.json"

    # Сохранение и повторное чтение: структура равна исходной
    saved_path = save_records(path, SAMPLE)
    assert saved_path == path
    restored = load_records(path)
    assert restored == SAMPLE
    print("OK сохранение и повторное чтение возвращают ту же структуру")

    # Кириллица сохранена читаемой, кодировка UTF-8
    text = path.read_text(encoding="utf-8")
    assert "Каркассон" in text and "\\u" not in text
    print("OK кириллица сохраняется в UTF-8")

    # Пустой список: сохраняется и читается как []
    empty_path = Path(directory) / "empty.json"
    save_records(empty_path, [])
    assert load_records(empty_path) == []
    print("OK пустой список")

    # Отсутствующий файл: FileNotFoundError передаётся вызывающему
    missing = Path(directory) / "нет_файла.json"
    try:
        load_records(missing)
    except FileNotFoundError:
        pass
    else:
        assert False, "Ошибка не обнаружена: отсутствующий файл"
    print("OK отсутствующий файл даёт FileNotFoundError")

    # Повреждённый JSON: JSONDecodeError передаётся вызывающему
    broken_path = Path(directory) / "broken.json"
    broken_path.write_text("[1, 2", encoding="utf-8")
    try:
        load_records(broken_path)
    except json.JSONDecodeError:
        pass
    else:
        assert False, "Ошибка не обнаружена: повреждённый JSON"
    print("OK повреждённый JSON даёт JSONDecodeError")

print("=== Все тесты storage пройдены! ===")