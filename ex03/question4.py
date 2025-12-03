def is_max_heap(arr, i=0, key=lambda x: x):
    n = len(arr)
    for idx in range(i + 1, n): 
        parent = (idx - 1) // 2
        if key(arr[idx]) > key(arr[parent]):
            return False
    return True
