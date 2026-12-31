class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        stack = []
        ans = [0]*len(temperatures)

        for i, temp in enumerate(temperatures):
            while stack and temp > stack[-1][1]:
                idx, val = stack.pop()
                ans[idx] = i - idx
            stack.append((i,temp))
        return ans 
