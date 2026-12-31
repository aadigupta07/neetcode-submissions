class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        longest = 0

        for num in nums:
            if num-1 in seen:
                continue
            
            # else
            count = 0
            curr = num
            while curr in seen:
                count+=1
                curr+=1

                longest = max(longest, count)

        return longest