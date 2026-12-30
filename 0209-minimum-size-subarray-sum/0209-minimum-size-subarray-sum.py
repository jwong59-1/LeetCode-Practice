class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        ans, curramt = math.inf, 0
        n, l = len(nums), 0

        for r in range(n):
            curramt += nums[r]
            while curramt >= target:
                ans = min(ans,r - l + 1)
                curramt -= nums[l]
                l += 1
                
        return ans if ans != math.inf else 0


