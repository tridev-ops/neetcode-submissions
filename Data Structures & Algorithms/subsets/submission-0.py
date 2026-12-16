class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        self.res = []
        
        def rec(i, l):
            if i == len(nums):
                self.res.append(l[:])
                return

            # include
            l.append(nums[i])
            rec(i+1, l)

            # not include
            l.pop(-1)
            rec(i+1, l)

        rec(0, [])
        return self.res