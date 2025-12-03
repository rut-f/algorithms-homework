def partition_two_pivots(a, key=lambda x: x):
 
    # נבחר את הראשון והאחרון כ-pivot
    pivot1, pivot2 = a[0], a[-1]

    # נוודא ש-pivot1 <= pivot2
    if key(pivot1) > key(pivot2):
        pivot1, pivot2 = pivot2, pivot1

    # מצביעים
    low = 0
    mid = 0
    high = len(a) - 1

    while mid <= high:
        if key(a[mid]) < key(pivot1):
            a[low], a[mid] = a[mid], a[low]
            low += 1
            mid += 1
        elif key(a[mid]) > key(pivot2):
            a[mid], a[high] = a[high], a[mid]
            high -= 1
        else:
            mid += 1
    return low, high