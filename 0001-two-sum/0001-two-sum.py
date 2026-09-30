class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i in range(len(nums)):
            needed = target-nums[i]
            if needed not in seen:
                seen[nums[i]] = i
            else:
                return [i, seen[needed]]