import heapq
from collections import *

class Solution:
    def leastInterval(self, tasks, n: int) -> int:
        freq = Counter(tasks)
        heap = []
        
        for cnt in freq.values():
            heapq.heappush(heap, -cnt)
            
        q = deque() #queue will look like [cnt, cooldown]
        time = 0
        while q or heap:
            time += 1
            
            if not heap:#nothing in heap anymore, only in queue left
                time = q[0][1]
            else: # there are still stuff in the heap, 
                task = 1 + heapq.heappop(heap) #we take out the most frequent task, and "do it" 
                if task:
                    #technically process it and just send it back into the queue with one less done right 
                    q.append([task, time +n]) 
                
            if q and time == q[0][1]: #once time finally passes cooldwon period, we can add it back onto the stac
                heapq.heappush(heap, q[0][0]) 
                q.popleft()
        
        return time
    