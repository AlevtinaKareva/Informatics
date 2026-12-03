def levenstein(s1, s2):
    n, m = len(s1), len(s2)
    if n>m:
        s1, s2 = s2, s1
        n, m = m, n
    current = range(n+1) #текущая строка таблицы
    for i in range(1, m+1):
        previous, current = current, [i] + [0]*n
        for j in range(1, n+1):
            add, delete, change = previous[j] + 1, current[j - 1] + 1, previous[j - 1]
            if s1[j-1] != s2[i-1]:
                change += 1
            current[j] = min(add, delete, change)
    return current[n]

s1 = 'кот'
s2 = 'скат'
print(levenstein(s1, s2))