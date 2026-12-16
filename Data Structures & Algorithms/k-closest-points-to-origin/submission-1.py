import heapq


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        for p in points:
            p.insert(0, p[0]*p[0] + p[1]*p[1])

        heapq.heapify(points)
        return [heapq.heappop(points)[1:] for _ in range(k)]