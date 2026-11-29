from logic import ( # type: ignore
    validate_records, add_record, find_records,
    set_completed, delete_record, statistics
)

# пустой список
validate_records([])

records = [
    {"id": 1, "title": "Визитки", "category": "реклама", "amount": 120, "completed": False},
    {"id": 2, "title": "Буклет", "category": "реклама", "amount": 40, "completed": True},
    {"id": 3, "title": "Договор", "category": "документы", "amount": 10, "completed": False},
]

validate_records(records)

# повтор названий разрешён
r = add_record(records, "Буклет", "полиграфия", 20)
assert r["id"] == 4

# поиск без учёта регистра
res = find_records(records, "БУК")
assert len(res) == 2

# неизвестный id для статуса
assert set_completed(records, 999, True) is False
assert set_completed(records, 1, True) is True

# удаление
assert delete_record(records, 999) is False
assert delete_record(records, 2) is True

# статистика по двум категориям
st = statistics(records)
assert st["total"] == len(records)
assert "реклама" in st["by_category"]
assert "документы" in st["by_category"]

print("ok")