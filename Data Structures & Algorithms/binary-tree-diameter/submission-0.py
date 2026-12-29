# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.best = 0        
        self.highestDepth(root)
        return self.best


    def highestDepth(self,root):
        if root:
            left = self.highestDepth(root.left)
            right = self.highestDepth(root.right)
            self.best = max(self.best,left + right)
            return 1 + max(left, right)
        else:
            return 0
