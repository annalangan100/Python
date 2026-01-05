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

def sequence(sequence):

    stack = Stack()
    output = []
    for char in sequence:
        if char.isalpha():
            stack.push(char)
        else:
            output.append(stack.pop())
    return ''.join(output)

print(sequence('EAS*Y*QUE***ST***IO*N***'))