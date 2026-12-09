
ROWS = 6
COLS = 7
EMPTY = 0
HUMAN = 1
AI = 2
DEPTH = 4

def create_board():
    return [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]

def print_board(board):
    for row in board:
        print(row)
    print("0 1 2 3 4 5 6")

def get_next_open_row(board, col):
    for row in range(ROWS - 1, -1, -1):
        if board[row][col] == EMPTY:
            return row
    return None

def is_valid_column(board, col):
    return 0 <= col < COLS and board[0][col] == EMPTY

def drop_piece(board, row, col, piece):
    board[row][col] = piece

def winning_move(board, piece):
    # Horizontal
    for r in range(ROWS):
        for c in range(COLS - 3):
            if all(board[r][c+i] == piece for i in range(4)):
                return True

    # Vertical
    for r in range(ROWS - 3):
        for c in range(COLS):
            if all(board[r+i][c] == piece for i in range(4)):
                return True

    # Positive diagonal
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            if all(board[r+i][c+i] == piece for i in range(4)):
                return True

    # Negative diagonal
    for r in range(3, ROWS):
        for c in range(COLS - 3):
            if all(board[r-i][c+i] == piece for i in range(4)):
                return True

    return False

def evaluate_window(window):
    score = 0

    if window.count(AI) == 4:
        score += 100
    elif window.count(AI) == 3 and window.count(EMPTY) == 1:
        score += 10
    elif window.count(AI) == 2 and window.count(EMPTY) == 2:
        score += 5

    if window.count(HUMAN) == 3 and window.count(EMPTY) == 1:
        score -= 10

    return score

def evaluate_board(board):
    score = 0

    # Prefer center column
    center = [board[r][COLS // 2] for r in range(ROWS)]
    score += center.count(AI) * 6

    # Horizontal
    for r in range(ROWS):
        for c in range(COLS - 3):
            window = board[r][c:c+4]
            score += evaluate_window(window)

    # Vertical
    for c in range(COLS):
        for r in range(ROWS - 3):
            window = [board[r+i][c] for i in range(4)]
            score += evaluate_window(window)

    # Positive diagonal
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            window = [board[r+i][c+i] for i in range(4)]
            score += evaluate_window(window)

    # Negative diagonal
    for r in range(3, ROWS):
        for c in range(COLS - 3):
            window = [board[r-i][c+i] for i in range(4)]
            score += evaluate_window(window)

    return score

def alpha_beta(board, depth, alpha, beta, is_max):
    if winning_move(board, AI):
        return 100000 + depth

    if winning_move(board, HUMAN):
        return -100000 - depth

    valid_columns = [c for c in range(COLS) if is_valid_column(board, c)]

    if not valid_columns:
        return 0

    if depth == 0:
        return evaluate_board(board)

    if is_max:
        best = float('-inf')

        for col in valid_columns:
            row = get_next_open_row(board, col)
            drop_piece(board, row, col, AI)

            score = alpha_beta(board, depth - 1, alpha, beta, False)

            board[row][col] = EMPTY

            best = max(best, score)
            alpha = max(alpha, best)

            if alpha >= beta:
                break

        return best

    else:
        best = float('inf')

        for col in valid_columns:
            row = get_next_open_row(board, col)
            drop_piece(board, row, col, HUMAN)

            score = alpha_beta(board, depth - 1, alpha, beta, True)

            board[row][col] = EMPTY

            best = min(best, score)
            beta = min(beta, best)

            if alpha >= beta:
                break

        return best

def get_best_move(board):
    best_score = float('-inf')
    best_col = None

    for col in range(COLS):
        if is_valid_column(board, col):
            row = get_next_open_row(board, col)
            drop_piece(board, row, col, AI)

            score = alpha_beta(
                board, DEPTH - 1,
                float('-inf'), float('inf'), False
            )

            board[row][col] = EMPTY

            if score > best_score:
                best_score = score
                best_col = col

    return best_col

def play_game():
    board = create_board()

    print("CONNECT FOUR - ALPHA BETA PRUNING")
    print("Human = 1, AI = 2")

    while True:
        print_board(board)

        col = int(input("Enter column (0-6): "))

        if not is_valid_column(board, col):
            print("Invalid column! Try again.")
            continue

        row = get_next_open_row(board, col)
        drop_piece(board, row, col, HUMAN)

        if winning_move(board, HUMAN):
            print_board(board)
            print("Human Wins!")
            break

        if all(not is_valid_column(board, c) for c in range(COLS)):
            print_board(board)
            print("Game Draw!")
            break

        ai_col = get_best_move(board)
        ai_row = get_next_open_row(board, ai_col)

        drop_piece(board, ai_row, ai_col, AI)

        print("AI chooses column:", ai_col)

        if winning_move(board, AI):
            print_board(board)
            print("AI Wins!")
            break

        if all(not is_valid_column(board, c) for c in range(COLS)):
            print_board(board)
            print("Game Draw!")
            break

play_game()
