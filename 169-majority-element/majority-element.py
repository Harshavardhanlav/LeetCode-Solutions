class Solution(object):
    def majorityElement(self, nums):
        majority = 0
        ele = -1
        dic = {}
        for i in nums:
            dic[i] = dic.get(i,0)+1
        for i in dic:
            if dic[i] > majority:
                majority = dic[i]
                ele = i
        return ele
        