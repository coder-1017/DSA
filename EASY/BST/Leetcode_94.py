"""
Problem: 94 - Binary Tree Inorder Traversal
Platform: LeetCode
Difficulty: Easy

Topics:
- Binary Tree
- Depth-First Search (DFS)
- Recursion
- Tree Traversal

Approach:
- Recursive Inorder Traversal
- Visit the left subtree.
- Process the current node.
- Visit the right subtree.

Time Complexity: O(n)
Auxiliary Space Complexity: O(h)

Key Insight:
Inorder traversal follows the Left -> Root -> Right
sequence. A shared result list collects node values
during recursive traversal.

h = height of the binary tree.
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root) -> list[int]:
        
        self.l = []

        def inorder(node):

            if node == None:
                return

            inorder(node.left)
            self.l.append(node.val)
            inorder(node.right)

        inorder(root)
        return self.l