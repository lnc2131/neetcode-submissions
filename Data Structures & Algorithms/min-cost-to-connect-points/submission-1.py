import heapq
from collections import defaultdict
    
class Solution:
    def minCostConnectPoints(self, points) -> int:
        
        adj = defaultdict(list)
        
        for i in range(len(points)):
            for j in range(i + 1, len(points)):
                distance = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
                adj[i].append((distance, j))
                adj[j].append((distance, i))
                
        
        pq = [] 
        visited = [False] * len(points)
        
        heapq.heappush(pq, (0, 0))
        
        total = 0 
        while pq:
            distance, u = heapq.heappop(pq)
            if visited[u]:
                continue 
            
            visited[u] = True 
            total += distance
            
            for cost, v in adj[u]: 
                if not visited[v]:
                    heapq.heappush(pq, (cost, v)) 
                
        return total
                
                