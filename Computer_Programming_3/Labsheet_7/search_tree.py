class TreeNode:
    def __init__(self, val):
        """
        Represents a single node in either a binary or general tree.
        Each node holds:
          - val: data stored in the node
          - left, right: for binary trees
          - children: for general trees
        """
        self.val = val
        self.left = None     # used for binary trees
        self.right = None    # used for binary trees
        self.children = []   # used for general trees


class Tree:
    def __init__(self, is_binary=True):
        """
        Initializes the tree.
        :param is_binary: True for Binary Tree, False for General Tree
        """
        self.root = None
        self.is_binary = is_binary
        self.size = 0  # track total number of nodes in the tree


    def set_root(self, val):
        """
        Create and set the root node of the tree.
        """
        self.root = TreeNode(val)
        self.size = 1
