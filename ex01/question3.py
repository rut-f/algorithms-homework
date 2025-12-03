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
    # Example usage
    tuples_list = create_random_tuples(10, 3, [int, float, str])
    for t in tuples_list:
        print(t)

#===============עיבוד=============

#סכום כל המספרים השלמים שמופיעים בכל הtuples
tuples_list = create_random_tuples(10, 3, [int, float, str])
total_ints = sum(t[0] for t in tuples_list)  # אם הראשון הוא int
print("סכום המספרים השלמים:", total_ints)  

#- ממוצע הערכים מהטיפוס float בכל הרשימה
avg_float = sum(t[1] for t in tuples_list) / len(tuples_list)
print("ממוצע הערכים הצפים:", avg_float)

#- סינון – להחזיר רק את ה‑tuples שבהם המספר הראשון גדול 100
filtered = [t for t in tuples_list if t[0] > 500]
print("tuples עם int גדול מ- 100:", filtered)
