from analysis import validate_todos, completion_counts, top_users, leader_task_ids, select_tasks

todos = [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
    {"id": 3, "userId": 10, "title": "Строки", "completed": True},
    {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
    {"id": 5, "userId": 5, "title": "Списки", "completed": True},
]

# validate
validate_todos(todos)

# completion_counts, top_users
counts = completion_counts(todos)
assert counts == {5: 2, 10: 2}
assert top_users(counts) == [5, 10]
assert top_users({}) == []
assert top_users({1: 0, 2: 0}) == []

# задачи лидеров
assert leader_task_ids(todos, [5, 10]) == [1, 3, 4, 5]

# вариант 10: длина названия >= порога, user_id=5, порог=5 -> [2,5]
res = select_tasks(todos, 5, 5)
assert [x["id"] for x in res] == [2, 5]

# неизвестный пользователь
assert select_tasks(todos, 999, 3) == []

# исходные данные не меняются
copy_todos = [x.copy() for x in todos]
_ = select_tasks(todos, 5, 4)
assert todos == copy_todos

print("ok")