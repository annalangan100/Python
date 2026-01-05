class Queue():

    def __init__(self):
        self.queue = []

    def enqueue(self, item):
        self.queue.append(item)

    def dequeue(self):
        return self.queue.pop(0)

    def first(self):
        return self.queue[0]

    def is_empty(self):
        return len(self.queue) == 0

    def __len__(self):
        return len(self.queue)

def binary_numbers(n):

    q = Queue()
    q.enqueue("1")
    result = []

    for i in range(n):
        front = q.dequeue()
        result.append(front)
        q.enqueue(front + "0")
        q.enqueue(front + "1")
    return result

print(binary_numbers(16))
