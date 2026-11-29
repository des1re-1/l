from pathlib import Path
from files_lab import read_matrix, selected_sum # type: ignore
from table import row_sums, column_sums # type: ignore


def read_positive_integer():
    while True:
        s = input("Введите положительное целое: ")
        try:
            n = int(s)
        except ValueError:
            print("Ошибка: не целое число")
            continue

        if n <= 0:
            print("Ошибка: должно быть больше нуля")
            continue

        return n


def main():
    # проверка задания 1
    # (можешь ввести: abc, 0, -2, 3)
    value = read_positive_integer()
    print("Принято:", value)

    folder = Path(__file__).resolve().parent
    source = folder / "matrix.txt"
    report = folder / "report.txt"

    try:
        matrix = read_matrix(source)

        rs = row_sums(matrix)
        cs = column_sums(matrix)
        sel = selected_sum(matrix)

        # ВАЖНО: report пишем только после успешного чтения и вычислений
        with open(report, "w", encoding="utf-8") as f:
            f.write("Суммы строк: " + " ".join(map(str, rs)) + "\n")
            f.write("Суммы столбцов: " + " ".join(map(str, cs)) + "\n")
            f.write("Результат варианта: " + str(sel) + "\n")

        print("Отчёт создан")

    except FileNotFoundError:
        print("Ошибка: файл matrix.txt не найден")
    except ValueError as e:
        print("Ошибка формата:", e)
    except UnicodeError:
        print("Ошибка: проблема с кодировкой файла")
    except OSError as e:
        print("Ошибка доступа к файлу:", e)


if __name__ == "__main__":
    main()