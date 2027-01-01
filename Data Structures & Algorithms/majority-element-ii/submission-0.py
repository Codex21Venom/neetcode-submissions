class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        dct={}
        lst=[]
        for num in nums:
            dct[num]=dct.get(num,0)+1
        lst = [key for key, value in dct.items() if value > len(nums) // 3]
        return lst