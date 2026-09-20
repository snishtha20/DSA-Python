class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        a = {}
        b = {}
        for i in range(len(s)):
            a[s[i]] = a.get(s[i], 0) +1
        for j in range(len(s)):
            b[t[j]] = b.get(t[j], 0) +1
        return a == b

        