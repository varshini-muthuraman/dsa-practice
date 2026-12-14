class Solution:
    def maxProfit(self,prices:list[int])->int:
        profit = 0
        minPrice = prices[0]
        for price in prices:
            if price<minPrice:
                minPrice = price
            elif price-minPrice>profit:
                profit = price-minPrice
        return profit
    
sol = Solution()
print(sol.maxProfit([7,1,5,3,6,4]))