class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count={}
        for n in nums:
            if n in count :
                count[n]+=1
            else:
                count[n]=1
        freq=[]
        for i in range(len(nums)+1):
            freq.append([])
        for num,f in count.items():
            freq[f].append(num)
        res=[]
        for i in range(len(freq)-1,0,-1):
            for num in freq[i]:
                res.append(num)
                if len(res)==k:
                    return res

