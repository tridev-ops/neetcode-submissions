class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        self.res = []
        
        def rec(i, l):
            if i == len(nums):
                if sorted(l[:]) not in self.res:
                    self.res.append(sorted(l[:]))
                return

            # include
            l.append(nums[i])
            rec(i+1, l)

            # not include
            l.pop(-1)
            rec(i+1, l)

        rec(0, [])
        return self.res