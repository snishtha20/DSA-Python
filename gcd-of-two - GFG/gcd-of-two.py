from math import sqrt
class Solution:
    def gcd(self, a, b):
        # code here
        num = min(a, b)
        gcd=1
        for i in range(1, int(sqrt(num))+1):
            if a%i==0 and b%i==0:
                gcd = max(gcd, i)
                
            pair = num//i
            if a%pair==0 and b%pair ==0:
                gcd = max(gcd, pair)
        return gcd