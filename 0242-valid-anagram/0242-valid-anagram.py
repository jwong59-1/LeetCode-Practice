class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        seen = Counter()

        for l in s:
            seen[l] += 1
        for letter in t:
            if not seen[letter] or seen[letter] == 0:
                return False 
            seen[letter] -= 1
            if seen[letter] == 0:
                del seen[letter]
        return True