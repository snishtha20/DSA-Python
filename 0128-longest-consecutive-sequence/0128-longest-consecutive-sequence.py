class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        set_nums = set(nums)
        start = 0 
        max_count = 0
        for num in set_nums:
            if num-1 not in set_nums:
                current = num
                count =0
                while current in set_nums:
                    count+=1
                    current+=1                
                max_count = max(max_count, count)
        return max_count


            
        