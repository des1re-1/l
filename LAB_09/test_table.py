from table import row_sums, column_sums, diagonal_pattern, transform

# [[1,2,3],[4,5,6]]
m1 = [[1, 2, 3], [4, 5, 6]]
assert row_sums(m1) == [6, 15]
assert column_sums(m1) == [5, 7, 9]

# [[7]]
m2 = [[7]]
assert row_sums(m2) == [7]
assert column_sums(m2) == [7]
assert diagonal_pattern(1) == [[0]]

# [[1],[-1],[0]]
m3 = [[1], [-1], [0]]
assert row_sums(m3) == [1, -1, 0]
assert column_sums(m3) == [0]

# пустая матрица
assert row_sums([]) == []
assert column_sums([]) == []
assert transform([]) == []

# узор размера 3
assert diagonal_pattern(3) == [
    [0, 1, 1],
    [2, 0, 1],
    [2, 2, 0],
]

# вариант 10
base = [[-2, 0, 3], [4, -5, 6]]
result = transform(base)
assert result == [[-2, 0, 3], [4, 0, 0]]

# исходная матрица не меняется после изменения result
base_copy = [row.copy() for row in base]
result[0][0] = 999
assert base == base_copy

print("ok")