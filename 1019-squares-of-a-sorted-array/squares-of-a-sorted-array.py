class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        nums=[abs(x) for x in nums]
        nums.sort()
        return [x*x for x in nums]
