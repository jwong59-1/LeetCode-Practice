class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        maxlen = 2*n
        stack = [("",0,0)]
        ans = []

        while stack:
            st, opn, clo = stack.pop()
            if len(st) == maxlen:
                ans.append(st)
            if opn < n:
                stack.append((st + "(",opn+1,clo))
            if clo < opn:
                stack.append((st + ")",opn,clo+1))
        return ans

        