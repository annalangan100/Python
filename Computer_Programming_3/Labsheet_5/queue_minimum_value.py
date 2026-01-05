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

    def reverse(self):
        if len(self.queue) <= 1:
            return
        first = self.dequeue()
        self.reverse()
        self.enqueue(first)

    def minimum_value(self):
        if len(self.queue) == 1:
            return self.queue[0]
        first = self.dequeue()
        min_rest = self.minimum_value()
        self.enqueue(first)
        if first < min_rest:
            return first
        else:
            return min_rest

Q = Queue()
Q.enqueue(4)
Q.enqueue(5)
Q.enqueue(6)
Q.enqueue(7)
Q.enqueue(8)

print(Q.queue)
print(Q.minimum_value())
print(Q.queue)
print(Q.reverse())
print(Q.queue)