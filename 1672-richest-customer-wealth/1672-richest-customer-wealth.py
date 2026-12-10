class Solution:
    def maximumWealth(self, accounts):
        max_wealth = 0
        for i in accounts:
            total = 0
            for j in i:
                total += j
            if total > max_wealth:
                max_wealth = total
        return max_wealth