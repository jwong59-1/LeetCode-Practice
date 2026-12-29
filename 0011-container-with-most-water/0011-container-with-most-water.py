class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        l,r = 0, n-1
        ans = 0
        while l < r:
            lval, rval = height[l], height[r]
            area = min(lval,rval) * (r - l)

            if rval < lval:
                r -= 1
            else:
                l += 1
            ans = max(area,ans)
        return ans