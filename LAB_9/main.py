from table import row_sums, column_sums, diagonal_pattern, transform


def print_matrix(matrix):
    for row in matrix:
        print(*row)


def read_matrix():
    rows = int(input("Количество строк: "))
    cols = int(input("Количество столбцов: "))

    matrix = []
    for _ in range(rows):
        row = [int(x) for x in input("Строка: ").split()]
        while len(row) != cols:
            print(f"Нужно ровно {cols} чисел")
            row = [int(x) for x in input("Повторите строку: ").split()]
        matrix.append(row)

    return matrix


def main():
    matrix = read_matrix()

    print("Суммы строк:", row_sums(matrix))
    print("Суммы столбцов:", column_sums(matrix))

    size = int(input("Размер узора: "))
    while size < 1:
        print("Размер должен быть >= 1")
        size = int(input("Размер узора: "))

    pattern = diagonal_pattern(size)
    print("Узор:")
    print_matrix(pattern)

    new_matrix = transform(matrix)
    print("Исходная таблица:")
    print_matrix(matrix)
    print("Новая таблица:")
    print_matrix(new_matrix)


if __name__ == "__main__":
    main()