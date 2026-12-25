class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        #start DFS or BFS from each edge to see if we can reach Each Cell? 
        #In a standard DFS or BFS, DFS we check visited , in range at the top of the call. return if it doesnt match. BFS we check it before we even add it to queue 

        pac = set() 
        atl = set() 
        DIRECTIONS = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        ROW = len(heights) 
        COL = len(heights[0]) 

        def dfs(r, c, visited, previous_height):
            if r < 0 or c < 0 or r >= ROW or c >= COL or (r, c) in visited or previous_height > heights[r][c]: 
                return 
            visited.add((r, c))
            for dr, dc in DIRECTIONS: 
                nr, nc = r + dr, c + dc
                dfs(nr, nc, visited, heights[r][c]) 
            

        for r in range(ROW): 
            dfs(r, 0, pac, heights[r][0])

        for c in range(COL): 
            dfs(0, c, pac, heights[0][c])
        
        for r in range(ROW): 
            dfs(r, COL-1, atl, heights[r][COL-1])

        for c in range(COL): 
            dfs(ROW-1, c, atl, heights[ROW-1][c])
        
        islands = [] 
        for pair in atl: 
            if pair in pac: 
                islands.append(pair) 

        return islands  



            
            