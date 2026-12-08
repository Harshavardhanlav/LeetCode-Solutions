class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        s=sorted(nums)
        return [s.index(x) for x in nums]