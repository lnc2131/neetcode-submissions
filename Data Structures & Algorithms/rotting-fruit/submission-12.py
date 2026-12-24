class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        n, m = len(grid), len(grid[0])
        visited = [[float('inf') for _ in range(m)] for _ in range(n)]

        def bfs(i, j):
            q = deque() 
            q.append([i, j, 0])
            visited[i][j] = 0

            while q:
                package = q.popleft() 
                row = package[0]
                col = package[1] 
                time = package[2]

                dire = [(1,0), (0, 1), (-1, 0), (0, -1)]
                
                for li, lj in dire:
                    ni, nj = li + row, lj + col 
                    new_time = time + 1
                    if 0 <= ni < len(grid) and 0 <= nj < len(grid[0]) and grid[ni][nj] != 0:
                        if  new_time < visited[ni][nj]:
                            visited[ni][nj] = new_time
                            q.append([ni, nj, new_time])
            
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    bfs(i, j)
        
        max_out = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] != 0:
                    if grid[i][j] == 1 and visited[i][j] == float('inf'):
                        return -1
                    else:
                        max_out = max(visited[i][j], max_out)
        
        return max_out

