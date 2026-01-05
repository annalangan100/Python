def insertion_sort(list):
    n = len(list)
    for i in range(1, n):
        key = list[i]
        j = i - 1
        while j >= 0 and list[j] > key:
            list[j + 1] = list[j]
            j -= 1
        list[j + 1] = key
    return list

insertion_sortList = [52, 18, 57, 78, 34, 16, 23, 42, 5]
print(insertion_sort(insertion_sortList))