class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        idx= max(arr)
        return arr.index(idx)