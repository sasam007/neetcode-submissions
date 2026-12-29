# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        p_code = self.find_code(root, p)
        q_code = self.find_code(root, q)
        print(q_code)
        print(p_code)
        i = 0
        while i < min(len(p_code), len(q_code)) and p_code[i] == q_code[i]:
            if p_code[i] =="0":
                root = root.left
            else:
                root= root.right
            i+=1
        return root
            
    def find_code(self,node, l):
        if node:
            if node == l:
                return "#"
            else:
                code_left = self.find_code(node.left,l)
                code_right = self.find_code(node.right, l)
                if code_left:
                    return  "0" + code_left
                
                elif code_right:
                    return  "1" + code_right
        return None