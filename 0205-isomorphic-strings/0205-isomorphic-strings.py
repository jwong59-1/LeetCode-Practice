class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        seenS = {}
        seenT = {}
        if len(s) != len(t):
            return False
        for i in range(len(s)):
            letterS, letterT = s[i], t[i]
            if (letterS in seenS and seenS[letterS] != letterT):
                return False
            if (letterT in seenT and seenT[letterT] != letterS):
                return False
            seenS[letterS] = letterT
            seenT[letterT] = letterS
        return True



