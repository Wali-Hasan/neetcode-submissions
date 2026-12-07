class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        sell = prices[-1]
        res = 0
        for p in reversed(prices):
            sell = max(p, sell)

            if p < sell: 
                res += sell - p
                sell = p
        return res 

