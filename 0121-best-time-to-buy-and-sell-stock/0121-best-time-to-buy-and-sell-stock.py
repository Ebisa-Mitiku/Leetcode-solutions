class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        profit=0
        minCost=prices[0]

        for i in range(1,len(prices)):
            currentProfit=(prices[i]-minCost)

            if currentProfit>profit:
                profit=currentProfit
            
            if prices[i]<minCost:
                minCost=prices[i]
        return profit

        