class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        return self.srch(nums,0,len(nums)-1,target)
    def srch(self,nums, l, r, t):
        mid=(l+r)//2
        if l>r:
            if nums[mid]<t:
                return mid+1
            if mid-1>=0:
                return mid-1
            else: return 0 
        if nums[mid] == t:
            return mid
        if nums[mid]<t:
            return self.srch(nums, mid+1,r,t)  
        return self.srch(nums,l,mid-1,t)