class Twitter:

    def __init__(self):
        self.following = defaultdict(set)
        self.tweets = defaultdict(list)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time, tweetId))
        self.time+=1

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []

        for time, tweet in self.tweets[userId][-10:]:
            if len(heap) < 10:
                heapq.heappush(heap, (time, tweet))
                
            elif time > heap[0][0]:
                heapq.heappop(heap)
                heapq.heappush(heap, (time, tweet))

        for followee in self.following[userId]:
            for time, tweet in self.tweets[followee][-10:]:
                if len(heap) < 10:
                    heapq.heappush(heap, (time, tweet))
                
                elif time > heap[0][0]:
                    heapq.heappop(heap)
                    heapq.heappush(heap, (time, tweet))

        return [tweet for time, tweet in sorted(heap, reverse=True)]

        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)

        
