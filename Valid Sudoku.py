class Solution(object):
    def isValidSudoku(self, board):
        """
        :type board: List[List[str]]
        :rtype: bool
        """
        # check the line
        for i in range(len(board)):
            line = set()
            for j in range(len(board[0])):
                if board[i][j] != ".":
                    if board[i][j] in line:
                        return False
                    else:
                        line.add(board[i][j])

        # check the column
        for j in range(len(board[0])):  
            column = set()
            for i in range(len(board)):
                if board[i][j] != ".":
                    if board[i][j] in column:
                        return False
                    else:
                        column.add(board[i][j])
        # check the 3*3 block
        for i in range(3):
            for j in range(3):
                block = set()
                for k in range(3):
                    for l in range(3):
                        if board[i*3+k][j*3+l] != ".":
                            if board[i*3+k][j*3+l] in block:
                                return False
                            else:
                                block.add(board[i*3+k][j*3+l])
        return True