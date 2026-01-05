def multiply(n, m):
    if m == 0:
        return 0
    elif m < 0:
        return -multiply(n, -m)
    else:
        return n + multiply(n, m - 1)
print(multiply(10,2))