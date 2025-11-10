def print_solution(board):
    for row in board:
        print(" ".join("Q" if cell == 1 else "." for cell in row))
    print()

def is_safe(board, row, col, N):
    # Horizontal (left and right)
    for i in range(N):
        if board[row][i] == 1 and i != col:
            return False

    # Vertical (handled by column iteration, but keep for clarity)
    for i in range(N):
        if board[i][col] == 1 and i != row:
            return False

    # Diagonals
    for i in range(N):
        for j in range(N):
            if board[i][j] == 1 and abs(i - row) == abs(j - col) and (i, j) != (row, col):
                return False
    return True

def solve_util(board, col, first_col, N):
    if col >= N:
        return True

    if col == first_col:  # Skip column with the fixed first queen
        return solve_util(board, col + 1, first_col, N)
    
    for row in range(N):
        if is_safe(board, row, col, N):
            board[row][col] = 1
            if solve_util(board, col + 1, first_col, N):
                return True
            board[row][col] = 0  # Backtrack
    return False

def solve_nq():
    N = int(input("Enter size of board: "))
    ROW = int(input(f"Enter row (1-{N}) for first queen: ")) - 1
    COL = int(input(f"Enter column (1-{N}) for first queen: ")) - 1

    board = [[0 for _ in range(N)] for _ in range(N)]
    board[ROW][COL] = 1  # Place first queen

    if not solve_util(board, 0, COL, N):
        print("Solution does not exist")
        return False

    print_solution(board)
    return True

if __name__ == "__main__":
    solve_nq()
