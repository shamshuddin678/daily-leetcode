class Solution(object):
    def maxLevel(self, x, fastRate, slowRate, t):
        """
        :type x: int
        :type fastRate: int
        :type slowRate: int
        :type t: int
        :rtype: int
        """
        while(x < 100):
            if(x < 70):
                required_time = fastRate
            else:
                required_time = slowRate
            if(t >= required_time):
                t -= required_time
                x += 1
            else:
                break
        return x