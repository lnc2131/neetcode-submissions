import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        nums = [-n for n in nums]
        heapq.heapify(nums) #h as an array in a binary heap structure

        i = 1
        while i < k: 
            heapq.heappop(nums)
            i += 1
            
        element = heapq.heappop(nums)
        
        return -1 * element