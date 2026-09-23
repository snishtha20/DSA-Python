class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        seen = {}
        for i in range(len(nums)):
            seen[nums[i]] = seen.get(nums[i], 0) +1
        for key, value in seen.items():
            if value> len(nums)//2:
                return key
             