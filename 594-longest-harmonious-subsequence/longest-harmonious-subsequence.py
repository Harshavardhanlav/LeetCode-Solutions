class Solution:
    def findLHS(self, nums: list[int]) -> int:
        d={}
        res=0
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        for i in d:
            if i+1 in d:
                res=max(res,d[i]+d[i+1])
        return res

        