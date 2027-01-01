class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        
        l = prices[0]
        r = prices[0]
        profit = 0
        max_profit = 0

        



        for r in prices:
            if r < l :
               l = r
            else:
                profit = r - l
            max_profit = max(max_profit,profit)
        return max_profit

        