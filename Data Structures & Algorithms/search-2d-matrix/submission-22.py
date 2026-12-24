class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        def lower_bound_matrix(matrix, target):
            l,r =0, len(matrix)

            while l < r:
                mid = (l + r)//2
                if matrix[mid][0] < target:
                    l = mid + 1 
                else:
                    r = mid 
            
            return l
        
        
        def lower_bound_col(row, target):
            l,r =0, len(matrix[row])

            while l < r:
                mid = (l + r)//2
                if matrix[row][mid] < target:
                    l = mid + 1 
                else:
                    r = mid 
            
            return l

        row = lower_bound_matrix(matrix, target)
        if row <= len(matrix) -1:
            if matrix[row][0] == target:
                return True
        row = row - 1 
        if row < 0: 
            return False
        col = lower_bound_col(row, target)
        if col <= len(matrix[row])-1:
            if matrix[row][col] == target:
                return True
        
        return False


