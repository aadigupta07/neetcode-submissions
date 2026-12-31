class Solution:
    def trap(self, height: List[int]) -> int:
        before = [0] * len(height)
        before[0] = height[0]

        for i in range(1, len(height)):
            before[i] = max(before[i-1], height[i])
        
        after = [0] * len(height)
        after[len(height)-1] = height[len(height)-1]

        for i in range(len(height)-2, -1, -1):
            after[i] = max(after[i+1], height[i])
        
        total = 0
        
        for i in range(len(height)):
            total += min(after[i], before[i]) - height[i]
        
        return total



        
            