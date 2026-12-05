class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        mini = float('inf')
        diff = 0
        max_diff = float('-inf')

        for price in prices:

            if price<mini:
                mini=price
            diff = price-mini
            if diff>max_diff:
                max_diff=diff
            

        return max_diff