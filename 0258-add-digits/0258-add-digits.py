class Solution:
    def addDigits(self, num: int) -> int:
        n = num        
        while n>=10:
            result=0
            while n>0:
                ld = n%10
                result+=ld
                n=n//10
            n = result
        return n
        