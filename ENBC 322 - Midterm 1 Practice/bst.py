class Node():
    def __init__(self, value):
        self.value = value
        self.left = False
        self.right = False
    
class BST():
    def __init__(self):
        self.root = False
    
    def insert(self, value):
        self.root = self.insert_recursive(self.root, value)

    def insert_recursive(self, root, value):
        if root is None:
            return Node(value)
        if root.value <= value:
            root.left = self.insert_recursive(root.left, value)
        else:
            root.right = self.insert_recursive(root.right, value)
    
    def pre_order(self, node):
        if node is not None:
            print(node.value)
            self.preorder(node.left)
            self.preorder(node.right)
    
    def in_order(self, node):
        if node is not None:
            self.pre_order(node.left)
            print(node.value)
            self.pre_order(node.right)

    def post_order(self, node):
        if node is not None:
            self.post_order(node.left)
            self.post_order(node.right)
            print(node.value)

    
