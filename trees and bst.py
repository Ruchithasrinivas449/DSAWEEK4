# Trees & Binary Search Trees (BST)


# A node stores a value and links to its left and right children.
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# Implement a Binary Tree
class BinaryTree:
    def __init__(self, root_value=None):
        self.root = Node(root_value) if root_value is not None else None

    # Perform Inorder Traversal: left, root, right
    def inorder(self, node=None, values=None):
        if values is None:
            values = []
            node = self.root

        if node is not None:
            self.inorder(node.left, values)
            values.append(node.value)
            self.inorder(node.right, values)

        return values

    # Perform Preorder Traversal: root, left, right
    def preorder(self, node=None, values=None):
        if values is None:
            values = []
            node = self.root

        if node is not None:
            values.append(node.value)
            self.preorder(node.left, values)
            self.preorder(node.right, values)

        return values

    # Perform Postorder Traversal: left, right, root
    def postorder(self, node=None, values=None):
        if values is None:
            values = []
            node = self.root

        if node is not None:
            self.postorder(node.left, values)
            self.postorder(node.right, values)
            values.append(node.value)

        return values

    # Find the Height of a Binary Tree
    def height(self, node=None):
        if node is None:
            node = self.root

        if node is None:
            return 0

        left_height = self.height(node.left) if node.left else 0
        right_height = self.height(node.right) if node.right else 0

        return 1 + max(left_height, right_height)


# Implement a Binary Search Tree
class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if self.root is None:
            self.root = Node(value)
            return

        current = self.root

        while True:
            if value < current.value:
                if current.left is None:
                    current.left = Node(value)
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = Node(value)
                    return
                current = current.right

    # Search an Element in a BST
    def search(self, value):
        current = self.root

        while current is not None:
            if current.value == value:
                return current
            elif value < current.value:
                current = current.left
            else:
                current = current.right

        return None

    def inorder(self):
        values = []

        def visit(node):
            if node is None:
                return
            visit(node.left)
            values.append(node.value)
            visit(node.right)

        visit(self.root)
        return values

    # Find the Lowest Common Ancestor (LCA) in a BST
    def lowest_common_ancestor(self, first_value, second_value):
        # Confirm both values are in the tree.
        if self.search(first_value) is None or self.search(second_value) is None:
            return None

        current = self.root

        while current is not None:
            if first_value < current.value and second_value < current.value:
                current = current.left
            elif first_value > current.value and second_value > current.value:
                current = current.right
            else:
                return current.value

        return None


# Example usage
if __name__ == "__main__":
    tree = BinaryTree(1)
    tree.root.left = Node(2)
    tree.root.right = Node(3)
    tree.root.left.left = Node(4)
    tree.root.left.right = Node(5)

    print("Binary Tree Inorder:", tree.inorder())
    print("Binary Tree Preorder:", tree.preorder())
    print("Binary Tree Postorder:", tree.postorder())
    print("Binary Tree Height:", tree.height())

    bst = BinarySearchTree()
    for number in [20, 10, 30, 5, 15, 25, 35]:
        bst.insert(number)

    print("BST Inorder:", bst.inorder())
    print("Search for 15:", bst.search(15) is not None)
    print("LCA of 5 and 15:", bst.lowest_common_ancestor(5, 15))