class Solution:
    def isValid(self, s: str) -> bool:
        que = []
        open_parentheses = {')': '(', ']': '[', '}':'{'}
        for i in s:
            if i not in open_parentheses:
                que.append(i)
                continue
            c = que.pop() if que else None
            if c != open_parentheses[i]:
                return False
        if len(que) != 0:
            return False
        return True