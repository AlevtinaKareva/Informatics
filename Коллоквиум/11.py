import numpy as np


def fibonacci(n):
    Q = np.array([[1, 1],
                  [1, 0]], dtype=object)
    Qn = np.linalg.matrix_power(Q, n)
    return Qn[1][0]
print(fibonacci(6))


def multiply_matrix(A, B):
    result = [[0, 0],
              [0, 0]]
    for i in range(2):
        for j in range(2):
            result[i][j] = A[i][0] * B[0][j] + A[i][1] * B[1][j]
    return result


def matrix_power(matrix, exponent):
    result = [[1, 0],
              [0, 1]]
    base = matrix
    while exponent > 0:
        if exponent % 2 == 1:
            result = multiply_matrix(result, base)
        base = multiply_matrix(base, base)
        exponent //= 2
    return result


def fibonacci(n):
    Q = [[1, 1],
         [1, 0]]
    Qn = matrix_power(Q, n))
    return Qn[1][0]

