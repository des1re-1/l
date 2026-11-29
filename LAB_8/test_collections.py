from collections_lab import word_counts, common_topics, all_topics, totals_by_category, titles_in_category

assert word_counts("Python, python! SQL") == {"python": 2, "sql": 1}
assert word_counts("!!!") == {}

a = ["python", "sql", "python"]
b = ["sql", "git"]
assert common_topics(a, b) == ["sql"]
assert all_topics(a, b) == ["git", "python", "sql"]

assert common_topics([], b) == []
assert all_topics([], b) == ["git", "sql"]

records = [
    {"title": "A", "category": "основное", "amount": 4},
    {"title": "B", "category": "дополнительное", "amount": 2},
    {"title": "C", "category": "основное", "amount": 3},
]
copy_records = [x.copy() for x in records]

assert totals_by_category(records) == {"основное": 7, "дополнительное": 2}
assert titles_in_category(records, "основное") == ["A", "C"]
assert titles_in_category(records, "нет") == []
assert totals_by_category([]) == {}

assert records == copy_records

print("ok")