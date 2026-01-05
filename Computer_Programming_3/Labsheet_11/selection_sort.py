def selection_sort(list):
    n = len(list)
    for i in range(n):
        min_index = i
        for j in range(i+1, n):
            if list[j] < list[min_index]:
                min_index = j
        list[i], list[min_index] = list[min_index], list[i]
    return list


selection_sortList = [52, 18, 57, 98, 34, 16, 23, 39, 7]
print(selection_sort(selection_sortList))