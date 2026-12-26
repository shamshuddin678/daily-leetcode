class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        res = []
        for bulb in set(bulbs):
            if(bulbs.count(bulb) % 2 == 1):
                res.append(bulb)
        return sorted(res)