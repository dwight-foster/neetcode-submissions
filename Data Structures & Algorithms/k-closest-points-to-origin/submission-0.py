class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distance = []
        for (x, y) in points:
            dist = (x**2 + y**2)**(1/2)
            heapq.heappush(distance, [-dist, [x, y]])
            if len(distance) > k:
                heapq.heappop(distance)
        return [point for dist, point in distance] 