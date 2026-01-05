def histogram(numbers, char):
    for num in numbers:
        print(char * num)

histogram([6, 2, 15 , 3, 20 , 5], '=' )


#question6
def filter_star(rating_dict, star_count):
    result = {item: stars for item, stars in rating_dict.items() if len(stars) == star_count}

    if result:
        return result
    else:
        return 'No result found!'

print(filter_star({'Luxury Chocolates': '*****', 'Tasty Chocolates': '****', 'Big Chocolates': '*****', 'Generic Chocolates': '***'}, 4))
