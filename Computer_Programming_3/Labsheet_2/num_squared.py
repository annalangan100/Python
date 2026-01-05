squared_list = []
def num_squared(numbers):
    for num in numbers:
        new_num = num ** 2
        squared_list.append(new_num)
    return squared_list

print(num_squared([1,5,7,8]))
