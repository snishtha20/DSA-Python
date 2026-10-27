class Solution:

    def reverseInGroups(self, arr, k):
        """code here"""
        start =0
        
        while start<len(arr):
            left = start
            right = min(start+k-1, len(arr)-1)
            def reverse(left, right):
                while left<right:
                    arr[left], arr[right] = arr[right],arr[left]
                    left+=1
                    right-=1
            
            reverse(left,right)
            start += k 
          