class Solution:
    def isPalindrome(self, arr):
        # code here
        result = []
        i=len(arr)-1
        while i>=0:
            result.append(arr[i])
            i-=1
        return arr == result
