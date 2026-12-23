class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n == 1:
            return True
        if n < 3:
            return False
        def solve(x):
            if x == n:
                return True
            if x < n:
                return solve(x * 3)
            
            return False
        return solve(3)
            
