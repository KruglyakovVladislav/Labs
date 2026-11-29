#logic.py
def validate_records(records):
    if not isinstance(records, list):
        raise ValueError("Корень данных должен быть списком")
    seen_ids = set()
    for index, record in enumerate(records, start=1):
        prefix = f"Запись {index}: "
        if not isinstance(record, dict):
            raise ValueError(prefix + "запись должна быть словарём")

        for key in ("id", "title", "category", "amount", "completed"):
            if key not in record:
                raise ValueError(prefix + f"отсутствует ключ {key}")

        record_id = record["id"]
        if type(record_id) is not int or record_id <= 0:
            raise ValueError(prefix + "id должен быть положительным целым числом")
        if record_id in seen_ids:
            raise ValueError(prefix + f"повторяющийся id {record_id}")
        seen_ids.add(record_id)

        for key in ("title", "category"):
            value = record[key]
            if not isinstance(value, str) or not value.strip():
                raise ValueError(prefix + f"поле {key} должно быть непустой строкой")

        amount = record["amount"]
        if type(amount) is not int or amount < 0:
            raise ValueError(
                prefix + "amount должен быть целым числом не меньше нуля"
            )

        if type(record["completed"]) is not bool:
            raise ValueError(prefix + "completed должен быть логическим значением")

def next_id(records):
    return max((record["id"] for record in records), default=0) + 1

def add_record(records, title, category, amount):
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Название должно быть непустой строкой")
    if not isinstance(category, str) or not category.strip():
        raise ValueError("Категория должна быть непустой строкой")
    if type(amount) is not int or amount < 0:
        raise ValueError(
            "Количество участников должно быть целым числом не меньше нуля"
        )
    record = {
        "id": next_id(records),
        "title": title.strip(),
        "category": category.strip(),
        "amount": amount,
        "completed": False,
    }
    records.append(record)
    return record

def find_records(records, query):
    if not isinstance(query, str) or not query.strip():
        raise ValueError("Поисковый запрос не должен быть пустым")
    needle = query.strip().lower()
    return [
        record for record in records
        if needle in record["title"].lower()
    ]

def set_completed(records, record_id, completed):
    if type(completed) is not bool:
        raise ValueError("Статус должен быть логическим значением")
    for record in records:
        if record["id"] == record_id:
            record["completed"] = completed
            return True
    return False

def delete_record(records, record_id):
    for record in records:
        if record["id"] == record_id:
            records.remove(record)
            return True
    return False

def statistics(records):
    by_category = {}
    for record in records:
        category = record["category"]
        by_category[category] = by_category.get(category, 0) + record["amount"]
    return {
        "total": len(records),
        "completed": sum(1 for record in records if record["completed"]),
        "pending": sum(1 for record in records if not record["completed"]),
        "amount_total": sum(record["amount"] for record in records),
        "by_category": {
            category: by_category[category]
            for category in sorted(by_category)
        },
    }