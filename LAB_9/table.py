def row_sums(matrix):
    if matrix == []:
        return []
    result = []
    for row in matrix:
        result.append(sum(row))
    return result


def column_sums(matrix):
    if matrix == []:
        return []
    cols = len(matrix[0])
    result = [0] * cols
    for row in matrix:
        for j in range(cols):
            result[j] += row[j]
    return result


def diagonal_pattern(size):
    matrix = []
    for i in range(size):
        row = []
        for j in range(size):
            if i == j:
                row.append(0)
            elif i < j:
                row.append(1)
            else:
                row.append(2)
        matrix.append(row)
    return matrix


def transform(matrix):
    # вариант 10: элементы с модулем больше 4 -> 0
    if matrix == []:
        return []

    result = []
    for row in matrix:
        new_row = []
        for x in row:
            if abs(x) > 4:
                new_row.append(0)
            else:
                new_row.append(x)
        result.append(new_row)

    return result