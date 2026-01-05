def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

for n in range(2, 12, 2):
    print("Series sum for {} is {}".format(n, fibonacci(n)))

# This 0(2^n) as it each recursive call off n splits into 2 more cells, so the total number of calls becomes 2^n .e.g it grows exponentially.
