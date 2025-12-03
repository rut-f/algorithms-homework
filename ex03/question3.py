
    # א ההורה
def parent(i):
    return (i - 1) // 2
    # ב הבן השמאלי
def left(i):
    return 2 * i + 1
    # ג הבן הימני
def right(i):
    return 2 * i + 2
