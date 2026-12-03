import random


def quickselect(nums: list[int], k: int) -> int:
    """k-й наименьший элемент, k начинается с 1."""
    if not 1 <= k <= len(nums):
        raise ValueError('k вне диапазона')

    arr = nums[:]           # не портим вход
    left, right = 0, len(arr) - 1
    target = k - 1          # переводим в индекс

    while True:
        if left == right:
            return arr[left]

        pivot_index = partition(arr, left, right)

        if pivot_index == target:
            return arr[pivot_index]
        elif pivot_index > target:
            right = pivot_index - 1
        else:
            left = pivot_index + 1


def partition(arr: list[int], left: int, right: int) -> int:
    """Разбиение Ломуто со случайным опорным элементом."""
    # случайный выбор защищает от вырожденных данных
    rand = random.randint(left, right)
    arr[rand], arr[right] = arr[right], arr[rand]

    pivot = arr[right]
    i = left

    for j in range(left, right):
        if arr[j] < pivot:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1

    arr[i], arr[right] = arr[right], arr[i]
    return i


nums = [3, 2, 1, 5, 6, 4]
print(quickselect(nums, 1))   # 1 — минимум
print(quickselect(nums, 3))   # 3
print(quickselect(nums, 6))   # 6 — максимум

# медиана
print(quickselect(nums, len(nums) // 2 + 1))   # 4