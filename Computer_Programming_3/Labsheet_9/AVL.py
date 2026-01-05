
class TreeNode:

    def __init__(self, key, value, parent=None):
        self.parent = parent
        self.key = key
        self.value = value
        self.left = None
        self.right = None

    def __repr__(self):
        left_key = self.left.key if self.left else None
        right_key = self.right.key if self.right else None
        parent_key = self.parent.key if self.parent else None
        return f"key:{self.key}, value:{self.value}, left:{left_key}, right:{right_key}, parent:{parent_key}"

    def rotate_left(self):
        x = self
        y = x.right
        if y is None:
            return x

        x.right = y.right
        if y.left:
            y.left.parent = x

        y.left = x

        parent = x.parent
        y.parent = parent
        x.parent = y

        if parent:
            if parent.left is x:
                parent.left = y
            elif parent.right is x:
                parent.right = y
        return y

    def print_tree(node, level=0):
        if not node:
            return
        indent = " " * (4 * level)
        print(f"{indent}{node}")

        if node.left:
            TreeNode.print_tree(node.left, level + 1)

        if node.right:
            TreeNode.print_tree(node.right, level + 1)

root = TreeNode(10, '10_val')
node20 = TreeNode(20, '20_val', root)
root.right = node20
node30 = TreeNode(30, '30_val', node20)
node20.right = node30

print("before rotation:\n")
TreeNode.print_tree(root)

root = root.rotate_left()

print("after rotation:\n")
TreeNode.print_tree(root)