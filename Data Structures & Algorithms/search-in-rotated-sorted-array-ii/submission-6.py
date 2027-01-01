class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        l,r=0,len(nums)-1
        while l<=r:
            m=l+((r-l)//2)
            if nums[m]==target:
                return True
            #left sorted portion
            if nums[m]>nums[l]:
                if nums[m]<target or target<nums[l]:
                    l=m+1
                else:
                    r=m-1
            elif nums[m]==nums[l]:
                l=l+1
            elif nums[m]==nums[r]:
                r=r-1
            #right sorted portion
            else:
                if nums[m]>target or target>nums[r]:
                    r=m-1
                else:
                    l=m+1     
        return False