class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        low, high = 0, m * n - 1

        def getcoord(coord):
            return matrix[coord // n][coord % n]

        while low <= high:
            mid = low + ((high - low) // 2)

            if getcoord(mid) == target:
                return True
            elif getcoord(mid) > target:
                high = mid - 1
            else:
                low = mid + 1

        return False
