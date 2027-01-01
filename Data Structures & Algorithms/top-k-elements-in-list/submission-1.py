class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        l=[[] for i in range(len(nums)+1)]
        for key,value in d.items():
            l[value].append(key)
        res=[]
        for idx in range(len(l)-1,0,-1):
            for item in l[idx]:
                res.append(item)
                if len(res)==k:
                    return res