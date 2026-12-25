class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        #once you reach 1, dfs and mark them as 0 
        directions = [[0, 1], [1, 0], [0, -1], [-1, 0]] 
        
        def dfs(r, c):
            if r < 0 or c < 0 or r >= len(grid) or c >= len(grid[0]) or grid[r][c] != "1":
                return
            grid[r][c] = "0"
            for dr, dc in directions: 
                dfs(r + dr, c + dc)

        ans = 0
        for r in range(len(grid)): 
            for c in range(len(grid[0])): 
                if grid[r][c] == "1": 
                    dfs(r, c)
                    ans += 1 

        return ans 
