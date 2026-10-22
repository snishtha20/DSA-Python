class Solution:
    def findMean(self, arr):
        # code here 
        total =0
        for i in range(len(arr)):
            total+=arr[i]
        avg = total/len(arr)
        return int(avg)