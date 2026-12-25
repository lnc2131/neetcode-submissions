class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        #BFS it is important to mark visited as soon as appending to queue 
        pac = set() 
        atl = set() 
        DIRECTIONS = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        ROW = len(heights) 
        COL = len(heights[0]) 

        def bfs(r, c, visited):
            q = deque()
            q.append((r, c))
            visited.add((r, c)) 

            while q:
                curr = q.popleft() 
                row, col = curr[0], curr[1] 
                curr_height = heights[row][col]
                for dr, dc in DIRECTIONS: 
                    nr, nc = row + dr, col + dc 
                    if (nr, nc) not in visited and nr >= 0 and nc >= 0 and nr < ROW and nc < COL and heights[nr][nc] >= curr_height: 
                        q.append((nr, nc))
                        visited.add((nr, nc))
                         

        for r in range(ROW): 
            bfs(r, 0, pac)

        for c in range(COL): 
            bfs(0, c, pac)
        
        for r in range(ROW): 
            bfs(r, COL-1, atl)

        for c in range(COL): 
            bfs(ROW-1, c, atl)
        
        islands = [] 
        for pair in atl: 
            if pair in pac: 
                islands.append(pair) 

        return islands  



            
            