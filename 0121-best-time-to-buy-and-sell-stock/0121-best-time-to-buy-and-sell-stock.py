class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = prices[0]
        profit =0 
        max_profit =0
        for i in range(1,len(prices)):
            min_price = min(min_price, prices[i])
            profit = prices[i] - min_price
            max_profit = max(max_profit, profit)
        return max_profit