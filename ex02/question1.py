def create_random_tuples(n, k, types=None):
    import random
    import string

    if types is None:
        types = [int] * k  # Default to int if no types provided

    if len(types) != k:
        raise ValueError("Length of types must be equal to k")

    def random_element(t):
        if t == int:
            return random.randint(0, 1000)
        elif t == float:
            return random.uniform(0.0, 1000.0)
        elif t == str:
            return ''.join(random.choices(string.ascii_letters + string.digits, k=5))
        else:
            raise ValueError(f"Unsupported type: {t}")

    result = []
    for _ in range(n):
        tuple_elements = tuple(random_element(t) for t in types)
        result.append(tuple_elements)

    return result


if __name__ == "__main__":
    # יצירת רשימה של tuples עם טיפוסים [int, float, str]
    tuples_list = create_random_tuples(10, 3, [int, float, str])

    print("רשימה מקורית:")
    for t in tuples_list:
        print(t)

    # מיון לפי הרכיב הראשון (int)
    sorted_by_int = sorted(tuples_list, key=lambda x: x[0])
    print("\nמיון לפי int:")
    for t in sorted_by_int:
        print(t)

    # מיון לפי הרכיב השני (float)
    sorted_by_float = sorted(tuples_list, key=lambda x: x[1])
    print("\nמיון לפי float:")
    for t in sorted_by_float:
        print(t)

    # מיון לפי הרכיב השלישי (str)
    sorted_by_str = sorted(tuples_list, key=lambda x: x[2])
    print("\nמיון לפי str:")
    for t in sorted_by_str:
        print(t)