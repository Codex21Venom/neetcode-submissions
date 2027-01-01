class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l=0
        r=len(heights)-1
        max_area=0
        while l<r:
            ar=min(heights[l],heights[r])*abs(r-l)
            if max_area<ar:
                max_area=ar
            if heights[l]<heights[r]:
                l+=1
            else:
                r-=1
        return max_area