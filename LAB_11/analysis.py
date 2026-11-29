def validate_todos(data):
    if type(data) is not list:
        raise ValueError("Корень JSON должен быть списком")

    seen_ids = set()

    for i, item in enumerate(data, start=1):
        if type(item) is not dict:
            raise ValueError(f"Элемент {i}: должен быть объектом")

        # наличие ключей
        for key in ("id", "userId", "title", "completed"):
            if key not in item:
                raise ValueError(f"Элемент {i}: нет ключа '{key}'")

        task_id = item["id"]
        user_id = item["userId"]
        title = item["title"]
        completed = item["completed"]

        if type(task_id) is not int or task_id <= 0:
            raise ValueError(f"Элемент {i}: id должен быть положительным целым")
        if task_id in seen_ids:
            raise ValueError(f"Элемент {i}: id должен быть уникальным")
        seen_ids.add(task_id)

        if type(user_id) is not int or user_id <= 0:
            raise ValueError(f"Элемент {i}: userId должен быть положительным целым")

        if type(title) is not str or title == "":
            raise ValueError(f"Элемент {i}: title должен быть непустой строкой")

        if type(completed) is not bool:
            raise ValueError(f"Элемент {i}: completed должен быть bool")


def completion_counts(todos):
    counts = {}

    # сначала добавим всех пользователей с 0
    for task in todos:
        uid = task["userId"]
        if uid not in counts:
            counts[uid] = 0

    # посчитаем completed
    for task in todos:
        if task["completed"]:
            counts[task["userId"]] += 1

    return counts


def top_users(counts):
    if counts == {}:
        return []

    m = max(counts.values())
    if m == 0:
        return []

    res = []
    for uid, c in counts.items():
        if c == m:
            res.append(uid)

    return sorted(res)


def leader_task_ids(todos, leaders):
    leader_set = set(leaders)
    res = []
    for task in todos:
        if task["completed"] and task["userId"] in leader_set:
            res.append(task["id"])
    return res


def select_tasks(todos, user_id, parameter=None):
    # вариант 10: длина названия не меньше порога
    res = []
    for task in todos:
        if task["userId"] == user_id and len(task["title"]) >= parameter:
            res.append(task)
    return res