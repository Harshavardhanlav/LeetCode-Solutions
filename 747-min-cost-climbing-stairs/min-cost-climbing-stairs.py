class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        dp = {}
        def solve(i):
            if i <= 1:
                return cost[i]
            if i in dp:
                return dp[i]
            dp[i] = cost[i] + min(solve(i-1), solve(i-2))
            return dp[i]
        n = len(cost)
        return min(solve(n-1),solve(n-2))