def is_heteromecic(num):
    n = 0
    while n * (n + 1) <= num:
        if n * (n + 1) == num:
            return True
        n += 1
    return False

print(is_heteromecic(7))
