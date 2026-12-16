class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        self.res = []
        nums.sort()

        def rec(i, l):
            if i == len(nums):
                # if sorted(l[:]) not in self.res:
                    # self.res.append(sorted(l[:]))
                self.res.append(l[:])
                return

            # include
            l.append(nums[i])
            rec(i+1, l)

            # not include
            l.pop(-1)

            while i+1 < len(nums) and nums[i] == nums[i+1]:
                i+=1
            rec(i+1, l)

        rec(0, [])
        return self.res