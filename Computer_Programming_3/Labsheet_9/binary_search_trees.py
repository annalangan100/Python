class Position:

    def __init__(self, key, value, parent=None):
        self.key = key
        self.value = value
        self.parent = parent
        self.left = None
        self.right = None

    def __repr__(self):
        return f"({self.key}, {self.value})"

class BinarySearchTree:

    def __init__(self):
        self.root = None

    def upsert(self, key, val):

        if not self.root:
            self.root = Position(key, val)
            return self.root
        current = self.root
        while True:
            if key == current.key:
                current.value = val
                return current
            elif key < current.key:
                if current.left is None:
                    current.left = Position(key, val, parent=current)
                    return current.left
                else:
                    current = current.left
            else:
                if current.right is None:
                    current.right = Position(key, val, parent=current)
                    return current.right
                else:
                    current = current.right

    def first(self):
        if self.root is None:
            return None
        current = self.root
        while current.left is not None:
            current = current.left
        return current

    def last(self):
        if self.root is None:
            return None
        current = self.root
        while current.right is not None:
            current = current.right
        return current

    def find(self, node, key):
        while node:
            if key == node.key:
                return node
            elif key < node.key:
                node = node.left
            else:
                node = node.right
        return node

    def before(self, key):
        if self.root is None or key is None:
            return None

        node = self.find(self.root, key)
        if node is None:
            return None

        if node.left:
            current = node.left
            while current.right:
                current = current.right
            return current

        current = node
        while current.parent and current == current.parent.left:
            current = current.parent
        return current.parent

    def after(self, key):
        if self.root is None or key is None:
            return None

        node = self.find(self.root, key)
        if node is None:
            return None

        if node.right:
            current = node.right
            while current.left:
                current = current.left
            return current

        current = node
        while current.parent and current == current.parent.right:
            current = current.parent
        return current.parent

    def in_order_using_before(self):
        result = []
        current = self.last()
        while current:
            result.insert(0, current)
            current = self.before(current.key)
        return result

    def in_order_using_after(self):
        result = []
        current = self.first()
        while current:
            result.insert(0, current)
            current = self.after(current.key)
        return result

    def delete(self, key):
        node = self.find(self.root, key)
        if node is None:
            return False

        if node.left is None and node.right is None:
            if node.parent is None:
                self.root = None
            elif node == node.parent.left:
                node.parent.left = None
            else:
                node.parent.right = None

        elif node.left is None or node.right is None:
            child = node.left if node.left else node.right
            if node.parent is None:
                self.root = child
            elif node == node.parent.left:
                node.parent.left = child
            else:
                node.parent.right = child
            child.parent = node.parent

        else:
            successor = self.after(node.key)
            if successor is None:
                return False

            node.key, node.value = successor.key, successor.value

            if successor.parent.left == successor:
                successor.parent.left = successor.right
            else:
                successor.parent.right = successor.right

            if successor.right:
                successor.right.parent = successor.parent

        return True


bst = BinarySearchTree()
bst.upsert(10, "TEN")
bst.upsert(5, "five")
bst.upsert(15, "fifteen")
bst.upsert(2, "two")
bst.upsert(7, "seven")
# updates root value
assert bst.root.value == "TEN"
assert bst.root.left.key == 5
assert bst.root.right.value == "fifteen"
print("smoke tests passed")

print(bst.first())
print(bst.last())

print(bst.before(2))
print(bst.before(5))
print(bst.before(10))

print(bst.after(2))
print(bst.after(5))
print(bst.after(15))


print([n.key for n in bst.in_order_using_before()])

print([n.key for n in bst.in_order_using_after()])


bst.delete(5)
print([n.key for n in bst.in_order_using_after()])
