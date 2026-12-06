# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def findTarget(self, root, k):
        """
        :type root: Optional[TreeNode]
        :type k: int
        :rtype: bool
        """
        arr = []
        def inorder_traversal(node):
            if(not node):
                return
            inorder_traversal(node.left)
            arr.append(node.val)
            inorder_traversal(node.right)
        inorder_traversal(root)

        left = 0
        right = len(arr) - 1
        while(left < right):
            total = arr[left] + arr[right]
            if(total == k):
                return True
            elif(total < k):
                left += 1
            else:
                right -= 1
        return False