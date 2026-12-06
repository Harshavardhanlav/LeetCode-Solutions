class Solution(object):
    def maximumWealth(self, accounts):
        maxSum = float("-inf")
        for i in range(len(accounts)):
            sumi = 0
            for j in range(len(accounts[i])):
                sumi+=accounts[i][j]
            maxSum = max(sumi, maxSum)
        return maxSum
                
        