class Solution(object):
    def findLHS(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        freq = {}

        # Step 1: Count frequency of each number
        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        # Step 2: Find the maximum valid subsequence length
        ans = 0

        for num in freq:
            if num + 1 in freq:
                length = freq[num] + freq[num + 1]
                ans = max(ans, length)

        return ans