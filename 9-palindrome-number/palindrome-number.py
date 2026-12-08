class Solution(object):
    def isPalindrome(self, x):
        n = x
        sumi = 0
        if x < 0:
            return False
        while n>0:
            r = n%10
            sumi = sumi*10+r
            n = n//10
        if sumi == x:
            return True
        return False