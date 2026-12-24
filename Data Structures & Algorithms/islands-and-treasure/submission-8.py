from collections import deque 

class Solution:
    def islandsAndTreasure(self, grid) -> None:
        
        def bfs(i, j):
            visited = [[False] * len(grid[0]) for _ in range(len(grid))]
            q = deque()
            q.append([i, j, 0])
            visited[i][j] = True 
            
            while q: 
                node = q.popleft()
                row = node[0]
                col = node[1]
                steps = node[2]
                
                
                if grid[row][col] == 0:
                    return steps
                
                dire = [(1, 0), (0,1), (-1, 0), (0, -1)]
                for li, lj in dire:
                    ni, nj = row +li, col + lj
                    if 0 <= ni < len(grid) and 0 <= nj < len(grid[0]) and not visited[ni][nj] and grid[ni][nj] != -1:
                        visited[ni][nj] = True
                        q.append([ni, nj, steps + 1]) 
                        
                        
            return 2147483647
        
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 2147483647:
                    grid[i][j] = bfs(i, j)
                    
                 