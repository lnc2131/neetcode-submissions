
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        dp = [0] * len(nums) 
        dp[0] = nums[0]
        global_max = dp[0]
        for i in range(1, len(nums)):
            dp[i] = max(dp[i-1] + nums[i], nums[i]) 
            global_max = max(global_max, dp[i])


        return global_max
