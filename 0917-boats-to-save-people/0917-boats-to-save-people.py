class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        people.sort()
        n = len(people)
        l,r = 0, n-1
        ans = 0
        while l <= r:
            combo = people[l] + people[r]
            if combo <= limit:
                l += 1
            r -= 1
            ans += 1
        return ans
        

                