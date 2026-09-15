class Solution:
    def armstrongNumber (self, n):
        # code here 
        num = n
        pow = len(str(n))
        result = 0
        while num>0:
            ld = num%10
            result+= ld**pow
            num = num//10
        return result == n