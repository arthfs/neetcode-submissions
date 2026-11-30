# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

def traverse(root, cur):
    global sol
    if root == None:
        return

    if root.left == None and root.right == None:
        sol = max([sol, cur])

    traverse(root.left, cur+1)
    traverse(root.right, cur+1)

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        global sol
        sol = 0
        traverse(root, 1)
        return sol 