class Deque():
    def __init__(self):
        self.deque = []

    def add_first(self, item):
        self.deque.insert(0, item)

    def add_last(self, item):
        self.deque.append(item)

    def delete_first(self):
        return self.deque.pop(0)

    def delete_last(self):
        return self.deque.pop(-1)

    def first(self):
        return self.deque[0]

    def last(self):
        return self.deque[-1]

    def is_empty(self):
        return self.deque == []

    def __len__(self):
        return len(self.deque)

def palindrome(s):

    s = s.lower()
    deque = Deque()
    for char in s:
        deque.add_last(char)
    while len(deque) > 1:
        first = deque.delete_first()
        last = deque.delete_last()
        if first != last:
            return False
    return True

print(palindrome("Navan"))