class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        #LETS DO IT THE SMARTER WAY

        one = edges[0]
        two = edges[1]

        if one[0] == two[0] or one[0] == two[1]:
            return one[0]
        else:
            return one[1] 

