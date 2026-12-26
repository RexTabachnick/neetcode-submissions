from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_dict = set()
        # check rows
        for row in range(len(board)):
            for col in range(len(board)):
                if (board[row][col] in row_dict) and (board[row][col] != ","
                and board[row][col] != "."):
                    return False
                else:
                    row_dict.add(board[row][col])
            row_dict = set()

        # check cols
        row_dict = set()
        for col in range(len(board)):
            for row in range(len(board)):
                if (board[row][col] in row_dict) and (board[row][col] != ","
                and board[row][col] != "."):
                    return False
                else:
                    row_dict.add(board[row][col])
            row_dict = set()

        
        # check boxes
        boxes = defaultdict(set)
        for r in range(9):
            for c in range(9):
                if board[r][c] in boxes[(r//3, c//3)] and board[r][c] != "." and board[r][c] != ",":
                    return False
                boxes[(r//3, c//3)].add(board[r][c])
        
        return True




