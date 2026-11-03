class Solution:
    def getMoreAndLess(self, arr, target):
        # code here
        min_count=0
        max_count=0
        for i in range(len(arr)):
            if arr[i]<=target:
                min_count+=1
            if arr[i]>=target:
                max_count+=1
        return [min_count, max_count]