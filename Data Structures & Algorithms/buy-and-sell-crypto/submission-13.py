class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        j = len(prices) -1
        i = len(prices) - 2
        best = max(0,prices[j] - prices[i])
        while i > 0:
            if prices[i] > prices[j]:
                    j = i
            i-=1
            if prices[i] > prices[j]:
                    j = i
            while i> 0 and prices[i-1] < prices[i]:
                i-=1
                
            best = max(best, prices[j]- prices[i])
            while i < j and prices[j-1] > prices[j]:
                j-=1  
            best = max(best, prices[j]- prices[i])
        return best