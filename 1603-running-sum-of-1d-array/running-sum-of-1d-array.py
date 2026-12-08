class Solution(object):
    def runningSum(self, nums):
        sumi = 0
        for i in range(len(nums)):
            sumi = sumi+nums[i]
            nums[i] = sumi
        return nums
