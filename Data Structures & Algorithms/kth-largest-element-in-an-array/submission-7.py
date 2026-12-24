import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # 1. Build a min-heap with the first k elements
        heap = nums[:k]
        heapq.heapify(heap)

        # 2. For each remaining element, push and pop in one step
        for x in nums[k:]:
            heapq.heappushpop(heap, x)

        # 3. The root is the kth largest
        return heap[0]