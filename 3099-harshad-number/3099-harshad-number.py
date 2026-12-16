class Solution(object):
    def sumOfTheDigitsOfHarshadNumber(self, x):
        num = sum(int(dig) for dig in str(x))

        if x%num==0: return num
        return -1