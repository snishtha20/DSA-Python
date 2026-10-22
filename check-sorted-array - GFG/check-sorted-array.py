class Solution:
    def isSorted(self, arr):
        # code here
        # a = arr.copy()
        # a.sort()
        # return a == arr
        
        # 2nd method 
        def check(nums,i):
            if i == len(nums)-1: 
                return True
            if nums[i]>nums[i+1]: 
                return False
            return check(nums,i+1)
        return check(arr, 0)