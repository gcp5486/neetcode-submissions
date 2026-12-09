class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(0,9):
            s=set()
            a=0
            for j in range(0,9):
                if board[i][j]!=".":
                    s.add(board[i][j])
                    a=a+1
            if len(s)!=a:
                return False
        for i in range(0,9):
            s=set()
            a=0
            for j in range(0,9):
                if board[j][i]!=".":
                    s.add(board[j][i])
                    a=a+1
            if len(s)!=a:
                return False
        for i in range(0,9,3):
            for j in range(0,9,3):
                k=[]
                if board[i][j]!=".":k.append(board[i][j])
                if board[i][j+1]!=".":k.append(board[i][j+1])
                if board[i][j+2]!=".":k.append(board[i][j+2])
                if board[i+1][j]!=".":k.append(board[i+1][j])
                if board[i+1][j+1]!=".":k.append(board[i+1][j+1])
                if board[i+1][j+2]!=".":k.append(board[i+1][j+2])
                if board[i+2][j]!=".":k.append(board[i+2][j])
                if board[i+2][j+1]!=".":k.append(board[i+2][j+1])
                if board[i+2][j+2]!=".":k.append(board[i+2][j+2])
                s=set(k)
                if len(s)!=len(k):
                    return False
        return True
            