class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def cansplit(largest):
            subar,cursum=1,0
            for n in nums:
                cursum+=n
                if cursum>largest:
                    subar+=1
                    cursum=n
            return subar<=k    
        
        l,r=max(nums),sum(nums)
        res=0
        while l<=r:
            mid=l+(r-l)//2
            if cansplit(mid):
                res=mid
                r=mid-1
            else:
                l=mid+1
        return res     