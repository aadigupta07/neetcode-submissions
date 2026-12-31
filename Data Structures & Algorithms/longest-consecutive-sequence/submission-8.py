class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        longest = 0

        for num in nums:
            if num-1 in seen:
                continue
            
            # else
            count = 0
            while num in seen:
                count+=1
                num+=1

                longest = max(longest, count)

        return longest