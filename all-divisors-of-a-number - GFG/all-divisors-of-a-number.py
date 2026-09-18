from math import sqrt
class Solution:
    def getDivisors(self, n):
        # code here
        list=[]
        for i in range(1, int(sqrt(n))+1):
            if n%i == 0:
                list.append(i)
                if n//i != i:
                    list.append(n//i)
        list.sort()
        return list