class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        m = len(board)
        n = len(board[0])

        rows = defaultdict(set)
        cols = defaultdict(set)
        sqr = defaultdict(set)
        
        for i in range(m):
            for j in range(n):
                val = board[i][j]
                if val != ".":
                    if val in rows[i] or val in cols[j] or val in sqr[(i//3,j//3)]:
                        return False
                    rows[i].add(val)
                    cols[j].add(val)
                    sqr[(i//3,j//3)].add(val)
        return True


                
