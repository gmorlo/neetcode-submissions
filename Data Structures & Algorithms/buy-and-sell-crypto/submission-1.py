class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        max_price = 0
        profit = 0
        for v in prices:

            if v < min_price:
                min_price = v
            
            if profit < v - min_price:
                profit = v - min_price
                max_price = v

            # print(f"{v=} {min_price=} {max_price=} {profit=}")

        return profit