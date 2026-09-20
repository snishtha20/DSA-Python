class Solution:
    def isPalindrome(self, s: str) -> bool:
        str = s.lower()
        t = ''
        for i in str:
            if i.isalnum() == True:
                t += i
        return t == t[::-1]       