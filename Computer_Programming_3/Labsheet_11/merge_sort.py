
def merge(list):
    if len(list) <= 1:
        return list

    mid = len(list) // 2
    left = merge(list[:mid])
    right = merge(list[mid:])
    return merge_sort(left, right)

def merge_sort(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])

    return result

merge_sortList = [2, 16, 38, 42, 12, 3, 87, 22]
print(merge(merge_sortList))