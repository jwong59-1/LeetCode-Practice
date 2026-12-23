class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        seen = Counter()

        for num in nums:
            seen[num] += 1
        
        ans = []
        srt = sorted(seen.items(), key=lambda item: item[1],reverse=True)

        for i in range(k):
            ans.append(srt[i][0])
        return ans