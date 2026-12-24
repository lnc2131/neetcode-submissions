class Solution(object):
    def numIslands(self, grid):
        """
        :type grid: List[List[str]]
        :rtype: int
        """
        
        def dfs(i, j): 
            if (i == -1) or (j == -1) or (i == len(grid)) or (j == len(grid[0])) or (grid[i][j] == "2") or (grid[i][j] =="0"):
                return
            
            #mark the island as 2 
            grid[i][j] = "2"
            dfs(i + 1, j)
            dfs(i - 1, j)
            dfs(i, j+ 1)
            dfs(i, j-1)

            
        cnt = 0 
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    dfs(i, j)
                    cnt += 1
                
        
        return cnt 
                