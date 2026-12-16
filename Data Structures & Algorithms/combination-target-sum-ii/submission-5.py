class Solution:
    def combinationSum2(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        nums.sort()

        def rec(i, sum, combo):
            if sum == target:
                res.append(combo.copy())
                return
            if sum > target or i == len(nums):
                return

            combo.append(nums[i])
            rec(i + 1, sum + nums[i], combo)
            combo.pop()

            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1
            rec(i + 1, sum, combo)

        rec(0, 0, [])
        return res
