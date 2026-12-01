from fractions import gcd

class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
        lcm = lambda x,y: x * y // gcd(x, y)
        ab, ac, bc = lcm(a,b), lcm(a,c), lcm(b,c)
        abc = lcm(ab,c)
        
        lo, hi = 1, 2 * 10**9
        while lo < hi:
            mid = (lo + hi) // 2
            if mid//a + mid//b + mid//c - mid//ab - mid//ac - mid//bc + mid//abc < n:
                lo = mid + 1
            else:
                hi = mid
        return lo