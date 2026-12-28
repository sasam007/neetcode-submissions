from bisect import bisect_left
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        line = []
        for row in matrix:
            for n in row:
                line.append(n)
        i = bisect_left(line, target)
        if i < len(line) and line[i] == target:
            return True
        return False
