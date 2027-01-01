import heapq


class Twitter:
    def __init__(self):
        self.followMap = {}
        self.tweetMap = {}
        self.count = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.count+=1
        self.tweetMap.setdefault(userId, []).append((self.count, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        maxHeap = []
        ans = []
        users = self.followMap.get(userId, set()).copy()
        users.add(userId)

        for u in users:
            if not self.tweetMap.get(u, []):
                continue
            idx = len(self.tweetMap[u]) - 1
            (count, tweetId) = self.tweetMap[u][idx]
            maxHeap.append((count, tweetId, u, idx))
        heapq.heapify_max(maxHeap)

        while maxHeap and len(ans) < 10:
            (count, tweetId, u, idx) = heapq.heappop_max(maxHeap)
            ans.append(tweetId)
            if idx > 0:
                (count, tweetId) = self.tweetMap[u][idx - 1]    
                heapq.heappush_max(maxHeap, (count, tweetId, u, idx - 1))
        return ans

    def follow(self, followerId: int, followeeId: int) -> None:
        followees = self.followMap.get(followerId, set())
        followees.add(followeeId)
        self.followMap[followerId] = followees

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followMap.get(followerId, set()).discard(followeeId)
