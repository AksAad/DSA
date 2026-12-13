class Solution:
    def replaceDigits(self, s: str) -> str:
        i = 0
        s = list(s)
        while i + 1 < len(s):
            s[i+1] = chr(ord(s[i]) + int(s[i+1]))
            i+=2
        return ''.join(s)