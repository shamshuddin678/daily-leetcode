class Solution(object):
    def countBinarySubstrings(self, s):
        """
        :type s: str
        :rtype: int
        """
        left = 0
        right = 0
        count = 0
        prev = 0

        while(right < len(s)):
            while(right < len(s) and s[right] == s[left]):
                right += 1
            curr = right - left
            # Count valid substrings between adjacent groups
            count += min(prev, curr)
            # Move to the next group
            prev = curr
            left = right
        return count