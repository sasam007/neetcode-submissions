from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        h, l = len(grid), len(grid[0])
        to_check = deque()
        for i in range(h):
            for j in range(l):
                if grid[i][j] == 0:
                    to_check.append((i,j))
        while to_check:
            x, y = to_check.popleft()
            for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]: 
                nx, ny = x + dx, y + dy
                if (0<=nx<h and 0<=ny<l):
                    if grid[nx][ny] == 2147483647 and grid[nx][ny] > grid[x][y]:
                        grid[nx][ny] = grid[x][y] + 1
                        to_check.append((nx, ny))
                    

