class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l,r=max(weights),sum(weights)
        res=r

        def capcheck(cp):
            ship,cur=1,cp
            for w in weights:
                if cur-w<0:
                    ship+=1
                    cur=cp
                cur-=w
            return ship<=days
        while l<=r:
            cap=(l+r)//2
            if capcheck(cap):
                res=min(res, cap)
                r=cap-1
            else:
                l=cap+1
        return res


