class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict={}
        for value,key in enumerate(nums):
            com=target-key
            if com in dict:
                return [dict[com],value]
            else:
                dict[key]=value