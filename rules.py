"""Chess rules: legal moves, check, checkmate and stalemate.

The board is an 8x8 list. Uppercase letters are White, lowercase are Black,
None is an empty square. Row 0 is Black's back rank, row 7 is White's.
"""

KNIGHT_STEPS = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]
KING_STEPS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
ROOK_DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
BISHOP_DIRECTIONS = [(-1, -1), (-1, 1), (1, -1), (1, 1)]


def get_color(piece):
    """Return 'white', 'black' or None for an empty square."""
    if piece is None:
        return None
    return "white" if piece.isupper() else "black"


def opponent(color):
    return "black" if color == "white" else "white"


def on_board(row, col):
    return 0 <= row < 8 and 0 <= col < 8


# ---------------------------------------------------------------------------
# Movement patterns (without checking whether the own king is left in check)
# ---------------------------------------------------------------------------

def _sliding_moves(board, row, col, directions, color):
    """Rook, bishop and queen: move until blocked, may capture the first enemy."""
    moves = []
    for d_row, d_col in directions:
        r, c = row + d_row, col + d_col
        while on_board(r, c):
            target = board[r][c]
            if target is None:
                moves.append((r, c))
            else:
                if get_color(target) != color:
                    moves.append((r, c))
                break
            r, c = r + d_row, c + d_col
    return moves


def _step_moves(board, row, col, steps, color):
    """Knight and king: jump to fixed squares that are empty or hold an enemy."""
    moves = []
    for d_row, d_col in steps:
        r, c = row + d_row, col + d_col
        if on_board(r, c) and get_color(board[r][c]) != color:
            moves.append((r, c))
    return moves


def _pawn_moves(board, row, col, color, en_passant):
    moves = []
    direction = -1 if color == "white" else 1
    start_row = 6 if color == "white" else 1

    # One step forward, and two steps from the starting row
    one_step = row + direction
    if on_board(one_step, col) and board[one_step][col] is None:
        moves.append((one_step, col))
        two_step = row + 2 * direction
        if row == start_row and board[two_step][col] is None:
            moves.append((two_step, col))

    # Diagonal captures, including en passant
    for d_col in (-1, 1):
        r, c = row + direction, col + d_col
        if not on_board(r, c):
            continue
        if get_color(board[r][c]) == opponent(color):
            moves.append((r, c))
        elif (r, c) == en_passant:
            moves.append((r, c))
    return moves


def get_pseudo_moves(board, row, col, en_passant=None):
    """All moves a piece could make by its movement pattern alone."""
    piece = board[row][col]
    if piece is None:
        return []
    color = get_color(piece)
    kind = piece.upper()

    if kind == "P":
        return _pawn_moves(board, row, col, color, en_passant)
    if kind == "N":
        return _step_moves(board, row, col, KNIGHT_STEPS, color)
    if kind == "K":
        return _step_moves(board, row, col, KING_STEPS, color)
    if kind == "R":
        return _sliding_moves(board, row, col, ROOK_DIRECTIONS, color)
    if kind == "B":
        return _sliding_moves(board, row, col, BISHOP_DIRECTIONS, color)
    if kind == "Q":
        return _sliding_moves(board, row, col, ROOK_DIRECTIONS + BISHOP_DIRECTIONS, color)
    return []


# ---------------------------------------------------------------------------
# Attacks and check
# ---------------------------------------------------------------------------

def is_square_attacked(board, row, col, by_color):
    """True if any piece of by_color attacks the square (row, col)."""
    # Pawns attack diagonally forward
    pawn = "P" if by_color == "white" else "p"
    pawn_row = row + 1 if by_color == "white" else row - 1
    for d_col in (-1, 1):
        if on_board(pawn_row, col + d_col) and board[pawn_row][col + d_col] == pawn:
            return True

    # Knights and kings
    for steps, kind in ((KNIGHT_STEPS, "N"), (KING_STEPS, "K")):
        for d_row, d_col in steps:
            r, c = row + d_row, col + d_col
            piece = board[r][c] if on_board(r, c) else None
            if piece is not None and piece.upper() == kind and get_color(piece) == by_color:
                return True

    # Sliding pieces: rook/queen on lines, bishop/queen on diagonals
    for directions, kinds in ((ROOK_DIRECTIONS, "RQ"), (BISHOP_DIRECTIONS, "BQ")):
        for d_row, d_col in directions:
            r, c = row + d_row, col + d_col
            while on_board(r, c):
                piece = board[r][c]
                if piece is not None:
                    if piece.upper() in kinds and get_color(piece) == by_color:
                        return True
                    break
                r, c = r + d_row, c + d_col
    return False


