class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        if n == 1:
            return True
        if n<4:
            return False
        def solve(x):
            if x == n:
                return True
            if x < n:
                return solve(x * 4)
            return False
        return solve(4)