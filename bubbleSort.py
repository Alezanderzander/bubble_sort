import random

def bubbleSort(arr):
    arr = arr.copy()
    n = len(arr)

    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


data = [random.randint(0, 1000) for _ in range(100)]
print("unsorted data:", data)

sorted_data = bubbleSort(data)
print("\nsorted data: ", sorted_data)