#א
def merge(a, b, key=lambda x: x):
    result = []
    i, j = 0, 0

    while i < len(a) and j < len(b):
        if key(a[i]) <= key(b[j]):
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1

    result.extend(a[i:])
    result.extend(b[j:])
    return result

#ב
from itertools import pairwise

def is_sorted(a, key=lambda x: x):
    return all(key(x) <= key(y) for x, y in pairwise(a))

def merge(a, b, key=lambda x: x):
   
    if not is_sorted(a, key) or not is_sorted(b, key):
        return None

    result = []
    i, j = 0, 0

    while i < len(a) and j < len(b):
        if key(a[i]) <= key(b[j]):
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1

    result.extend(a[i:])
    result.extend(b[j:])
    return result