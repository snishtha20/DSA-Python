class Solution:
    def countOddEven(self, arr):
        #Code here
        odd =0
        even =0
        for i in range(len(arr)):
            if arr[i]%2==0:
                even+=1
            else:
                odd+=1
        return odd, even