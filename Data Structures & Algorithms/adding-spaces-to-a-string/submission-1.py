class Solution:
    def addSpaces(self, s: str, spaces: List[int]) -> str:
        pieces = []
        start = 0
        for i in spaces:
            pieces.append(s[start:i])
            pieces.append(" ")
            start = i
        pieces.append(s[start:])
        return "".join(pieces)
