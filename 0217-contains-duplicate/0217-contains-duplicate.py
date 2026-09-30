class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        set_nums = set()
        for x in nums:
            if x not in set_nums:
                set_nums.add(x)
            else:
                return True
        return False
            