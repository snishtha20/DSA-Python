class Solution:
    def isSorted(self, arr):
        # code here
        a = arr.copy()
        a.sort()
        return a == arr