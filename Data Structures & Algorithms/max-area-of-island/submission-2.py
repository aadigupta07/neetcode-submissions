class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        def dfs(total, r, c):
            if r < 0 or c < 0 or r >= len(grid) or c >= len(grid[0]):
                return 0
            
            if grid[r][c] == 0:
                return 0
            
            grid[r][c] = 0
            total += dfs(total,r, c+1)
            total += dfs(total,r, c-1)
            total += dfs(total, r+1, c)
            total += dfs(total, r-1, c)

            return 1 + total
        
        area = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    area = max(area, dfs(0, i, j))
        
        return area
            
            
            
            
