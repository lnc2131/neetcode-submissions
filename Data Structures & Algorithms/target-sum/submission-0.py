from functools import cache


class Solution:
    def findTargetSumWays(self, nums, target: int) -> int:
        
        @cache
        def dp(i, n): #where at each dp() it tells me how many potential ways I can start building towards the final solution
            if i == len(nums):
                if n == target:
                    return 1 
                else:
                    return 0 
                
            return dp(i+1, n+nums[i]) + dp(i+1, n-nums[i])
        
        return dp(0,0)
    