class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        squ = defaultdict(set)

        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] ==".":
                    continue
                if (board[i][j] in rows[i] or 
                board[i][j] in cols[j] or 
                board[i][j] in squ[(i//math.sqrt(len(board)),j//math.sqrt(len(board)))]):
                    return False
                rows[i].add(board[i][j])
                cols[j].add(board[i][j])
                squ[(i//math.sqrt(len(board)),j//math.sqrt(len(board)))].add(board[i][j])
        
        return True