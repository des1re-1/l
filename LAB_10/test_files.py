from pathlib import Path
from tempfile import TemporaryDirectory
from files_lab import read_matrix, selected_sum

# базовая проверка из условия
with TemporaryDirectory() as directory:
    path = Path(directory) / "matrix.txt"
    path.write_text("1 2\n7 -1\n", encoding="utf-8")
    assert read_matrix(path) == [[7, -1]]

# корректный пример
with TemporaryDirectory() as directory:
    path = Path(directory) / "matrix.txt"
    path.write_text("2 3\n1 -2 3\n4 0 -6\n", encoding="utf-8")
    m = read_matrix(path)
    assert m == [[1, -2, 3], [4, 0, -6]]
    assert selected_sum(m) == 5  # вариант 10: первый столбец 1 + 4

# пустой файл
with TemporaryDirectory() as directory:
    path = Path(directory) / "matrix.txt"
    path.write_text("", encoding="utf-8")
    try:
        read_matrix(path)
        assert False
    except ValueError:
        pass

# неверный заголовок
with TemporaryDirectory() as directory:
    path = Path(directory) / "matrix.txt"
    path.write_text("2 x\n1 2\n3 4\n", encoding="utf-8")
    try:
        read_matrix(path)
        assert False
    except ValueError:
        pass

# нечисловая ячейка
with TemporaryDirectory() as directory:
    path = Path(directory) / "matrix.txt"
    path.write_text("1 2\n7 a\n", encoding="utf-8")
    try:
        read_matrix(path)
        assert False
    except ValueError:
        pass

# неверное количество строк
with TemporaryDirectory() as directory:
    path = Path(directory) / "matrix.txt"
    path.write_text("2 2\n1 2\n", encoding="utf-8")
    try:
        read_matrix(path)
        assert False
    except ValueError:
        pass

print("ok")