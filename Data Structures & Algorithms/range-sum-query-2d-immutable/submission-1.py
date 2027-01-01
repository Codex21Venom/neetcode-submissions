class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        Row,Col=len(matrix),len(matrix[0])
        self.SumMat=[[0]*(Col+1) for r in range(Row+1)]

        for r in range(Row):
            prefix=0
            for c in range(Col):
                prefix+=matrix[r][c]
                above=self.SumMat[r][c+1]
                self.SumMat[r+1][c+1]=prefix+above

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        r1,c1,r2,c2=row1+1,col1+1,row2+1,col2+1
        
        bottomright=self.SumMat[r2][c2]
        above=self.SumMat[r1-1][c2]
        left=self.SumMat[r2][c1-1]
        topleft=self.SumMat[r1-1][c1-1]

        return bottomright-above-left+topleft