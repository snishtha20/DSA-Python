class Solution:
       
    def lcm(self, a, b):
        # code here
        def get_gcd(n1,n2):
            return n1 if n2==0 else get_gcd(n2, n1%n2)
        
        lcm = (a*b)/get_gcd(a,b)
        return int(lcm)