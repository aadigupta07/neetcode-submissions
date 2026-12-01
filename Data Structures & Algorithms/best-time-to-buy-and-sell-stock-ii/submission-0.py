class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # just track smallest, sell if bigger

        profit = 0
        smallest = float('inf')

        for i in range(len(prices)):

            if prices[i] < smallest:
                smallest = prices[i]
            
            if prices[i] > smallest:
                profit += prices[i] - smallest
                smallest = prices[i]
        
        return profit