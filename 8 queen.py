

def safe(board, row, col):
    
    for i in range(row):
        if board[i] == col:
            return False

    
    for i, j in zip(range(row - 1, -1, -1), range(col - 1, -1, -1)):
        if board[i] == j:
            return False

    
    for i, j in zip(range(row - 1, -1, -1), range(col + 1, 8)):
        if board[i] == j:
            return False

    return True


def solve(board, row):
    if row == 8:  
        return True

    for col in range(8):
        if safe(board, row, col):
            board[row] = col       

            if solve(board, row + 1):
                return True

            board[row] = -1        

    return False


def print_board(board):
    for r in range(8):
        for c in range(8):
            print("Q" if board[r] == c else ".", end=" ")
        print()


board = [-1] * 8

if solve(board, 0):
    print_board(board)
else:
    print("No solution")
