def better_hash(s):
    h = 0
    for ch in s:
        h = h * 31 + ord(ch)
    return h

def compress(hash_code, buckets):
    return hash_code % len(buckets)

def insert(s, buckets):
        code = better_hash(s)
        index = compress(code, buckets)
        buckets[index].append(s)

# Create 10 empty buckets
buckets = [[] for _ in range(100)]

# Insert some strings
insert('stop', buckets)
insert('tops', buckets)
insert('pots', buckets)
insert('spot', buckets)

print(buckets)