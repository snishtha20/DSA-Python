class Solution:
    def intersectSize(self,a, b):
        # code here
        set_b = set(b)
        count = 0
        for i in range(len(a)):
            if a[i] in set_b:
                count+=1
        
        return count
                