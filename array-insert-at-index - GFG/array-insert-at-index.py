class Solution:
    def insertAtIndex(self, arr, index, val):
        # code here
        # if index>len(arr)-1:
        #     arr.append(val)
        #     return arr
        # # dummy to increase size 
        # arr.append(None)
        # for i in range(len(arr)-1, index, -1):
        #     arr[i] = arr[i-1]
        # arr[index] = val
        # return arr
        
        # 2nd method: built-in
        arr.insert(index, val)
        return arr