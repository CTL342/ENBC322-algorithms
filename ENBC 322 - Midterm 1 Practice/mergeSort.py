arr = [3, 7, 2, 9, 8, 7, 10, 10, 3, 6, 20, 15, 15]

def mergesort(temp):
    if len(temp) <= 1:
        return temp
    mid = len(temp) // 2
    left = mergesort(temp[:mid])
    right = mergesort(temp[mid:])

    p1 = 0
    p2 = 0
    new_array = []

    for i in range(len(left) + len(right)):
        if left[p1] <= right[p2]:
            new_array.append(left[p1])
            p1 += 1
        else:
            new_array.append(right[p2])
            p2 += 1
        if p1 == len(left) or p2 == len(right):
            break
    
    if(p1 == len(left)):
        new_array += right[p2:]
    elif(p2 == len(right)):
        new_array += left[p1:]
    return new_array

print(mergesort(arr))