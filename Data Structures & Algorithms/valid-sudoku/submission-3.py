class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen = set()
        squares =[set() for _ in range(10)]
        for i, row in enumerate(board):
            for j,n in enumerate(row):
                if n != ".":
                    if n in seen:
                        return False
                    seen.add(n)
                    if n in squares[int((i//3)*3 + (j//3))]:
                        return False
                    squares[int((i//3)*3 + (j//3))].add(n)
            seen.clear()
        for col_i in range(9):
            for row in board:
                n = row[col_i]
                if n != "." and n in seen:
                    return False
                seen.add(n)
            seen.clear()
        return True
        