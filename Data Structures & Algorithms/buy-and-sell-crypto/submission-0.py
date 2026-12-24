class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        lowest_price = float('inf')
        max_p = float('-inf')
        for p in prices:
            lowest_price = min(p, lowest_price)
            curr_profit = p - lowest_price 
            max_p = max(curr_profit, max_p)
        
        return max_p
            