def bubbleSort(arr):
    arr = arr.copy()
    leng = len(arr)

    for i in range(leng-1):
        swapped = False
        for item in range(leng - i - 1):
            if arr[item] > arr[item + 1]:
                arr[item], arr[item + 1] = arr[item + 1], arr[item]
                swapped = True
            if not swapped:
                break
    return arr


import random; data = [random.randint(0, 1000) for _ in range(100)]
print("unsorted data:", data)
bubbleSort(data)
print("\nsorted data: ", data)