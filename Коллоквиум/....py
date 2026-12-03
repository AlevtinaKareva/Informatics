def fib(x, cashe):
    if cashe[x] is not None:
        return cashe[x]
    if x == 0:
        cashe[x] = 0
        return 0
    if x == 1:
        cashe[x] = 1
        return 1
    else:
        cashe[x] = fib(x-1, cashe) + fib(x-2, cashe)
    return cashe[x]
x = 100
cashe = [None]*(x+1)
print(fib(x, cashe))