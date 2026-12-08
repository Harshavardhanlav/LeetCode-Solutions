class Solution(object):
    def merge(self, nums1, m, nums2, n):
        nums3 = []
        for i in range(m):
            nums3.append(nums1[i])
        for num in nums2:
            nums3.append(num)
        nums3.sort()
        for i in range(m + n):
            nums1[i] = nums3[i]