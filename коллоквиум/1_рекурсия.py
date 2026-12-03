#факториал
def fact(x):
    if x == 0:
        return 1
    res = x * fact(x - 1)
    return res

#числа Фибоначчи
def fib(x):
    if x == 0:
        return 0
    elif x == 1:
        return 1
    else:
        return fib(x-1) + fib(x-2)

#быстрое возведение в степень
def bin_pow(a, n):
    if n == 0:
        return 1
    if n%2 == 0:
        return bin_pow(a, n//2)**2
    else:
        return bin_pow(a, n-1)*a


print(fact(5))
print(fib(7))
print(bin_pow(2, 10))