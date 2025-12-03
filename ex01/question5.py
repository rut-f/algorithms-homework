import random
import string

def insertion_sort(a, key):
 
    for i in range(1, len(a)):
        current = a[i]
        j = i - 1
        while j >= 0 and key(a[j]) > key(current):
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = current
    return a


def generate_random_tuples(n=10):
    """יוצר רשימה של tuples אקראיים מסוג (int, float, str)."""
    result = []
    for _ in range(n):
        i = random.randint(1, 1000)
        f = random.uniform(0, 100)
        s = ''.join(random.choices(string.ascii_letters, k=5))
        result.append((i, f, s))
    return result


def main():
    # רשימה ראשונה - מיון לפי הפריט הראשון (int)
    data1 = generate_random_tuples(10)
    print("Original list 1:", data1)
    sorted1 = insertion_sort(data1[:], key=lambda x: x[0])
    print("Sorted by first element:", sorted1)
    print()

    # רשימה שנייה - מיון לפי הפריט השני (float)
    data2 = generate_random_tuples(10)
    print("Original list 2:", data2)
    sorted2 = insertion_sort(data2[:], key=lambda x: x[1])
    print("Sorted by second element:", sorted2)
    print()

    # רשימה שלישית - מיון לפי הפריט השלישי (string)
    data3 = generate_random_tuples(10)
    print("Original list 3:", data3)
    sorted3 = insertion_sort(data3[:], key=lambda x: x[2])
    print("Sorted by third element:", sorted3)


if __name__ == "__main__":
    main()