class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        #LETS DO IT THE STUPID WAY
        seen = {}
        n = len(edges)

        for inc, ext in edges:
            seen[inc] = seen.get(inc,0) + 1
            seen[ext] = seen.get(ext,0) + 1
        
        for key, val in seen.items():
            if val == n:
                return key
        return -1
