#сортировка пузырьком
def buble_sort(a):
    n = len(a)
    for i in range(n):
        for j in range(n-i-1):
            if a[j]>a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
a = [15, -6, 3, 14, -23, 3, 12]
buble_sort(a)
print(a)

#сортировка вставками
def insertion_sort(a):
    n = len(a)
    for i in range(1, n):
        for j in range(i, 0, -1):
            if a[j]<a[j-1]:
                a[j], a[j-1] = a[j-1], a[j]
b = [15, -6, 3, 14, -23, 3, 12]
insertion_sort(b)
print(b)

#сортировка выбором
def selection_sort(a):
    n = len(a)
    for i in range(n-1):
        k = i
        for j in range(i+1, n):
            if a[j]<a[k]:
                k = j
        a[k], a[i] = a[i], a[k]
c = [15, -6, 3, 14, -23, 3, 12]
selection_sort(c)
print(c)