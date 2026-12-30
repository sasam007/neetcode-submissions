class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        seen = set()
        h, l = len(grid), len(grid[0])
        best = 0
        for i in range(h):
            for j in range(l):
                if grid[i][j] == 1 and (i,j) not in seen:
                    seen.add((i,j))
                    area = 1
                    to_check = deque([(i,j)])
                    while to_check:
                        x,y = to_check.popleft()
                        for dx,dy in [(0,1), (0,-1), (-1,0), (1,0)]:
                            nx, ny = x + dx, y + dy
                            if 0<=nx<h and 0<=ny<l:
                                if grid[nx][ny] == 1 and (nx, ny) not in seen:
                                    area += 1
                                    to_check.append((nx,ny))
                                    seen.add((nx,ny))
                    best = max(best, area)
        return best