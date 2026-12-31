class MedianFinder:

    def __init__(self):
        self.minimum = []
        self.maximum = []

    def addNum(self, num: int) -> None:
        if not self.minimum:
            heapq.heappush(self.minimum, num)
        elif num > self.minimum[0]:
            heapq.heappush(self.minimum, num)
        else:
            heapq.heappush(self.maximum, -1 * num)
        if len(self.minimum) > len(self.maximum) + 1:
            num = heapq.heappop(self.minimum)
            heapq.heappush(self.maximum, -1 * num)
        elif len(self.minimum) < len(self.maximum) - 1:
            num = heapq.heappop(self.maximum)
            heapq.heappush(self.minimum, num*-1)


    def findMedian(self) -> float:
        if len(self.minimum) > len(self.maximum):
            return self.minimum[0]
        elif len(self.maximum) > len(self.minimum):
            return self.maximum[0] * -1
        else:
            return (self.maximum[0] * -1 + self.minimum[0])/2
        