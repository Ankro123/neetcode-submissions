class Solution:
    def isValid(self, s: str) -> bool:
        parentheses = {'(' : ')', '{' : '}', '[' : ']'}

        if len(s) % 2 != 0:
            return False 

        op = [] 
        for c in s:
            if c in parentheses:
                op.append(c)
                continue

            if not op:
                return False

            if c == parentheses[op.pop()]: 
                continue
            else:
                return False

        if not op:
            return True
        else:
            return False