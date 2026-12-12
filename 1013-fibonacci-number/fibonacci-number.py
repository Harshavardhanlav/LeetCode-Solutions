class Solution:
    def fib(self, n: int) -> int:
        dic = {}
        def solve(n):
            if n <= 1:
                return n
            if n in dic:
                return dic[n]
            dic[n] = solve(n-1)+solve(n-2)
            return dic[n]
        return solve(n)