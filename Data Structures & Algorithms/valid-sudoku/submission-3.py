class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ROWS = len(board)
        COLS = len(board[0])

        rows = [set() for i in range(ROWS)]
        cols = [set() for i in range(COLS)]
        sqs = [set() for i in range(ROWS)]

        for r in range(ROWS):

            for c in range(COLS):

                if not board[r][c].isdigit():
                    continue
                sq = 3 * (r // 3) + c // 3
                if board[r][c] in rows[r] or board[r][c] in cols[c] or board[r][c] in sqs[sq]:
                    return False
                

                rows[r].add(board[r][c])
                cols[c].add(board[r][c])
                sqs[sq].add(board[r][c])

        return True