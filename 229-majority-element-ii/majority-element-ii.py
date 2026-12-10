class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n = len(nums)
        ans = []
        dic = {}
        for i in nums:
            dic[i] = dic.get(i,0)+1
        for i in dic:
            if dic[i] > n//3:
                ans.append(i)
        return ans