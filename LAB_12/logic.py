def validate_records(records):
    if type(records) is not list:
        raise ValueError("Корень JSON должен быть списком")

    ids = set()
    for i, r in enumerate(records, start=1):
        if type(r) is not dict:
            raise ValueError(f"Элемент {i}: должен быть объектом")

        for k in ("id", "title", "category", "amount", "completed"):
            if k not in r:
                raise ValueError(f"Элемент {i}: нет ключа '{k}'")

        rid = r["id"]
        title = r["title"]
        category = r["category"]
        amount = r["amount"]
        completed = r["completed"]

        if type(rid) is not int or rid <= 0:
            raise ValueError(f"Элемент {i}: id должен быть положительным целым")
        if rid in ids:
            raise ValueError(f"Элемент {i}: id должен быть уникальным")
        ids.add(rid)

        if type(title) is not str or title.strip() == "":
            raise ValueError(f"Элемент {i}: title должен быть непустой строкой")
        if type(category) is not str or category.strip() == "":
            raise ValueError(f"Элемент {i}: category должен быть непустой строкой")

        if type(amount) is not int or amount < 0:
            raise ValueError(f"Элемент {i}: amount должен быть целым >= 0")

        if type(completed) is not bool:
            raise ValueError(f"Элемент {i}: completed должен быть bool")


def next_id(records):
    if not records:
        return 1
    return max(r["id"] for r in records) + 1


def add_record(records, title, category, amount):
    title = title.strip()
    category = category.strip()

    if title == "":
        raise ValueError("Пустое название")
    if category == "":
        raise ValueError("Пустая категория")
    if type(amount) is not int or amount < 0:
        raise ValueError("Количество должно быть целым >= 0")

    rec = {
        "id": next_id(records),
        "title": title,
        "category": category,
        "amount": amount,
        "completed": False,
    }
    records.append(rec)
    return rec


def find_records(records, query):
    q = query.strip().lower()
    if q == "":
        raise ValueError("Пустой запрос")
    return [r for r in records if q in r["title"].lower()]


def set_completed(records, record_id, completed):
    for r in records:
        if r["id"] == record_id:
            r["completed"] = completed
            return True
    return False


def delete_record(records, record_id):
    for i, r in enumerate(records):
        if r["id"] == record_id:
            records.pop(i)
            return True
    return False


def statistics(records):
    total = len(records)
    done = 0
    amount_sum = 0
    by_category = {}

    for r in records:
        if r["completed"]:
            done += 1
        amount_sum += r["amount"]

        c = r["category"].strip()
        by_category[c] = by_category.get(c, 0) + r["amount"]

    return {
        "total": total,
        "completed": done,
        "not_completed": total - done,
        "amount_sum": amount_sum,
        "by_category": by_category,
    }