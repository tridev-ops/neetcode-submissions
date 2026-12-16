class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        res = max(piles)
        l, r = 1, max(piles)
        m = l + (r - l) // 2

        while l <= r:
            m = l + (r - l) // 2
            hour = 0

            for p in piles:
                hour += (p + m - 1) // m

            if hour <= h:
                res = m
                r = m - 1
            else:
                l = m + 1

        return res
