def reverse_length(s):
    if s == "":
        return 0
    else:
        return 1 + reverse_length(s[1:])

print(reverse_length("hello"))