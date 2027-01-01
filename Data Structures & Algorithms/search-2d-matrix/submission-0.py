class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row,col=len(matrix), len(matrix[0])
        top,bot=0,row-1

        while top<=bot:
            mrow=(top+bot)//2
            if target<matrix[mrow][0]:
                bot=mrow-1
            elif target>matrix[mrow][-1]:
                top=mrow+1
            else:
                break
        if not(top<=bot):
            return False
        mrow=(top+bot)//2
        l,r=0,col-1
        while l<=r:
            mid=l+((r-l)//2)
            if matrix[mrow][mid]>target:
                r=mid-1
            elif matrix[mrow][mid]<target:
                l=mid+1
            else:
                return True
        return False