class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        max_profit = 0 
        lowest_price = prices[0] 
        for i in range(1, len(prices)): 
            if prices[i] < lowest_price:
                lowest_price = prices[i] 
            max_profit = max(max_profit, prices[i] - lowest_price)
        
        return max_profit


        #high level, the lowest price must occur before the highest price 
        #brute force 
        """
        for each price in prices:
                look at all the ones after, and calculate potential max profit. O(n^2)


        at each stage, we are either finding a new min, or recording current max profit 
        """

        