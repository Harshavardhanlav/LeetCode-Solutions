class Solution(object):
    def mySqrt(self, x):
        high = x
        low = 1
        ans = 0

        if x == 0:
            return 0

        while low <= high:
            mid = (low+high)//2

            if mid*mid == x:
                return mid
            elif mid*mid < x:
                low = mid+1
                ans = mid
            else:
                high = mid-1

        return ans