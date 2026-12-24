from functools import cache
class Solution:
    def rob(self, nums) -> int:
        
        n = len(nums)
        if n == 0:
            return 0
        if n == 1:
            return nums[0]
            
        @cache 
        def dp(i):
            if i >= len(nums):
                return 0 
            
            return max(dp(i+2) + nums[i], dp(i+1))
        
        
        first = dp(1)
        
        nums = nums[:-1]
        dp.cache_clear()
        second = dp(0)

        return max(first, second)
    
    
