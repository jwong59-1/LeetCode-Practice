class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ans = 0
        l = 0
        n = len(prices)

        for i in range(n):
            if prices[i] < prices[l]:
                l = i
            else:
                ans = max(ans,prices[i]-prices[l])
        return ans