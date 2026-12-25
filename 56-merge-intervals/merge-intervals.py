class Solution(object):
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        intervals.sort(key = lambda x : x[0])
        res = []
        curr = intervals[0]
        for i in range(1,len(intervals)):
            next_inter = intervals[i]
            if(next_inter[0] <= curr[1]):
                curr[1] = max(curr[1],next_inter[1])
            else:
                res.append(curr)
                curr = next_inter
        res.append(curr)
        return res