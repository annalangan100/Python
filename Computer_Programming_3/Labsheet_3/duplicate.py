def has_duplicate_pairs(numbers):
    seen = set()
    for num in numbers:
        if num in seen:
            return True
        seen.add(num)
    return False



print(has_duplicate_pairs([1, 2, 3, 4, 5])) # No duplicates
print(has_duplicate_pairs([1, 2, 3, 2])) # 2 appears twice
print(has_duplicate_pairs([7, 7, 7, 7])) # All elements are duplicates