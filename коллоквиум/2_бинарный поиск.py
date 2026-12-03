def bin_search(a, x):
    left = 0
    right = len(a) - 1
    while left <= right:
        mid = (left + right)//2
        value = a[mid]

        if value == x:
            return mid
        elif value < x:
            left = mid + 1
        else:
            right = mid - 1
    return -1

a = [2, 5, 8, 12, 16, 23, 38, 56, 72]
print(bin_search(a, 9))
print(bin_search(a, 23))
print(bin_search([], 23))