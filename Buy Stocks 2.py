from typing import List
 
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        profit = 0

        for i in range(1, len(prices)):
            if prices[i] > prices[i-1]:
                print(f"current buy price is {prices[i-1]}")
                print(f"current sell price is {prices[i]}")
                gain = prices[i] - prices[i-1] 
                print(f"gain is {gain}")
                profit += gain
                print(f"profit is {profit}")

        return profit
        

bruh = Solution()

print(bruh.maxProfit([7,1,5,3,6,4]))
