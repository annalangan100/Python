
class TreeNode:

    def __init__(self, key, value, parent=None):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.parent = parent

    def __repr__(self):
        left_key = self.left.key if self.left else None
        right_key = self.right.key if self.right else None
        parent_key = self.parent.key if self.parent else None
        return f"key: {self.key}, value: {self.value}, left: {left_key}, right: {right_key}, parent: {parent_key}"

    def is_balanced(self):
        """
        A TREE IS BALANCED IF, FOR EVERY NODE, THE HEIGHT DIFFERENCE
        BETWEEN LEFT AND RIGHT SUBTREES IS AT MOST 1.
        """
        def height(node):
            if node is None:
                return 0
            hl = height(node.left)
            if hl == -1:
                return -1
            hr = height(node.right)
            if hr == -1:
                return -1
            if abs(hl - hr) > 1:
                return -1
            return 1 + max(hl, hr)
        return height(self) != -1

    def is_bst(self):
        """
        VERIFY THAT THIS TREE SATISFIES THE STRICT BST PROPERTY:
        FOR EVERY NODE:
        - ALL KEYS IN LEFT SUBTREE ARE < NODE.KEY
        - ALL KEYS IN RIGHT SUBTREE ARE > NODE.KEY
        """
        def check(node, low, high):
            if node is None:
                return True
            if not (low < node.key < high):
                return False
            return check(node.left, low, node.key) and check(node.right, node.key, high)
        return check(self, float('-inf'), float('inf'))

    def inorder_iterative(self):
        """
        RETURNS A LIST OF (KEY, VALUE INORDER WITHOUT RECURSION)
        """
        result = []
        stack = []
        node = self

        while stack or node:
            # GO AS LEFT AS POSSIBLE
            while node:
                stack.append(node)
                node = node.left
            # PROCESS NODE
            node = stack.pop()
            result.append((node.key, node.value))
            # THEN GO RIGHT
            node = node.right
        return result

    def print_paths(self):
        """
        PRINT ALL ROOT-TO-LEAF PATHS FROM THIS NODE
        """

        def dfs(node, path):
            if node is None:
                return
            path.append(node.key)
            # IF LEAF, PRINT PATH
            if node.left is None and node.right is None:
                print(" -> ". join(str(k) for k in path))
            else:
                dfs(node.left, path)
                dfs(node.right, path)
            path.pop()
        dfs(self, [])

def rotate_left(node):
    rotation_root = node
    new_root = rotation_root.right
    if not new_root:
        return #NOTHING TO ROTATE

    #MOVE NEW_ROOT.LEFT TO ROTATION_ROOT.RIGHT
    if new_root.left:
        rotation_root.right = new_root.left
        new_root.parent = rotation_root
    else:
        rotation_root.right = None

    #ROTATION_ROOT BECOMES LEFT CHILD OF NEW_ROOT
    new_root.left = rotation_root

    #HOOK NEW_ROOT TO ROTATION_ROOT'S OLD PARENT
    new_root.parent = rotation_root.parent
    if rotation_root.parent:
        if rotation_root.parent.left == rotation_root:
            rotation_root.parent.left = new_root
        else:
            rotation_root.parent.right = new_root

    #UPDATE ROTATION_ROOT PARENT
    rotation_root.parent = new_root

def print_tree(node, level=0):
    if not node:
        return
    indent = "" * (4 * level)
    print(f"{indent}{node}")
    if node.left:
        print_tree(node.left, level + 1)
    if node.right:
        print_tree(node.right, level + 1)


root = TreeNode(10, '10_val')
node20 = TreeNode(20, '20_val', root)
root.right = node20
node30 = TreeNode(30, '30_val', node20)
node20.right = node30

# Test is_balanced
print("\nIs the tree balanced (Initially)?")
print(root.is_balanced(), end="\n\n")

# Test is_bst (Initially)
print("Is the tree a valid BST (Initially)?")
print(root.is_bst(), end="\n\n")

print("before rotation:")
print_tree(root)

# Left rotate at 10 -> 20 becomes new root of that subtree
rotate_left(root)

# Find actual root after rotation (walk up from any node)
new_root = node20
while new_root.parent:
    new_root = new_root.parent

print("\nafter rotation:")
print_tree(new_root)

# Test is_balanced
print("\nIs the tree balanced (after rotation)?")
print(new_root.is_balanced())

# Test is_bst (after rotation)
print("\nIs the tree a valid BST (after rotation)?")
print(new_root.is_bst())

# Test iterative inorder
print("\nIterative inorder traversal from new_root:")
print(new_root.inorder_iterative())

# Test printing all root-to-leaf paths
print("\nAll root-to-leaf paths:")
new_root.print_paths()