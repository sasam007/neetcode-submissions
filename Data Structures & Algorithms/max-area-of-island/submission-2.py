class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        seen = set()
        h, l = len(grid), len(grid[0])
        best = 0
        for x in range(h):
            for y in range(l):
                if grid[x][y] == 1 and (x,y) not in seen:
                    seen.add((x,y))
                    area = 1
                    to_check = deque([(x,y)])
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