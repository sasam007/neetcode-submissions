from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        H,L = len(grid), len(grid[0])
        vus = set()
        num =0
        for i in range(H):
            for j in range(L):
                if grid[i][j] == "1" and (i,j) not in vus:
                    vus.add((i,j))
                    num +=1
                    to_check = deque([(i,j)])
                    while to_check:
                        x,y = to_check.popleft()
                        for dx, dy in [(0,1), (0,-1), (1,0), (-1,0)]:
                            nx, ny = x+dx, y+dy
                            if (0<=nx<H and 0<= ny< L):
                                if grid[nx][ny] == "1":
                                    if (nx, ny) not in vus:
                                        vus.add((nx, ny))
                                        to_check.append((nx, ny))

        return num
