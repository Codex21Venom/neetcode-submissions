class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        set_nums=set(nums)
        longest=0
        for num in set_nums:
            if (num-1) not in set_nums:
                l=0
                while (num+l) in set_nums:
                    l+=1
                    longest=max(l,longest)
        return longest
