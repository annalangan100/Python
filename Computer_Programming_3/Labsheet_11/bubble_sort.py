def bubble_sort(list):
    n = len(list)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if list[j] > list[j + 1]:
                list[j], list[j + 1] = list[j + 1], list[j]
                swapped = True
        if not swapped:
            break
    return list

bubble_sortList = [52, 8, 56, 88, 36, 13, 23, 42, 15]
print(bubble_sort(bubble_sortList))