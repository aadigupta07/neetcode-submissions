class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        l = 1
        r = max(piles)
        best = r

        while l <= r:
            mid = (l+r)//2

            count = 0

            for pile in piles:
                if pile%mid == 0:
                    count+=pile//mid
                else:
                    count+=pile//mid + 1
            
            if count <= h:
                best = mid
                r = mid - 1
            else:
                l = mid + 1
        
        return best
            

