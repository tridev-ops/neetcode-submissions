class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        num_set = set()

        for x in nums:
            if x in num_set:
                return x
            else:
                num_set.add(x)
        return -1
