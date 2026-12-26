class Solution(object):
    def toggleLightBulbs(self, bulbs):
        frq = [0]*101

        for bulb in bulbs:
            frq[bulb]+=1
        
        ans = []

        for n in range(1,101):
            if frq[n]%2==1:
                ans.append(n)
        
        return ans