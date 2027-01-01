class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n=1
        while True:
            if n in nums:
                n+=1
            else:
                return n
            