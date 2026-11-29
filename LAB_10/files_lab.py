def read_matrix(path):
    text = path.read_text(encoding="utf-8")

    # Разбиваем на строки без \n
    lines = text.splitlines()

    if len(lines) == 0:
        raise ValueError("Строка 1: пустой файл")

    # Заголовок
    header = lines[0].split()
    if len(header) != 2:
        raise ValueError("Строка 1: ожидалось 2 числа (rows cols)")

    try:
        rows = int(header[0])
        cols = int(header[1])
    except ValueError:
        raise ValueError("Строка 1: заголовок должен содержать целые числа")

    if rows <= 0 or cols <= 0:
        raise ValueError("Строка 1: размеры должны быть больше нуля")

    # Проверяем количество строк данных
    data_lines = lines[1:]
    if len(data_lines) != rows:
        raise ValueError(f"Ожидалось {rows} строк данных, получено {len(data_lines)}")

    matrix = []
    for i, line in enumerate(data_lines, start=2):
        parts = line.split()
        if len(parts) != cols:
            raise ValueError(f"Строка {i}: ожидалось {cols} чисел, получено {len(parts)}")

        row = []
        for p in parts:
            try:
                row.append(int(p))
            except ValueError:
                raise ValueError(f"Строка {i}: нецелое значение '{p}'")
        matrix.append(row)

    return matrix


def selected_sum(matrix):
    # вариант 10: элементы первого столбца
    if matrix == []:
        return 0

    s = 0
    for row in matrix:
        s += row[0]
    return s