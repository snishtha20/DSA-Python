from collections import Counter
class Solution:
    def checkPermutation(self, a: list[int], b: list[int]) -> bool:
        # code here
        if len(a) != len(b): 
            return False
        
        
        return Counter(a) == Counter(b)