class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        #once you reach 1, dfs and mark them as 0 
        directions = [[0, 1], [1, 0], [0, -1], [-1, 0]] 
        
        def bfs(r, c):
            q = deque()
            grid[r][c] = "0" 
            q.append((r, c))

            while q: 
                row, col = q.popleft() 
                for dr, dc in directions:
                    nr, nc = row + dr, col + dc
                    if nr < 0 or nc < 0 or nr >= len(grid) or nc >= len(grid[0]) or grid[nr][nc] != "1": 
                        continue
                    q.append((nr, nc))
                    grid[nr][nc] = "0" 

        ans = 0
        for r in range(len(grid)): 
            for c in range(len(grid[0])): 
                if grid[r][c] == "1": 
                    bfs(r, c)
                    ans += 1

        return ans 
