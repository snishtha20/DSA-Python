from math import sqrt
class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        if num ==1:
            return False
        n = num
        result =0
        for i in range(1, int(sqrt(n))+1):
            if num%i ==0:
                result+=i
                if num//i !=i and num//i!= n:
                    result += num//i
        return result == num
        