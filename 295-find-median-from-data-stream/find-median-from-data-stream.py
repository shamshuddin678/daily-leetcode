class MedianFinder(object):

    def __init__(self):
        self.left_half = [] # max_heap
        self.right_half = [] # min_heap

    def addNum(self, num):
        """
        :type num: int
        :rtype: None
        """
        # num <= left_half
        if(not self.left_half or num <= -self.left_half[0]):
            heapq.heappush(self.left_half,-num)
            if(len(self.left_half) > len(self.right_half) + 1):
                heapq.heappush(self.right_half,-heapq.heappop(self.left_half))
        else:
            heapq.heappush(self.right_half,num)
            if(len(self.left_half) < len(self.right_half)):
                heapq.heappush(self.left_half,-heapq.heappop(self.right_half))
        
    def findMedian(self):
        """
        :rtype: float
        """
        if(len(self.left_half) == len(self.right_half)):
            return (-self.left_half[0] + self.right_half[0]) / 2.0
        return -self.left_half[0]
        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()