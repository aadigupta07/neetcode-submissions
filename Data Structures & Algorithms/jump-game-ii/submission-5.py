class Solution:
    def jump(self, nums: List[int]) -> int:
        count = 0
        i = 0
        while i < len(nums)-1:
            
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
        
        return count