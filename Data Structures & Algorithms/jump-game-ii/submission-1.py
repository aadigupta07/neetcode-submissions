class Solution:
    def jump(self, nums: List[int]) -> int:

        if nums[0] >= len(nums)-1:
            return 0

        count = 0
        i = 0
        while i < len(nums):
            
            jump = nums[i]
            if i + jump >= len(nums)-1:
                return count + 1

            best = i + jump

            count+=1
            for j in range(i + 1, i + jump + 1):
                total = j + nums[j]
                
                if total > best:
                    best = total
                    i = j
        
        return -1