class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        chars = [0] * 26
        for i,j in zip(s,t):
            chars[ord(i) - ord('a')] += 1
            chars[ord(j) - ord('a')] -= 1
        return all(c == 0 for c in chars)