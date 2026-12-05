class Solution(object):
    def containsDuplicate(self, nums):
        dic = {}
        for i in nums:
            if i in dic:
                dic[i] = dic[i]+1
            else:
                dic[i] = 1
        for i in dic.values():
            if i >= 2:
                return True
        return False