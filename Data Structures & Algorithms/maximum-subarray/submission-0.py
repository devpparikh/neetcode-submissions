class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        curr = float("-inf")
        res = curr

        for num in nums:
            curr = max(num, curr+num)
            res = max(res, curr)
        
        return res