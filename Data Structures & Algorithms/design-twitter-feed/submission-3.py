class Twitter:

    def __init__(self):
        self.follows = defaultdict(set)
        self.tweets = defaultdict(list)
        self.time = 0 

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append([self.time, tweetId])
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        tweets = list(self.tweets.get(userId, []))
        for user in self.follows.get(userId, []):
            tweets.extend(self.tweets[user])
        return [tweetId for _, tweetId in heapq.nlargest(10, tweets)]


    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.follows[followerId]:
            self.follows.get(followerId, set()).remove(followeeId)
