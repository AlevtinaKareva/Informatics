def lcs(a, b):
    n = len(a)
    m = len(b)
    d = [[0]*(m + 1) for i in range(n + 1)]

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                d[i][j] = d[i-1][j-1] +1
            else:
                d[i][j] = max(d[i-1][j], d[i][j-1])
    return d[-1][-1]

a = [7, 2, 9, 3, 1, 5, 9, 4]
b = [2, 8, 1, 3, 9, 7]
print(lcs(a, b))