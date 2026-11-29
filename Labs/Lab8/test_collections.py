from collections_lab import (
    word_counts,
    print_word_pairs,
    common_topics,
    all_topics,
    totals_by_category,
    titles_in_category,
    records,
)
assert word_counts("Python, python! SQL") == {"python": 2, "sql": 1}
assert word_counts("!!!") == {}
assert word_counts("") == {}
print("OK word_counts")
assert common_topics(["python", "sql", "python"], ["sql", "git"]) == ["sql"]
assert all_topics(["python", "sql", "python"], ["sql", "git"]) == ["git", "python", "sql"]
assert common_topics([], ["sql", "git"]) == []
assert all_topics([], ["sql", "git"]) == ["git", "sql"]
assert common_topics(["sql", "git"], []) == []
assert all_topics(["sql", "git"], []) == ["git", "sql"]
print("OK common_topics / all_topics")
assert totals_by_category(records) == {"стратегия": 8, "партии": 6, "вечеринка": 22}
assert totals_by_category([]) == {}
assert titles_in_category(records, "стратегия") == ["Каркассон", "Колонизаторы"]
assert titles_in_category(records, "кооператив") == []
assert titles_in_category([], "стратегия") == []
print("OK totals_by_category / titles_in_category")
original_copy = [record.copy() for record in records]
_ = totals_by_category(records)
_ = titles_in_category(records, "стратегия")
assert records == original_copy, "Исходные записи были изменены!"
print("OK неизменность исходных данных")