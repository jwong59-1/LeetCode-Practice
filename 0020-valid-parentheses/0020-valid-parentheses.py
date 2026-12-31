class Solution:
    def isValid(self, s: str) -> bool:
        lr = {")":"(","}":"{","]":"["} #create dict of paren
        stack = []
        
        for b in s:
            if b in lr and stack:
                if stack[-1] == lr[b]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(b)
        return not stack