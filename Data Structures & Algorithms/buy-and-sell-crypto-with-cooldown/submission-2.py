from functools import cache 
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        @cache
        def dp(i, holdings): 
            #scenarios of i reaching prices wihtout going overbound
            #im neglecting the scenario where we can buy it for 0 


            if i == len(prices) - 1 and holdings != -1:
                return prices[i] - holdings
            
            if i == len(prices) - 1 and holdings == -1:
                return 0 

            if i == len(prices):
                return 0

            if holdings == -1:
                return max(dp(i+1, prices[i]), dp(i+1, -1))

            else:
                return max(dp(i+2, -1) + prices[i] - holdings, dp(i+1, holdings))
        
        return dp(0, -1)



        