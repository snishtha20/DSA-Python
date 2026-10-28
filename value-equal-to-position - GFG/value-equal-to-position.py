class Solution:
    def valEqualToPos(self, arr):
        # code here
        result =[]
        for i in range(1,len(arr)+1):
            if i == arr[i-1]:
                result.append(i)
        return result