class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        seen = {}
        for l in s:
            seen[l] = seen.get(l,0) + 1
        total = len(seen.keys())
        count = i = 0
        seenlist = sorted(seen.values())
        while total > k:
            c = seenlist[i]
            total -= 1
            count += c
            i += 1
        return count
