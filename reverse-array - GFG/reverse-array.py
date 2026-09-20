class Solution:
    def reverseArray(self, arr):
        # code here
        def helper(i,j,arr):
            if i>=j:
                return
            arr[i], arr[j] = arr[j], arr[i]
            helper(i+1, j-1, arr)
        helper(0, len(arr)-1, arr)
        return arr
        