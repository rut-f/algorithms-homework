import random
import string

def find_min(a, key):
    if not a:
        raise ValueError("הרשימה ריקה")

    min_item = a[0]
    max_item = a[0]

    for item in a[1:]:
        if key(item) < key(min_item):
            min_item = item
        if key(item) > key(max_item):
            max_item = item

    return min_item, max_item


def create_random_tuples(n, k, types):
    """
    יוצר רשימה של n tuples באורך k, עם טיפוסים לפי הרשימה types.
    לדוגמה: [int, float, str]
    """
    result = []
    for _ in range(n):
        tup = []
        for t in types:
            if t == int:
                tup.append(random.randint(1, 1000))
            elif t == float:
                tup.append(random.uniform(0, 100))
            elif t == str:
                tup.append(''.join(random.choices(string.ascii_letters, k=5)))
        result.append(tuple(tup))
    return result


if __name__ == "__main__":
    tuples_list = create_random_tuples(100, 3, [int, float, str])

    min_val, max_val = find_min(tuples_list, key=lambda x: x[2])

    print("min=", min_val[2])
    print("max=", max_val[2])