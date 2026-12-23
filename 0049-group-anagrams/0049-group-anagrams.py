class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        seen = defaultdict(list)

        for word in strs:
            seen["".join(sorted(word))].append(word)
        

        return [val for val in seen.values()]