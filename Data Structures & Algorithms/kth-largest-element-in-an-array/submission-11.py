import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        """
        nums = [2,3,1,5,4], k = 2, currect output = 4 
                      i 
                    
        heap = [4 5]
        
        essentially my heap is only the k largest towards the end 
        
        

        """
        heap = nums[:k] 
        heapq.heapify(heap)#essentailly we have a heap of only k size, the "current" but incorrect kth largets element will be at nums[-1]
        for x in nums[k:]:
            heapq.heappushpop(heap, x)
            
        return heap[0]
    
    """

        heap = nums[:k]
        heapq.heapify(heap)

        # 2. For each remaining element, push and pop in one step
        for x in nums[k:]:
            heapq.heappushpop(heap, x)

        # 3. The root is the kth largest
        return heap[0]


    """