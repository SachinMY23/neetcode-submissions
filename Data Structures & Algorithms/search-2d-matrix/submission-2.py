class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows, cols= len(matrix), len(matrix[0])
        L, R= 0, rows*cols-1

        while(L<=R):
            m= L+R-L//2
            row, col= m//cols, m%cols
            if target<matrix[row][col]:
                R= m-1
            elif target>matrix[row][col]:
                L= m+1
            else:
                return True
        
        return False
