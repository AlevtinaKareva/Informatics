def quicksort(arr):
    if len(arr)<=1:
        return arr
    pivot = arr[len(arr)//2]
    left = [x in arr if x < pivot]
    middle = [x in arr if x = pivot]
    right = [x in arr if x > pivot]
    return quicksort(left)