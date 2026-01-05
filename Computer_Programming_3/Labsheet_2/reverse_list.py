new_list = []
def changed_list(list_strings):
    for word in list_strings:
        new_word = word[::-1].upper()
        new_list.append(new_word)
    return new_list

print(changed_list(['abc','def','ghi','jkl']))
