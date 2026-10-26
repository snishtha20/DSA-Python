class Solution:
    def getSecondLargest(self, arr):
        # code here
        a = max(arr)
        second =float('-inf')
        for i in range(len(arr)):
            if arr[i]<a:
                second = max(second, arr[i])
        if second == float('-inf'):
            return -1
        return second