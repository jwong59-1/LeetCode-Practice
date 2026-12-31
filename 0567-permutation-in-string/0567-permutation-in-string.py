class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        seen1 = [0]*26
        seen2 = [0]*26
        m, n = len(s1), len(s2)

        if m > n:
            return False

        for i in range(m):
            seen1[ord(s1[i])-ord("a")] += 1
            seen2[ord(s2[i])-ord("a")] += 1
        
        if seen1 == seen2:
            return True

        l = 0
        for j in range(m,n):
            seen2[ord(s2[l])-ord('a')] -= 1
            l += 1
            seen2[ord(s2[j])-ord('a')] += 1
            if seen1 == seen2:
                return True
            

        return False