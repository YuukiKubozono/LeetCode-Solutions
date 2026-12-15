class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        head = 0
        bottom = len(matrix) - 1


        while head <= bottom:
            r_mid = (head + bottom) // 2
            if matrix[r_mid][0] == target:
                return True
            elif matrix[r_mid][0] < target:
                head = r_mid + 1
            else:
                bottom = r_mid - 1
        if bottom == -1:
            return False
        left = 0
        right = len(matrix[0]) - 1
        
        while left <= right:
            c_mid = (left + right) // 2
            if matrix[bottom][c_mid] == target:
                return True
            elif matrix[bottom][c_mid] < target:
                left = c_mid + 1
            else:
                right = c_mid - 1
        return False