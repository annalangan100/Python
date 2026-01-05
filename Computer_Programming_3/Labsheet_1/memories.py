class Memories():
    def __init__(self, **kwargs):
        self.attributes = kwargs

    def remember(self, key):
        return self.attributes.get(key,False)

person1 = Memories(name='Tom', age=32, salary=50000)
print(person1.remember('salary'))  # ➞ 50000
print(person1.remember('email'))
