def partition_lomuto(arr, left, right, key=lambda x: x):
    pivot = arr[right]
    pivot_val = key(pivot)
    i = left

    for j in range(left, right):
        if key(arr[j]) <= pivot_val:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1

    arr[i], arr[right] = arr[right], arr[i]
    return i


def quick_kth(arr, left, right, k, key=lambda x: x):
    
    if left == right:
        return arr[left]

    pivot_index = partition_lomuto(arr, left, right, key)

    # כמה איברים יש בצד שמאל כולל הפיבוט
    count = pivot_index - left

    if k == count:
        return arr[pivot_index]
    elif k < count:
        return quick_kth(arr, left, pivot_index - 1, k, key)
    else:
        return quick_kth(arr, pivot_index + 1, right, k - count - 1, key)