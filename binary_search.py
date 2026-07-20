def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:

        mid = (left + right) // 2

        if arr[mid] == target:
            return mid

        elif target > arr[mid]:
            left = mid + 1

        else:
            right = mid - 1
 
    return -1


arr = [3, 5, 6, 8, 9, 15, 18]
target = 15

result = binary_search(arr, target)

if result != -1:
    print("Element found at index", result)
else:
    print("Element not found")