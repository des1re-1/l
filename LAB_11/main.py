import json
from pathlib import Path
from analysis import ( # type: ignore
    validate_todos,
    completion_counts,
    top_users,
    leader_task_ids,
    select_tasks,
)


def read_positive_int(prompt):
    while True:
        s = input(prompt)
        try:
            n = int(s)
        except ValueError:
            print("Ошибка: не целое число")
            continue
        if n <= 0:
            print("Ошибка: должно быть больше нуля")
            continue
        return n


def read_nonnegative_int(prompt):
    while True:
        s = input(prompt)
        try:
            n = int(s)
        except ValueError:
            print("Ошибка: не целое число")
            continue
        if n < 0:
            print("Ошибка: должно быть неотрицательное")
            continue
        return n


def main():
    folder = Path(__file__).resolve().parent
    input_path = folder / "todos.json"
    leaders_path = folder / "leaders.json"
    selected_path = folder / "selected.json"

    try:
        with open(input_path, "r", encoding="utf-8") as f:
            todos = json.load(f)

        validate_todos(todos)

        counts = completion_counts(todos)
        leaders = top_users(counts)
        ids = leader_task_ids(todos, leaders)

        # вариант 10
        user_id = read_positive_int("Введите user_id: ")
        threshold = read_nonnegative_int("Введите порог длины названия: ")
        selected = select_tasks(todos, user_id, threshold)

        # запись только после успешной проверки
        with open(leaders_path, "w", encoding="utf-8") as f:
            json.dump(ids, f, ensure_ascii=False, indent=2)

        with open(selected_path, "w", encoding="utf-8") as f:
            json.dump(selected, f, ensure_ascii=False, indent=2)

        print("Количество выполненных по пользователям:", counts)
        print("Лидеры:", leaders)
        print("ID задач лидеров:", ids)
        print("ID выбранных задач:", [t["id"] for t in selected])

    except FileNotFoundError:
        print("Ошибка: todos.json не найден")
    except UnicodeError:
        print("Ошибка: проблема с кодировкой файла")
    except json.JSONDecodeError as e:
        print("Ошибка JSON:", e)
    except ValueError as e:
        print("Ошибка структуры:", e)
    except OSError as e:
        print("Ошибка доступа к файлам:", e)


if __name__ == "__main__":
    main()