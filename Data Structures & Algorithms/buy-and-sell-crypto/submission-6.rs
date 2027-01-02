impl Solution {
    pub fn max_profit(prices: Vec<i32>) -> i32 {
        let mut min_price = prices[0];
        let mut profit = 0;

        for &v in &prices {
            min_price = min_price.min(v);

            profit = profit.max(v - min_price);
        }
        profit
    }
}
