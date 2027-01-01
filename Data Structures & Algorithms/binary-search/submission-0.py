class Solution:
    def search(self, nums: List[int], target: int) -> int:
        return self.srch(nums,0,len(nums)-1,target)
    def srch(self,nums, l, r, t):
        if l>r:
            return -1
        mid=(l+r)//2
        if nums[mid] == t:
            return mid
        if nums[mid]<t:
            return self.srch(nums, mid+1,r,t)  
        return self.srch(nums,l,mid-1,t)