class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort(key = abs)
        a = nums[-1]
        b = nums[-2]
        return abs(a * b) * 100000