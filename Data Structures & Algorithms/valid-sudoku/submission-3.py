class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        seen = set()
        rows = len(board)
        cols = len(board[0])

        for i in range(rows):
            for j in range(cols):

                if board[i][j]!=".":
                    digit = board[i][j]

                    if (i,digit) in seen or (digit,j) in seen or (i//3,j//3,digit) in seen: 

                        return False


                    seen.add((i,digit))
                    seen.add((digit,j))
                    seen.add((i//3,j//3,digit))

        return True

