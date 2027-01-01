class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        ct=defaultdict(int)
        for num in nums:
            ct[num]+=1
            if len(ct)<=2:
                continue
            new_ct=defaultdict(int)
            for n,c in ct.items():
                if c>1:
                    new_ct[n]=c-1
            ct=new_ct

        res=[]
        for n in ct:
            if nums.count(n)>len(nums)//3:
                res.append(n)
        return res 