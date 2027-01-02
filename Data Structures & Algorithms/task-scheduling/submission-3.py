class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        queue = deque()

        heap = [(-freq, task) for task, freq in count.items()]
        heapq.heapify(heap)

        time = 0

        while heap or queue:
            if queue and time == queue[0][0]: # free up finished from queue
                t, f, ta = queue.popleft()
                heapq.heappush(heap, (-f, ta))

            if not heap:
                time += 1
                continue

            freq, task = heapq.heappop(heap)
            freq *= -1
            freq-=1
            
            if freq > 0:
                queue.append((time+n+1, freq, task))

            time += 1
        
        return time


