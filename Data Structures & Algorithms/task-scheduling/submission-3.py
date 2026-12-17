from collections import deque
import heapq


class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        q = deque()
        fq = {}
        time = 0

        for t in tasks:
            fq[t] = fq.get(t, 0) + 1

        heap = list(fq.values())
        heapq.heapify_max(heap)

        while heap or q:
            if not heap and q and time < q[0][1]:
                time = q[0][1]
            else:
                time += 1

            while q and q[0][1] <= time:
                x = q.popleft()[0]
                heapq.heappush_max(heap, x)

            if heap:
                cur = heapq.heappop_max(heap)
                if cur - 1 > 0:
                    q.append((cur - 1, time + n + 1))

        return time
