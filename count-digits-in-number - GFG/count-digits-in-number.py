class Solution:
    def countDigits(self, n):
        num = n
        count=0
        while num>0:
            count+=1
            num = num//10
        return count
        
