class Solution:
    def removeDuplicates(self, arr):
        # code here 
        
        seen = {}
        for i in range(len(arr)):
            seen[arr[i]] = seen.get(arr[i], 0)+1
        a = []
        for key in seen.keys():
            a.append(key)
        return a