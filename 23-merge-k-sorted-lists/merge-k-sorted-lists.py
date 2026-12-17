import heapq
# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeKLists(self, lists):
        """
        :type lists: List[Optional[ListNode]]
        :rtype: Optional[ListNode]
        """
        ListNode.__lt__ = lambda node1,node2 : node1.val < node2.val
        heap = []

        for head in lists:
            if(head):
                heapq.heappush(heap,head)
        
        dummy = ListNode(-1)
        curr = dummy

        while(heap):
            smallest_node = heapq.heappop(heap)
            curr.next = smallest_node
            curr = curr.next
            if smallest_node.next:
                heapq.heappush(heap, smallest_node.next)

        return dummy.next