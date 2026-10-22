class Solution:
    def arraySum(self, arr):
        # code here
        def Sum(arr, index):
            if index == len(arr): 
                return 0
            return arr[index] + Sum(arr, index+1)
        return Sum(arr, 0)
