class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        store={}
        for i,j in enumerate(nums):
            com=target-j
            if com in store:
                return [store[com],i]
            store[j]=i