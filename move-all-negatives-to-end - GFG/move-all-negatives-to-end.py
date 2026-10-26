class Solution:
    def segregateElements(self, arr):
        # code here
        
        positive=[]
        negative=[]
        for i in range(len(arr)):
            if arr[i]>=0:
                positive.append(arr[i])
            else:
                negative.append(arr[i])
        arr[:] =positive+negative
        