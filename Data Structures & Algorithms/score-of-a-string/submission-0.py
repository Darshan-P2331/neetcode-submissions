class Solution:
    def scoreOfString(self, s: str) -> int:
        res = 0
        prev = ord(s[0])
        for i in s:
            curr = ord(i)
            res += abs(curr - prev)
            prev = curr
        return res