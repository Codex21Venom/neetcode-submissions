class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        length=mountainArr.length()-1
        l,r,res=1,length-1,float('infinity')
        while l<=r: #finding peak position
            m=l+(r-l)//2
            lt,rt,mid=mountainArr.get(m-1),mountainArr.get(m+1),mountainArr.get(m)
            if lt<mid<rt:
                l=m+1
            elif lt>mid>rt:
                r=m-1 
            else:
                break
        peak=m
        #left sorted portion
        l,r=0,peak
        while l<=r:
            m=l+(r-l)//2
            mid=mountainArr.get(m)
            if mid==target:
                res=min(res,m)
            if mid>target:
                r=m-1
            else:
                l=m+1
        #right sorted portion
        l,r=peak,length
        while l<=r:
            m=l+(r-l)//2
            mid=mountainArr.get(m)
            if mid==target:
                res=min(res,m)
            if mid>target:
                l=m+1
            else:
                r=m-1
        return res if res!=float('infinity') else -1