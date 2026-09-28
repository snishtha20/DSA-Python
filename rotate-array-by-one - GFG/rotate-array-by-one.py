class Solution:
    def rotate(self, arr: list[int]) -> None:
        # code here
        n = len(arr)
        temp = arr[n-1]
        for i in range(n-2, -1, -1):
           arr[i+1] = arr[i]
        arr[0] = temp