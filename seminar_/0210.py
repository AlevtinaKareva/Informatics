def bin_search(arr, n):
    n = len(arr)
    if n == 1:
        if x == arr[0]:
            return True
        else:
            return False
    if x == arr[n//2]:
        return True
    elif x>arr[n//2]:
        return bin_search(arr[n//2+1:], x)
    elif x<arr[n//2]:
        return bin_search(arr[:n//2], x)
A = [1,3,5,7,8,9,10]
x = 7
print(bin_search(A, x))

def bin_search2(arr, n):
    n = len(arr)
    l = 0
    m = n//2
    r = n
    while arr[m] != x:
        if x < arr[m]:
            r = m
        else:
            l = m+1
        m = (r + l) // 2
        if r - l == 1 or arr[m] == x:
            break

    if arr[m] == x:
        #print(f'x is found at i = {m}')
        return m
    else:
        #print(f'x is not found')
        return m
print(bin_search2(A, x))

def LIS_n2(arr):
    n = len(arr)
    dp = [1 for i in range(n)]
    for i in range(1,n):
        max_dp = float('-inf')
        for j in range(0, i):
            if arr[j]<arr[i] and dp[j]>max_dp:
                    max_dp = dp[j]
        dp[i] = 1 + max_dp
    return max(dp)
arr = [1,2,3,4,5,6]
print(LIS_n2(arr))

def bin_search_LIS(arr, x):
    l = 0
    r = len(arr)
    while l < r:
        m = (l + r) // 2
        if arr[m] < x:
            l = m + 1
        else:
            r = m
    return l

def LIS_nlogn(arr):
    n = len(arr)
    dp = [float('inf') for i in range(n+1)]
    dp[0] = float('-inf')
    res = 0
    for x in arr:
        k = bin_search_LIS(dp, x)
        if dp[k - 1] < x < dp[k]:
            dp[k] = x
            res = max(res, k)

    return res

def fastpow(a, n):
    if n == 1:
        return a
    if n%2 == 0:
        return fastpow(a, n//2)**2
    else:
        return a*fastpow(a, n-1)
print(fastpow(10, 5))

class Vector_3D:
    def __init__(self, x=0, y=0, z=0):
        self.x = x
        self.y = y
        self.z = z
    def __str__(self):
        return f"({self.x}, {self.y}, {self.z})"
    def __add__(self, other):
        x_new = self.x + other.x
        y_new = self.y + other.y
        z_new = self.z + other.z
        return Vector_3D(x_new, y_new, z_new)
    def __mul__(self, other):
        if isinstance(other, Vector_3D):
            return self.x*other.x + self.y*other.y + self.z*other.z
v_1 = Vector_3D(1, 2, 9)
v_2 = Vector_3D(1, 2, 9)
s = 3*v_2
print(V)