class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res = []
        com = []

        def solve(i, com):
            res.append(com.copy())
            if i == len(nums):
                return
            
            for k in range(i, len(nums)):
                com.append(nums[k])
                solve(k+1, com)
                com.pop()
        solve(0,com) 
        return res