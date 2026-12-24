class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        seen = set()

        for n in nums:
            seen.add(n)
        
        longest = 0

        for n in seen:
            count = 0
            curr = n
            if n - 1 not in seen:
                while curr in seen:
                    curr += 1
                    count += 1
                longest = max(longest,count)
        return longest