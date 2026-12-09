class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        left=0
        right=sum(nums)
        min_diff=float('inf')
        best_index=0
        for i in range(n):
            left+=nums[i]
            right-=nums[i]
            left_avg=left//(i+1)
            right_avg=0 if i==n-1 else right//(n-i-1)
            diff=abs(left_avg-right_avg)
            if diff<min_diff:
                min_diff=diff
                best_index=i
        return best_index
