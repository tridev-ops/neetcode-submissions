class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        self.res = []
        def rec(i, sum, combo):
            if sum == target:
                self.res.append(combo[:])
                return
            
            for j in range(i, len(nums)):
                if sum+nums[j] <= target:
                    combo.append(nums[j])
                    rec(j, sum+nums[j], combo)
                    combo.pop(-1)

        rec(0, 0, [])
        return self.res