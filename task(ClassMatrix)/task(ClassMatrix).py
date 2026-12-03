class Matrix:
    def __init__(self, data=None, rows=None, cols=None): #данные либо размеры нулевой матрицы
        if data is not None:
            self.matrix = [list(row) for row in data]
        else:
            self.matrix = [[0 for i in range(cols)] for j in range(rows)]

    def __str__(self): #вывод матрицы в виде двумерного массива
        return str(self.matrix)

    def __getitem__(self, idx): #поиск по индексу
        return self.matrix[idx]

    def __setitem__(self, idx, value): #добавление
        self.matrix[idx] = value

    def __add__(self, other): #сложение матриц
        res = []
        for i in range(len(self.matrix)):
            row = []
            for j in range(len(self.matrix[0])):
                row.append(self.matrix[i][j] + other.matrix[i][j])
            res.append(row)
        return Matrix(res)

    def __mul__(self, other): #умножение матриц
        if isinstance(other, Matrix): #проверка, является ли other матрицей, если да, то умножение матриц
            rows_A = len(self.matrix)
            cols_A = len(self.matrix[0])
            rows_B = len(other.matrix)
            cols_B = len(other.matrix[0])
            res = [[0 for i in range(cols_B)] for j in range(rows_A)]

            for i in range(rows_A):
                for j in range(cols_B):
                    s = 0
                    for k in range(cols_A):
                        s += self.matrix[i][k] * other.matrix[k][j]
                    res[i][j] = s
            return Matrix(res)
        else: #если нет, то умножение матрицы на число
            res = [[x * other for x in row] for row in self.matrix]
            return Matrix(res)

    def __rmul__(self, other): #умножение матрицы на скаляр в другом порядке
        return self.__mul__(other)

    def det(self): #детерминант
        n = len(self.matrix)
        if n == 1: #базовые значения для рекурсии
            return self.matrix[0][0]
        if n == 2:
            return self.matrix[0][0] * self.matrix[1][1] - self.matrix[0][1] * self.matrix[1][0]
        determinant = 0
        for col in range(n): #цикл по столбцам
            sign = (-1) ** col
            minor_data = []
            for i in range(1, n):
                minor_row = []
                for j in range(n):
                    if j != col:
                        minor_row.append(self.matrix[i][j])
                minor_data.append(minor_row)
            minor = Matrix(minor_data)
            determinant += sign * self.matrix[0][col] * minor.det()

        return determinant

A = Matrix([[1, 2], [3, 4]])
B = Matrix([[5, 6], [7, 8]])
C = Matrix(rows=2, cols=3)

print(C)
print(A + B)
print(A * B)
print(2 * A)
print(A.det())
print(A[0][1])
A[0][0] = 10
print(A[0][0])