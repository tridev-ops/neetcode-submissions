import heapq


class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)

        while len(stones) > 1:
            y = heapq.heappop_max(stones)
            x = heapq.heappop_max(stones)

            if x < y:
                y -= x
                heapq.heappush_max(stones, y)

        return 0 if not stones else stones[0]
