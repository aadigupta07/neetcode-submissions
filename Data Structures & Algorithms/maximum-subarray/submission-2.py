class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maximum = float('-inf')
        total = float('-inf')
        for num in nums:
            total = max(total + num, num)
            maximum = max(maximum, total)
        
        return maximum
            