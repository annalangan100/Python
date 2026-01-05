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

def rpn(s):

    stack = Stack()
    output = []
    for char in s:
        if char.isdigit():
            stack.push(int(char))
        else:
            op2 = stack.pop()
            op1 = stack.pop()
            if char == '+':
                stack.push(op1 + op2)
            elif char == '-':
                stack.push(op1 - op2)
            elif char == '*':
                stack.push(op1 * op2)
            elif char == '/':
                stack.push(op1 / op2)
            elif char == '^':
                stack.push(op1 ** op2)
    if stack.__len__() == 1:
        return stack.pop()
print(rpn("1432^*+147--+"))