import math

def log2(n):
    count = 0
    while n > 1:
        n /= 2
        count += 1
    return count

for n in range(2, 12, 2):
    custom_result = log2(n)
    math_result = math.log2(n)
    print(f"{custom_result}, {math_result:.0f}")