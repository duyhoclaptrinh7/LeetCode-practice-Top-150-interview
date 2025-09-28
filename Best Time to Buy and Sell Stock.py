class Solution(object):
    def maxProfit(self, prices):
        min_price = float('inf')
        max_profit = 0

        for p in prices:
            if p < min_price:
                min_price = p
            else:
                profit_if_sold = p - min_price
                if profit_if_sold > max_profit:
                    max_profit = profit_if_sold

        return max_profit