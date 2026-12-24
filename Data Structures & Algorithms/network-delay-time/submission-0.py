

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        #djkstras 

        adj = defaultdict(list)
        for ui, vi, ti in times:
            adj[ui].append((vi, ti)) 

        pq = [] 
        max_dist = [float('inf')] * (n + 1)
        max_dist[0] = -1 
        
        heapq.heappush(pq, (k, 0))
        max_dist[k] = 0 

        while pq: 
            u, dist_u = heapq.heappop(pq)
            for v, u_to_v in adj[u]:
                curr_dist = dist_u + u_to_v
                if curr_dist < max_dist[v]:
                    max_dist[v] = curr_dist
                    heapq.heappush(pq, (v, curr_dist))
            
        print(max_dist)
        for x in max_dist:
            if x == float('inf'):
                return -1 

        return max(max_dist)

