class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        r = len(matrix) * len(matrix[0]) - 1

        while l <= r:
            mid = (l+r)//2

            row = mid//len(matrix[0])
            col = mid % len(matrix[0])

            curr = matrix[row][col]
            if curr == target:
                return True
            elif curr < target:
                l = mid+1
            else:
                r = mid-1


        return False 