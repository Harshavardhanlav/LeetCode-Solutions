class Solution:
    def tribonacci(self, n: int) -> int:
        dic = {}
        def solve(n):
            if n==0:
                return 0
            if n == 1 or n==2:
                return 1
            if n in dic:
                return dic[n]
            dic[n] = solve(n-1)+solve(n-2)+solve(n-3)
            return dic[n]
        return solve(n)