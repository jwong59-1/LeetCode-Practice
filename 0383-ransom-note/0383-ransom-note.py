class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        seen = [0]*26
        for letter in magazine:
            seen[ord(letter)-ord('a')] += 1
        
        for l in ransomNote:
            if seen[ord(l)-ord('a')] <= 0:
                return False
            seen[ord(l)-ord('a')] -= 1
        return True