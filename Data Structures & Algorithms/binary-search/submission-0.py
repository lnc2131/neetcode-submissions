class Solution:            
    def search(self, nums: List[int], target: int) -> int:
        def binary_search(nums, target):
            l, r = -1, len(nums)
            while l + 1 < r: 
                mid = (l+r)//2
                if nums[mid] <= target:
                    l = mid
                else:
                    r = mid 
            return l
        
        idx = binary_search(nums, target)
        if nums[idx] == target:
            return idx
        return -1 
