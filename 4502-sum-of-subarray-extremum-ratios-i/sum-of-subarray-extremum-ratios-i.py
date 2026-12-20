class Solution(object):
    def extremumRatioSum(self, nums):
        """
        :type nums: List[int]
        :rtype: float
        """
        total = 0
        for i in range(len(nums)):
            mx = nums[i]
            mn = nums[i]
            for j in range(i,len(nums)):
                mx = max(mx,nums[j])
                mn = min(mn,nums[j])
                total += float(mx) / mn
        return total