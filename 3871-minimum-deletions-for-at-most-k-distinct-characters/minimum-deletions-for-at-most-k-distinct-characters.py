from collections import Counter
class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq = Counter(s)
        unique_char_count = len(freq)

        if(unique_char_count <= k):
            return 0
        
        remove_count = unique_char_count - k
        frequencies = sorted(freq.values())

        deletions = 0
        for i in range(remove_count):
            deletions += frequencies[i]

        return deletions