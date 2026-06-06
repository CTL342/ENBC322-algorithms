# Name: Christopher A. Lee
# Date: 09/24/2025
# Prof: Dr. Lee
# Course: Algorithms - ENBC 322

# Libraries
import math

# Problem 1:
def find_max(arr):
    # Stores first element of array
    max_num = arr[0]
    # Loop is used to iterate through entire array
    for num in arr:
        # If the current number is greater than maximum number already found, they are swapped
        if num > max_num:
            max_num = num
    # The maximum number from the array passed is returned
    return max_num

arr = [1, 5, 3, 9, 2]
print(find_max(arr))


# Problem 2:
# Addition of recursionNum is to account for the loss of positioning when the size of the array is cut
# in half. 
def binarySearch(target, arr, recursionNum):
    l = len(arr)

    # If statement is used to determine whether the length of the array is even or odd.
    if l % 2 == 0:
        # If the length of the array is odd, than the positions of the two middle numbers are stored
        pos1 = int((l / 2) - 1)
        pos2 = int(l / 2)

        # The following three scenarios are edge cases that return the position of the target if found
        # in the array based off of the two middle numbers. If the array is cut down enough where the 
        # length of the array is equal to two, than -1 is returned because the target number is not found
        # after evaluatng all values within the array
        if arr[pos1] == target:
            return pos1 + recursionNum
        if arr[pos2] == target:
            return pos2 + recursionNum
        if l == 2:
            return -1
        
        # If the target number is lower than the first middle number, than that half of the array is passed
        # along with the target number, and recursionNum variable to keep track of the position recursively.
        if target < arr[pos1]:
            return binarySearch(target, arr[:pos1], recursionNum)
        elif target > arr[pos2]:
            return binarySearch(target, arr[pos2:], recursionNum + pos2)
    # The same logic applies here except this time, the length of the array is odd and the middle element is 
    # used to pivot the search.
    else:
        pos = int(math.ceil(l / 2)) - 1

        if arr[pos] == target:
            return pos + recursionNum
        
        if l == 1:
            return -1

        if target < arr[pos]:
            return binarySearch(target, arr[:pos], recursionNum)
        elif target > arr[pos]:
            return binarySearch(target, arr[pos:], recursionNum + pos)

arr = [1, 2, 3, 4, 5, 6, 7, 8, 9] 
target = 4
print(binarySearch(target, arr, 0))