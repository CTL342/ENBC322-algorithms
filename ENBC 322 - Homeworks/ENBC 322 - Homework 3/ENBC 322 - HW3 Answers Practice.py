# Christopher A. Lee
# ENBC 322
# Dr. Kyunghun Lee
# Homework 3
# 10/03/2025

from collections import deque

# Problem 1
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

temp_node = Node(5)
print(temp_node.value)
print()

# Problem 2
class BinaryTree:
    def __init__(self):
        self.root = None
    
    def insert(self, value):
        self.root = self.insert_recursive(self.root, value)

    def insert_recursive(self, root, value):
        if root is None:
            return Node(value)
        elif value < root.value or root.value == value:
            root.left = self.insert_recursive(root.left, value)
        elif value > root.value:
            root.right = self.insert_recursive(root.right, value)
        return root

    # Problem 3
    def inorder_dfs(self, node):
        if node is not None:
            self.inorder_dfs(node.left)
            print(node.value)
            self.inorder_dfs(node.right)
    
    # Problem 4
    def levelorder_bfs(self, node):
        
        if node is not None:
            queue = deque()
            queue.append(node)
            while len(queue) > 0:
                current = queue.popleft()
                print(current.value)
                if current.left is not None:
                    queue.append(current.left)
                if current.right is not None:
                    queue.append(current.right)


    
# Problem 2 Actions
temp_binary_tree = BinaryTree()
temp_binary_tree.insert(10)
temp_binary_tree.insert(5)
temp_binary_tree.insert(15)
temp_binary_tree.insert(3)
temp_binary_tree.insert(7)
temp_binary_tree.insert(12)
temp_binary_tree.insert(18)

# Problem 3 Actions
temp_binary_tree.inorder_dfs(temp_binary_tree.root)
print()

# Problem 4 Actions
temp_binary_tree.levelorder_bfs(temp_binary_tree.root)