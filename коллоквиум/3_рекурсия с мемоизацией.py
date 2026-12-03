#без мемоизации, долго, не считаются большие числа
def fib(x):
    if x == 0:
        return 0
    if x == 1:
        return 1
    else:
        return fib(x - 1) + (fib(x - 2))

#с мемоизацией
def fib_memo(x, cache):
    if cashe[x] is not None:
        return cashe[x]
    if x == 0:
        cashe[x] = 0
        return 0
    if x == 1:
        cashe[x] = 1
        return 1
    cashe[x] = fib_memo(x - 1, cashe) + fib_memo(x - 2, cashe)
    return cashe[x]
x = 10
print(fib(x))
cashe = [None]*(x + 1)
print(fib_memo(x, cashe))