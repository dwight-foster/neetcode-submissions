class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        seen = [[False for _ in range(len(grid[0]))] for _ in range(len(grid))]
        islands = 0
        for m in range(len(grid)):
            for n in range(len(grid[0])):
                if seen[m][n]:
                    continue
                seen[m][n] = True
                if grid[m][n] == "1":
                    islands += 1
                    stack = [[m, n]]
                    while stack:
                        x, y = stack.pop()
                        for dirX, dirY in [[1, 0], [0, 1], [-1, 0], [0, -1]]:
                            if x + dirX >= len(grid) or y + dirY >= len(grid[0]) or x + dirX < 0 or y + dirY < 0:
                                continue
                            if seen[x+dirX][y+dirY] or grid[x+dirX][y+dirY] == "0":
                                continue
                            stack.append([x+dirX, y+dirY])
                            seen[x+dirX][y+dirY] = True
        return islands
                            