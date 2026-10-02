class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        n = len(nums)
        seen = {}
        elements =[]
        for i in range(len(nums)):
            seen[nums[i]] = seen.get(nums[i], 0)+1
        for key, value in seen.items():
            if value> n//3:
                elements.append(key)
        return elements