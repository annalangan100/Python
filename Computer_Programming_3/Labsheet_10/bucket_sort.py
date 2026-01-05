def basic_hash(s):
    total = 0
    for ch in s:
        total += ord(ch)
    return total

def compress(hash_code, buckets):
    return hash_code % len(buckets)

def insert(s, buckets):
    code = basic_hash(s)
    index = compress(code, buckets)
    buckets[index].append(s)

# Create 10 empty buckets
buckets = [[] for _ in range(10)]

# Insert some strings
insert('stop', buckets)
insert('tops', buckets)
insert('pots', buckets)
insert('spot', buckets)

print(buckets)