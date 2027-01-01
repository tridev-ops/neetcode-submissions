import heapq


class Twitter:
    def __init__(self):
        self.followMap = {}
        self.tweetMap = {}
        self.count = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.count += 1
        self.tweetMap[userId] = self.tweetMap.get(userId, []) + [(self.count, tweetId)]


    def getNewsFeed(self, userId: int) -> List[int]:
        tweets = []
        for followee in self.followMap.get(userId, set()):
            tweets += self.tweetMap.get(followee, [])

        tweets += self.tweetMap.get(userId, [])

        ans = []
        heapq.heapify_max(tweets)
        while tweets and len(ans) < 10:
            x = heapq.heappop_max(tweets)
            ans.append(x[1])
        return ans

    def follow(self, followerId: int, followeeId: int) -> None:
        followees = self.followMap.get(followerId, set())
        followees.add(followeeId)
        self.followMap[followerId] = followees
       

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followMap.get(followerId, set()).discard(followeeId)
