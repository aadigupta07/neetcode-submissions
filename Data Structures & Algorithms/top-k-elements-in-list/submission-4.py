class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = []
        heap = []

        count = Counter(nums)

        for num, freq in count.items():
            if len(heap) < k or heap[0][0] < freq:
                heapq.heappush(heap, (freq, num))
            
            if len(heap) > k:
                heapq.heappop(heap)
        
        return [num for freq, num in heap]

