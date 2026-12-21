class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        mx = max(candies)
        l = []
        for c in candies:
            if c+extraCandies >= mx:
                l.append(True)
            else:
                l.append(False)
        return l