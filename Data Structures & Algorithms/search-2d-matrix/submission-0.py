class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        L, R= 0, len(matrix)-1

        while(L<=R):
            m= R-L//2

            if target<matrix[m][0]:
                R= m-1
            elif target>matrix[m][(len(matrix[m])-1)]:
                L= m+1
            else:
                IL, IR= 0, len(matrix[m])-1
                while(IL<=IR):
                    im= IR-IL//2

                    if target<matrix[m][im]:
                        IR= im-1
                    elif target>matrix[m][im]:
                        IL= im+1
                    else:
                        return True
                return False

        return False