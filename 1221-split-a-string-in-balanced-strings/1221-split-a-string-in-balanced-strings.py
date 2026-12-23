class Solution(object):
    def balancedStringSplit(self, s):
        cnt = 0
        ans = 0
        for ch in s:
            if ch=='L': cnt+=1
            if ch=='R': cnt-=1
            if cnt==0: ans+=1
        
        return ans
