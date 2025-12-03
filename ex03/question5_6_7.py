#5----------
def max_heapify(arr, i, heap_size, key=lambda x: x):
    #  אינדקסי הילדים
    left = 2 * i + 1
    right = 2 * i + 2
    # נניח שהגדול ביותר הוא i
    largest = i
    # בדיקה מול ילד שמאלי
    if left < heap_size and key(arr[left]) > key(arr[largest]):
        largest = left
    # בדיקה מול ילד ימני
    if right < heap_size and key(arr[right]) > key(arr[largest]):
        largest = right
    # אם אחד הילדים גדול יותר מהאבא
    if largest != i:
        # החלפה
        arr[i], arr[largest] = arr[largest], arr[i]
        # קריאה רקורסיבית כדי להמשיך לסדר את תת-העץ
        max_heapify(arr, largest, heap_size, key)

#6----------
def build_max_heap(arr, key=lambda x: x):
    n = len(arr)
    # מתחילים מהאיבר האחרון שאינו עלה
    for i in range(n // 2 - 1, -1, -1):
        max_heapify(arr, i, n, key)

#7----------        
def heap_sort(arr, key=lambda x: x):
    n = len(arr)
    #  בניית ערימת מקסימום
    build_max_heap(arr, key) 
    #  חילוץ מקסימום והחלפה עם סוף הערימה
    for i in range(n - 1, 0, -1):
        # החלפה בין השורש לאיבר האחרון
        arr[0], arr[i] = arr[i], arr[0]
        # שמירה על תנאי ערימת מקסימום עבור הערימה המצומצמת
        max_heapify(arr, 0, i, key) 
    return arr