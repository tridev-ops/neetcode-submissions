import heapq

class Solution:
    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        while len(self.heap) > self.k:
            heapq.heappop(self.heap)

    def findKthLargest(self, nums: List[int], k: int) -> int:
        self.heap = []
        self.k = k
        for num in nums:
            self.add(num)
        return self.heap[0]