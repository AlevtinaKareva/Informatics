def buble_sort(arr, key=None, comparator = lambda x, y: x<y):
    n = len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if key is None:
                if comparator([j+1],[j]):
                    arr[j], arr[j+1] = arr[j+1], arr[j]
            else:
                if comparator(key(arr[j + 1]), key(arr[j])):
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr
a = ['bca', 'a', 'ta', 'ab', 'abcd']
print(buble_sort(a, key = lambda x: len(x), comparator = lambda x, y: x>y))

def insertion_sort(arr):
    n = len(arr)
    for i in range(1, n):
        tmp = arr[i]
        j = i-1
        while tmp < arr[j] and j>=0:
            arr[j], arr[j+1] = arr[j+1], arr[j]
            j -= 1
    return arr
a = [5, 2, 3, 1, 6, 8, 4]
print(insertion_sort(a))

def choise_sort(arr):
    n = len(arr)
    for i in range(n):
        min = float('+inf')
        j_min = None
        for j in range(i, n):
            if arr[j] < min:
                min = arr[j]
                j_min = j
        arr[i], arr[j_min] = arr[j_min], arr[i]
    return arr
a = [5, 2, 3, 1, 6, 8, 4]
print(choise_sort(a))

class Stack:
    def __init__(self):
        self.array = []
    def push(self, x):
        self.array.append(x)

    def pop(self):
        return self.array.pop(x)

    def top(self):
        if self.array:
            return self.array[-1]
        else:
            return None
A = Stack
A.push(5)
A.push(3)
A.pop()
print(A.top())