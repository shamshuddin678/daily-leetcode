# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reorderList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: None Do not return anything, modify head in-place instead.
        """
        if(not head or not head.next):
            return
        
        slow,fast = head,head
        while(fast and fast.next):
            slow = slow.next
            fast = fast.next.next
        
        curr = slow.next
        slow.next = None
        prev = None
        while(curr):
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        p1,p2 = head,prev
        while(p2):
            tmp1,tmp2 = p1.next,p2.next
            p1.next = p2
            p2.next = tmp1
            p1,p2 = tmp1,tmp2