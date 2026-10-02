class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        # Method -1
        # set_nums= set()
        # for i in nums:
        #     if i not in set_nums:
        #         set_nums.add(i)
        #     else:
        #         set_nums.remove(i)
        # return set_nums.pop()
        
        # Method-2
        result =0
        for i in nums:
            result= i^result
        return result