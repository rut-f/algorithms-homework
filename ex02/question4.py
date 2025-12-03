#א
def partition_lomuto(a, key=lambda x: x):

    pivot = a[-1]
    pivot_key = key(pivot)
    i = -1  

    for j in range(len(a) - 1):
        if key(a[j]) <= pivot_key:
            i += 1
            a[i], a[j] = a[j], a[i]

    # בסיום מעבירים את ה-pivot למקומו
    a[i + 1], a[-1] = a[-1], a[i + 1]
    return i + 1

#ב
def partition_hoare(a, key=lambda x: x):
   
    pivot = a[0]
    pivot_key = key(pivot)
    i = 0
    j = len(a) - 1

    while True:
        while key(a[i]) < pivot_key:
            i += 1
        while key(a[j]) > pivot_key:
            j -= 1
        if i >= j:
            return j
        a[i], a[j] = a[j], a[i]
        i += 1
        j -= 1
