impl Solution {
    pub fn max_profit(prices: Vec<i32>) -> i32 {
        let mut max_price = 0;
        let mut min_price = prices[0];

        for &sell in &prices {
            max_price = max_price.max(sell - min_price);
            min_price = min_price.min(sell);
        }
        max_price
    }
}
