class Stack():

    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        return self.stack.pop()

    def top(self):
        return self.stack[-1]

    def is_empty(self):
        return len(self.stack) == 0

    def __len__(self):
        return len(self.stack)

def reverse(s):

    stack = Stack()
    output = []
    for char in s:
        stack.push(char)
    while not stack.is_empty():
        output.append(stack.pop())
    return ''.join(output)

print(reverse("hello"))