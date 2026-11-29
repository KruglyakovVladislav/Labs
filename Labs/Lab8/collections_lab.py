#collections_lab.py
import string


# ------------------------------------------------------------------
# Задание 1. Частоты слов
# ------------------------------------------------------------------

def word_counts(text: str) -> dict:
    """
    Возвращает словарь: слово -> количество вхождений.
    - нижний регистр;
    - разбиение по пробельным символам;
    - удаление .,!?;: с краёв каждого слова;
    - пустые результаты пропускаются;
    - пустой текст даёт {}.
    """
    if not text:
        return {}

    counts = {}
    raw_words = text.lower().split()

    for w in raw_words:
        word = w.strip(string.punctuation)  # знаки убираем только с краёв
        if not word:
            continue
        counts[word] = counts.get(word, 0) + 1

    return counts


def print_word_pairs(counts: dict) -> None:
    """Отдельная функция: выводит пары «слово: количество» по алфавиту."""
    for word in sorted(counts):
        print(f"{word}: {counts[word]}")


# ------------------------------------------------------------------
# Задание 2. Учебные интересы (множества)
# ------------------------------------------------------------------

def common_topics(first, second):
    """Отсортированный список общих тем (пересечение множеств)."""
    return sorted(set(first) & set(second))


def all_topics(first, second):
    """Отсортированный список всех уникальных тем (объединение множеств)."""
    return sorted(set(first) | set(second))


# ------------------------------------------------------------------
# Задание 3. Запись и пара
# ------------------------------------------------------------------

def record_demo() -> None:
    """Создаёт запись, изменяет её, собирает пару и распаковывает её."""
    record = {"title": "Основы Python", "hours": 40}
    record["hours"] = 50            # замена значения по существующему ключу
    record["completed"] = False     # добавление нового ключа

    pair = (record["title"], record["hours"])
    name, hours_val = pair          # распаковка кортежа

    print(f"Пара: {name}, {hours_val}")
    print(f"Полная запись: {record}")


# ------------------------------------------------------------------
# Индивидуальный вариант: настольные игры, amount — количество игроков
# 6 записей, 3 категории, категория «вечеринка» повторяется
# ------------------------------------------------------------------

records = [
    {"title": "Каркассон", "category": "стратегия", "amount": 4},
    {"title": "Колонизаторы", "category": "стратегия", "amount": 4},
    {"title": "Манчкин", "category": "партии", "amount": 6},
    {"title": "Имаджинариум", "category": "вечеринка", "amount": 8},
    {"title": "Доббль", "category": "вечеринка", "amount": 6},
    {"title": "Кодовые имена", "category": "вечеринка", "amount": 8},
]


def totals_by_category(recs) -> dict:
    """
    Возвращает словарь: категория -> сумма amount.
    Входной список и словари внутри него не изменяются.
    """
    totals = {}
    for record in recs:
        category = record["category"]
        totals[category] = totals.get(category, 0) + record["amount"]
    return totals


def titles_in_category(recs, category) -> list:
    """
    Возвращает названия записей заданной категории в исходном порядке.
    Неизвестная категория даёт [].
    """
    result = []
    for record in recs:
        if record["category"] == category:
            result.append(record["title"])
    return result


# ------------------------------------------------------------------
# Интерактивный запуск модуля — только при прямом запуске файла
# ------------------------------------------------------------------

if __name__ == "__main__":
    print("--- Частоты слов ---")
    print_word_pairs(word_counts("Python, python! SQL"))

    print("\n--- Учебные интересы ---")
    t1 = ["python", "sql", "python"]
    t2 = ["sql", "git"]
    print(f"Общие темы: {common_topics(t1, t2)}")
    print(f"Все темы: {all_topics(t1, t2)}")

    print("\n--- Запись и пара ---")
    record_demo()

    print("\n--- Сводка по категориям (алфавитный порядок) ---")
    totals = totals_by_category(records)
    for cat in sorted(totals):
        print(f"{cat}: {totals[cat]} игроков")

    user_category = input("\nВведите категорию для поиска: ").strip().lower()
    found = titles_in_category(records, user_category)
    if found:
        print(f"Найдено: {', '.join(found)}")
    else:
        print("В этой категории записей нет (результат — пустой список []).")