class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        prefix=0
        l=0
        res=len(nums)
        flag=0
        for r in range(len(nums)):
            prefix+=nums[r]
            while prefix>=target:
                prefix-=nums[l]
                res=min(res,r-l+1)
                l+=1
                flag=1
        if flag==0:
            return 0
        return res