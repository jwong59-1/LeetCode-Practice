class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = 0
        seen = {}

        for st in arr:
            seen[st] = seen.get(st,0) + 1

        for st in arr:
            if seen[st] > 1:
                continue
            count += 1
            if count == k:
                return st
        return ""