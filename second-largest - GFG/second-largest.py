class Solution:
    def getSecondLargest(self, arr):
        # code here
        a = max(arr)
        second =0
        for i in range(len(arr)):
            if arr[i]<a:
                second = max(second, arr[i])
        if second == 0:
            return -1
        return second