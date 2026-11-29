from pathlib import Path
import json
from logic import ( # type: ignore
    add_record,
    find_records,
    set_completed,
    delete_record,
    statistics,
)
from storage import load_records, save_records # type: ignore


UNIT = "стр."


def read_nonempty(prompt):
    while True:
        s = input(prompt).strip()
        if s == "":
            print("Пустой ввод, повторите")
            continue
        return s


def read_nonnegative_int(prompt):
    while True:
        s = input(prompt)
        try:
            n = int(s)
        except ValueError:
            print("Нужно целое число")
            continue
        if n < 0:
            print("Должно быть >= 0")
            continue
        return n


def read_positive_int(prompt):
    while True:
        s = input(prompt)
        try:
            n = int(s)
        except ValueError:
            print("Нужно целое число")
            continue
        if n <= 0:
            print("Должно быть > 0")
            continue
        return n


def print_records(records):
    if not records:
        print("Нет записей")
        return
    for r in sorted(records, key=lambda x: x["id"]):
        status = "напечатан" if r["completed"] else "не напечатан"
        print(f"ID={r['id']} | {r['title']} | {r['category']} | {r['amount']} {UNIT} | {status}")


def main():
    path = Path(__file__).resolve().parent / "data.json"

    try:
        records = load_records(path)
        print("Данные загружены")
    except FileNotFoundError:
        records = []
        print("Файл data.json не найден, старт с пустого списка")
    except UnicodeError as e:
        print("Ошибка кодировки:", e)
        return
    except json.JSONDecodeError as e:
        print("Ошибка JSON:", e)
        return
    except ValueError as e:
        print("Ошибка структуры данных:", e)
        return
    except OSError as e:
        print("Ошибка доступа к файлу:", e)
        return

    while True:
        print("\n1.Показать 2.Добавить 3.Найти 4.Статус 5.Удалить 6.Статистика 7.Сохранить 0.Выход")
        cmd = input("Команда: ").strip()

        if cmd == "1":
            print_records(records)

        elif cmd == "2":
            title = read_nonempty("Название: ")
            category = read_nonempty("Категория: ")
            amount = read_nonnegative_int("Количество страниц: ")
            try:
                rec = add_record(records, title, category, amount)
                print("Добавлено, ID:", rec["id"])
            except ValueError as e:
                print("Ошибка:", e)

        elif cmd == "3":
            try:
                q = read_nonempty("Подстрока для поиска: ")
                found = find_records(records, q)
                if not found:
                    print("Ничего не найдено")
                else:
                    print_records(found)
            except ValueError as e:
                print("Ошибка:", e)

        elif cmd == "4":
            rid = read_positive_int("ID: ")
            state = input("1-выполнено, 0-не выполнено: ").strip()
            if state not in ("0", "1"):
                print("Неверное значение")
                continue
            ok = set_completed(records, rid, state == "1")
            if ok:
                print("Статус обновлён")
            else:
                print("ID не найден")

        elif cmd == "5":
            rid = read_positive_int("ID для удаления: ")
            confirm = input("Удалить? (да/нет): ").strip().lower()
            if confirm != "да":
                print("Удаление отменено")
                continue
            ok = delete_record(records, rid)
            if ok:
                print("Удалено")
            else:
                print("ID не найден")

        elif cmd == "6":
            st = statistics(records)
            print("Всего:", st["total"])
            print("Выполнено:", st["completed"])
            print("Не выполнено:", st["not_completed"])
            print("Сумма страниц:", st["amount_sum"])
            print("По категориям:")
            for c in sorted(st["by_category"]):
                print(c, st["by_category"][c])

        elif cmd == "7":
            try:
                save_records(path, records)
                print("Сохранено")
            except OSError as e:
                print("Ошибка сохранения:", e)
            except ValueError as e:
                print("Ошибка данных:", e)

        elif cmd == "0":
            while True:
                ans = input("Сохранить перед выходом? (да/нет): ").strip().lower()
                if ans == "да":
                    try:
                        save_records(path, records)
                        print("Сохранено. Выход.")
                        return
                    except OSError as e:
                        print("Ошибка сохранения:", e)
                        break
                    except ValueError as e:
                        print("Ошибка данных:", e)
                        break
                elif ans == "нет":
                    print("Выход без сохранения")
                    return
                else:
                    print("Введите да или нет")

        else:
            print("Неверная команда")


if __name__ == "__main__":
    main()