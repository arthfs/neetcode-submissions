# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

def comp(a, b):
    if a == None and b == None:
        return True

    elif a == None:
        return False
    
    elif b == None:
        return False
    
    return a.val == b.val and comp(a.left, b.left) and comp(a.right, b.right)

def solve(root, subRoot):
    global sol

    if sol:
        return
    
    if root == None:
        return

    if comp(root, subRoot):
        sol = True
        return

    solve(root.left, subRoot)
    solve(root.right, subRoot)

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:     
        global sol
        sol = False
        solve(root, subRoot)
        return sol