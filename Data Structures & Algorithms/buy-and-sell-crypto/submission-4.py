class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        max_price = 0

        for sell in prices:
            max_price = max(max_price, sell - min_price)
            min_price = min(min_price, sell)

            # print(f"{sell=} {min_price=} {max_price=}")

        return max_price