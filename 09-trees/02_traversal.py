# ============================================================
# File: 02_traversal.py
# Topic: Tree Traversals (Inorder, Preorder, Postorder)
# ============================================================

class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)

def preorder(root):
    if root:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)

def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data, end=" ")

# Create tree
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

print("Inorder:")
inorder(root)
print("\nPreorder:")
preorder(root)
print("\nPostorder:")
postorder(root)
print()


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
Explain the three tree traversals: Inorder, Preorder and Postorder.
Use the code in 02_traversal.py.

Also explain:
1. Order of visiting nodes in each traversal
2. Which traversal gives sorted order in a BST?
3. How to do these traversals iteratively (using stack)
4. Time and space complexity
5. Level order traversal (BFS) explanation
"""
