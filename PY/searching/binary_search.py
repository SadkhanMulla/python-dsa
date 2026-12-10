def binary_search(arr, num):
    start = 0
    end = len(arr)-1

    while start <= end:
        mid = ( start + end ) // 2

        if arr[mid] == num:
            return mid
        elif arr[mid] < num:
            start = mid+1
        else:
            end = mid-1
    return -1

print(binary_search([1, 2, 3, 4, 5], 5))