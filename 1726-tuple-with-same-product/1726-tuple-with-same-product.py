
class Solution(object):
    def tupleSameProduct(self, nums):
        count = 0
        pairs = {}
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                product = nums[i] * nums[j]
                if product in pairs:
                    count += pairs[product] * 8
                    pairs[product] += 1
                else:
                    pairs[product] = 1
        return count