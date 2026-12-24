import heapq 
import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        pq = []
        
        for point in points: 
            x1, y1 = point[0], point[1]
            
            distance = (x1*x1 + y1*y1) ** 0.5
            heapq.heappush(pq, (-distance, point))
            
            if len(pq) > k:
                heapq.heappop(pq)
            
        
        res = []
        for i in range(k):
            yer, point = heapq.heappop(pq)
            
            res.append(point)
            
        return res
