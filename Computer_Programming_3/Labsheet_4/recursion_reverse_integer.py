def reverse_integer(n, result=0):
    if n == 0:
        return result
    else:
        last_digit = n % 10
        rest = n // 10
        return reverse_integer(rest, result * 10 + last_digit)
print(reverse_integer(123))