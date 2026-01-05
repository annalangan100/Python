def quick_sort(list):
    if len(list) <= 1:
        return list
    pivot = list[-1]
    left = [x for x in list[:-1] if x < pivot]
    middle = [x for x in list if x == pivot]
    right = [x for x in list[:-1] if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)


quick_sortList = [33, 12, 57, 98, 34, 16, 23]
print(quick_sort(quick_sortList))