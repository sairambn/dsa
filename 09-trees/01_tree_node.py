# ============================================================
# File: 01_tree_node.py
# Topic: Creating a Binary Tree Node
# ============================================================

class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

# Creating a simple tree
#       1
#      / \
#     2   3
#    / \
#   4   5

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

print(root.data)
print(root.left.data)
print(root.right.data)


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain Binary Tree basics using the code in 01_tree_node.py.

Also cover:
1. What is root, left child, right child, leaf node?
2. Difference between Binary Tree and Binary Search Tree
3. How is a tree different from a linked list?
4. Draw the tree created in this code
5. Common tree terminologies (height, depth, level)
"""
