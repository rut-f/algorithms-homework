#א
import heapq

def merge_sorted_lists(lists, key=lambda x: x):
    result = []
    heap = []

    # נכניס את האיבר הראשון מכל רשימה לערימה
    for i, lst in enumerate(lists):
        if lst:  # רק אם הרשימה לא ריקה
            heapq.heappush(heap, (key(lst[0]), i, 0, lst[0]))

    # נשלוף כל פעם את הקטן ביותר
    while heap:
        _, list_index, elem_index, value = heapq.heappop(heap)
        result.append(value)

        # אם יש איבר נוסף באותה רשימה, נכניס אותו לערימה
        if elem_index + 1 < len(lists[list_index]):
            next_value = lists[list_index][elem_index + 1]
            heapq.heappush(heap, (key(next_value), list_index, elem_index + 1, next_value))

    return result