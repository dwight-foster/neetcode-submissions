class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        islands = 0
        for m in range(len(grid)):
            for n in range(len(grid[0])):
                if grid[m][n] == "0":
                    continue
                if grid[m][n] == "1":
                    islands += 1
                    stack = [[m, n]]
                    while stack:
                        x, y = stack.pop()
                        for dirX, dirY in [[1, 0], [0, 1], [-1, 0], [0, -1]]:
                            if x + dirX >= len(grid) or y + dirY >= len(grid[0]) or x + dirX < 0 or y + dirY < 0:
                                continue
                            if grid[x+dirX][y+dirY] == "0":
                                continue
                            stack.append([x+dirX, y+dirY])
                            grid[x+dirX][y+dirY] = "0"
        return islands
                            