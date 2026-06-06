# Christopher A. Lee
# ENBC 322
# Dr. Kyunghun Lee
# Homework 2
# 10/03/2025

# Problem 1
def merge_sorted_arrays(arr1, arr2):
    # Initializations
    total_len = len(arr1) + len(arr2)
    temp = []

    # Two pointer technique is used in order to iterate through both lists 
    p1 = 0
    p2 = 0
    for i in range(total_len - 1):
        # Conditions used to identify which number from both sorted arrays given is larger
        # at the current pointers. If the current pointer number is smaller, the pointer
        # is increase by one to reference the next value from the array. If both numbers
        # are equal, the number from the first passed array is referenced.
        if arr1[p1] < arr2[p2]:
            temp.append(arr1[p1])
            p1 += 1
        elif arr1[p1] > arr2[p2]:
            temp.append(arr2[p2])
            p2 += 1
        else:
            temp.append(arr1[p1])
            p1 += 1
        if p1 == len(arr1) or p2 == len(arr2):
            break
    # Condition used as an edge case where if the last number is reached, the previous
    # for loop will not work due to number being out of bounds.
    if p1 == len(arr1):
        temp += arr2[p2:]
    elif p2 == len(arr2):
        temp += arr1[p1:]
    return temp

arr1 = [1, 3, 5, 7, 9, 11, 13, 15, 17, 20, 30, 50, 100, 110, 120, 130, 150]
arr2 = [2, 4, 6, 20, 50, 100]
print(merge_sorted_arrays(arr1, arr2))

# Problem 2
def merge_sort(arr):
    # Base case to return the array if there is only one value remaining
    if len(arr) <= 1:
        return arr
    
    # Divides the array passed into two pieces 
    middle = len(arr) // 2
    left = arr[:middle]
    right = arr[middle:]
    
    # The array is recusively passed back into this function in order 
    # to divide all elements by themselves so that they can be sorted 
    # after being returned
    sorted_left = merge_sort(left)
    sorted_right = merge_sort(right)
    
    # This returns the two arrays that have already been sorted from lowest
    # to greatest since the elements have been broken down to themselves
    return merge_sorted_arrays(sorted_left, sorted_right)

arr = [38, 27, 43, 3, 9, 82, 10, 2, 4, 6, 20, 50, 50, 100, 110, 120, 130, 150]
print(merge_sort(arr))