def find_king(board, color):
    king = "K" if color == "white" else "k"
    for row in range(8):
        for col in range(8):
            if board[row][col] == king:
                return row, col
    return None


def is_in_check(board, color):
    king_position = find_king(board, color)
    if king_position is None:
        return False
    return is_square_attacked(board, king_position[0], king_position[1], opponent(color))


# ---------------------------------------------------------------------------
# Executing moves
# ---------------------------------------------------------------------------

def make_move(board, start, target, en_passant=None):
    """Return a NEW board with the move applied (castling, en passant, promotion)."""
    new_board = [row[:] for row in board]
    start_row, start_col = start
    target_row, target_col = target
    piece = new_board[start_row][start_col]

    # En passant: the captured pawn stands next to the start square
    if piece.upper() == "P" and target == en_passant and new_board[target_row][target_col] is None:
        new_board[start_row][target_col] = None

    # Castling: the king moves two squares, the rook jumps over it
    if piece.upper() == "K" and abs(target_col - start_col) == 2:
        if target_col == 6:
            new_board[start_row][5] = new_board[start_row][7]
            new_board[start_row][7] = None
        else:
            new_board[start_row][3] = new_board[start_row][0]
            new_board[start_row][0] = None

    new_board[target_row][target_col] = piece
    new_board[start_row][start_col] = None

    # Promotion: a pawn reaching the last row becomes a queen
    if piece == "P" and target_row == 0:
        new_board[target_row][target_col] = "Q"
    elif piece == "p" and target_row == 7:
        new_board[target_row][target_col] = "q"

    return new_board


# ---------------------------------------------------------------------------
# Legal moves
# ---------------------------------------------------------------------------

def _castling_moves(board, row, col, color, castling_rights):
    if castling_rights is None or is_in_check(board, color):
        return []
    home_row = 7 if color == "white" else 0
    if (row, col) != (home_row, 4):
        return []

    rook = "R" if color == "white" else "r"
    enemy = opponent(color)
    kingside = "K" if color == "white" else "k"
    queenside = "Q" if color == "white" else "q"
    moves = []

    if (castling_rights.get(kingside)
            and board[home_row][7] == rook
            and board[home_row][5] is None and board[home_row][6] is None
            and not is_square_attacked(board, home_row, 5, enemy)
            and not is_square_attacked(board, home_row, 6, enemy)):
        moves.append((home_row, 6))

    if (castling_rights.get(queenside)
            and board[home_row][0] == rook
            and board[home_row][1] is None and board[home_row][2] is None
            and board[home_row][3] is None
            and not is_square_attacked(board, home_row, 3, enemy)
            and not is_square_attacked(board, home_row, 2, enemy)):
        moves.append((home_row, 2))

    return moves


def get_valid_moves(board, row, col, castling_rights=None, en_passant=None):
    """All legal moves for the piece on (row, col) as a list of (row, col) tuples.

    A move is legal if it follows the piece's movement pattern and does not
    leave the own king in check.
    """
    piece = board[row][col]
    if piece is None:
        return []
    color = get_color(piece)

    candidates = get_pseudo_moves(board, row, col, en_passant)
    if piece.upper() == "K":
        candidates += _castling_moves(board, row, col, color, castling_rights)

    legal_moves = []
    for target in candidates:
        board_after = make_move(board, (row, col), target, en_passant)
        if not is_in_check(board_after, color):
            legal_moves.append(target)
    return legal_moves


def has_any_legal_move(board, color, castling_rights=None, en_passant=None):
    for row in range(8):
        for col in range(8):
            if get_color(board[row][col]) == color:
                if get_valid_moves(board, row, col, castling_rights, en_passant):
                    return True
    return False


def is_checkmate(board, color, castling_rights=None, en_passant=None):
    return is_in_check(board, color) and not has_any_legal_move(board, color, castling_rights, en_passant)


def is_stalemate(board, color, castling_rights=None, en_passant=None):
    return not is_in_check(board, color) and not has_any_legal_move(board, color, castling_rights, en_passant)
