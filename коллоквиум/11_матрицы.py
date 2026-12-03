def multiply_2x2(a, b):
    return (
        (
            a[0][0]*b[0][0] + a[0][1]*b[1][0],
            a[0][0] * b[0][1] + a[0][1] * b[1][1],
        ),
        (
            a[1][0] * b[0][0] + a[1][1] * b[1][0],
            a[1][0] * b[0][1] + a[1][1] * b[1][1],
        ),
        )

def matrix_power(matrix, exponent):
    result = (
        (1, 0),
        (0, 1)
    )
    base = matrix
    while exponent>0:
        if exponent%2 == 1:
            result = multiply_2x2(result, base)
        base = multiply_2x2(base, base)
        exponent //= 2
    return result

def fibonacci(n):
    q = (
        (1, 1),
        (1, 0)
    )
    return matrix_power(q, n)[1][0]
print('F(50) =', fibonacci(50))