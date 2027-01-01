class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res=[]
        for i in range(len(nums)-2):
            if i!=0 and nums[i]==nums[i-1]:
                continue
            front=i+1
            back=len(nums)-1
            while front<back:
                s=nums[front]+nums[back]
                if s==-nums[i]:
                    res.append([nums[i],nums[front],nums[back]])
                    front+=1
                    back-=1
                    while nums[front]==nums[front-1] and front<len(nums)-1:
                        front+=1
                    while nums[back]==nums[back+1] and back>0:
                        back-=1
                elif s<-nums[i]:
                    front+=1
                else:
                    back-=1
        return res                    