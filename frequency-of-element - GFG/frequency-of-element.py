class Solution:
    def findFrequency(self, arr, x):
        # code here
        count = 0
        for i in range(len(arr)):
            if x == arr[i]:
                count+=1
        return count