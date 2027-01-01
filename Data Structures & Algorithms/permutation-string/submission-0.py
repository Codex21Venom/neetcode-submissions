class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l=0
        for r in range(len(s2)):
            if Counter(s2[l:r+1])==Counter(s1):
                return True
            elif len(s2[l:r+1])!=len(s1):
                continue
            else:
                l+=1
        return False