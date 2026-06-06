arr = [2, 3, 3, 6, 7, 7, 8, 9, 10, 10, 15, 15, 20]

def binary_search(temp, value):
    start = 0
    end = len(temp) - 1

    while start <= end:
        mid = (start + end) // 2
        if temp[mid] == value:
            return mid
        if temp[mid] > value:
            end = mid - 1
        else:
            start = mid + 1
    return -1
        

print(binary_search(arr, 20))