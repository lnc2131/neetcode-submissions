class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        def dfs(i, j):
            if (i == -1) or (i == len(grid)) or (j == -1) or (j == len(grid[0])) or (grid[i][j] != 1):
                return 0
            grid[i][j] = 2
            return dfs(i + 1, j) + dfs(i, j+1) + dfs(i-1, j) + dfs(i, j-1) + 1

        
        max_island = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    curr_island = dfs(i, j)
                    max_island = max(max_island, curr_island)
        
        return max_island
                

