class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        seen ={}
        for i in range(len(nums)):
            seen[nums[i]] = seen.get(nums[i], 0)+1
        
        a = len(seen.keys())
        for i, key in enumerate(seen.keys()):
            nums[i] = key            
            
        return a
