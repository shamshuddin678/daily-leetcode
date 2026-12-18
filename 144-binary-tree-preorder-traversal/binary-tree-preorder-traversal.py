# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def preorderTraversal(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[int]
        """
        res = []
        def preorder_trav(node):
            if(node is None):
                return
            res.append(node.val)
            preorder_trav(node.left)
            preorder_trav(node.right)
        preorder_trav(root)
        return res