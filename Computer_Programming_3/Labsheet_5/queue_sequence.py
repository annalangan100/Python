class Queue():

    def __init__(self):
        self.queue = []

    def enqueue(self, item):
        return self.queue.append(item)

    def dequeue(self):
        return self.queue.pop(0)

    def first(self):
        return self.queue[0]

    def is_empty(self):
        return len(self.queue) == 0

    def __len__(self):
        return len(self.queue)

def sequence(s):

    queue = Queue()
    output1 = []
    for char in s:
        if char.isalpha():
            queue.enqueue(char)
        else:
            output1.append(queue.dequeue())
    return ''.join(output1)

print(sequence('EAS*Y*QUE***ST***IO*N***'))