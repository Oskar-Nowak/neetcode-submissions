class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS = len(matrix)
        COLS = len(matrix[0])
        left = 0
        right = ROWS - 1
        target_row = []
        while right >= left:
            mid = (right + left) // 2
            if (matrix[mid][COLS - 1] >= target and matrix[mid][0] <= target):
                target_row = matrix[mid]
                break
            elif (matrix[mid][COLS - 1] < target):
                left = mid + 1
            else:
                right = mid - 1
        
        left = 0
        right = COLS - 1
        if target_row:
            while right >= left:
                mid = (right + left) // 2
                if target_row[mid] == target:
                    return True
                elif target_row[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
        return False
