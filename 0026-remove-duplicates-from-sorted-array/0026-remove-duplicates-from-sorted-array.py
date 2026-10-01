class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        # Method - 1
        # seen ={}
        # for i in range(len(nums)):
        #     seen[nums[i]] = seen.get(nums[i], 0)+1
        
        # a = len(seen.keys())
        # for i, key in enumerate(seen.keys()):
        #     nums[i] = key            
            
        # return a

        # Method - 2
        # if len(nums) == 1:
        #     return 1
        # i =0
        # j =i+1
        # while j<len(nums):
        #     if nums[i] != nums[j]:
        #         i+=1
        #         nums[i],nums[j] = nums[j], nums[i]
        #     j+=1
           
        # return i+1

        # Method -3
        pos =1
        for i in range(1,len(nums)):
            if nums[i] != nums[i-1]:
                nums[pos] = nums[i]
                pos+=1
        return pos    
