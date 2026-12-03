#число способов добраться в клетку с индексом n
'''n = int(input())
a = [None]*(n + 1)
a[0] = 1

for i in range(1, n+1):
    if i == 1:
        a[i] = a[0]
    else:
        a[i] = a[i-1] + a[i-2]
print(a[n])'''

#путь минимальной стоимости
n = int(input())
c = list(map(int, input().split()))
a = [None]*(n+1)
a[0] = c[0]

for i in range(1, n+1):
    if i == 1:
        a[i] = a[i-1] + c[i]
    elif i == 2:
        a[i] = min(a[i-1], a[i-2])+c[i]
    else:
        a[i] = min(a[i-1], a[i-2], a[i-3])+c[i]
print(a[n-1])