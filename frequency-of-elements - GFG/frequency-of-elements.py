class Solution:
    def countFreq(self, arr):
        #code here
        seen = {}
        for i in range(len(arr)):
            seen[arr[i]] = seen.get(arr[i], 0)+1
        result = list(seen.items())
        return result