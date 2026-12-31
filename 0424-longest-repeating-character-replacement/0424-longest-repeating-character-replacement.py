class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ans, maxfreq = 0 , 0
        l, n = 0, len(s)

        seen = [0]*26

        for r in range(n):
            idx = ord(s[r])-ord('A')
            seen[idx] += 1
            maxfreq = max(maxfreq,seen[idx])
            while r - l + 1 - maxfreq > k:
                lidx = ord(s[l])-ord('A')
                seen[lidx] -= 1
                maxfreq = max(seen)
                l += 1
            ans = max(ans,r - l + 1)
        return ans
            



                


