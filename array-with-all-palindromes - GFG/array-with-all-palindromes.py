class Solution:
    def isPalinArray(self, arr):
         # code here
        for a in arr:
            result =0
            num=a
            while num>0:
                ld = num%10
                result= result*10+ld
                num = num//10
            if result!= a:
                return False
        return True
                