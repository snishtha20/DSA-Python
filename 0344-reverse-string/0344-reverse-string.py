class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        def reverse_S(s,i,j):
            if i>=j:
                return
            s[i],s[j] = s[j],s[i]
            return reverse_S(s, i+1, j-1)
        reverse_S(s, 0, len(s)-1)
        return s