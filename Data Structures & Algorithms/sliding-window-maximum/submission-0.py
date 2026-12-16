class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        ans = []
        for i in range(k, len(nums)+1):
            mx = max(nums[i-k: i])
            ans.append(mx)
        return ans

