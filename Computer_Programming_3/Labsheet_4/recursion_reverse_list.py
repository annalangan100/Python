def reverse_list(list):
    if len(list) <= 1:
        return(list)
    return reverse_list(list[1:]) + [list[0]]
print(reverse_list([1, 2, 3, 4]))