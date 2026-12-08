WHITE = "white"
BLACK = "black"

KNIGHT_OFFSETS = (
    (-2, -1),
    (-2, 1),
    (-1, -2),
    (-1, 2),
    (1, -2),
    (1, 2),
    (2, -1),
    (2, 1),
)
KING_OFFSETS = (
    (-1, -1),
    (-1, 0),
    (-1, 1),
    (0, -1),
    (0, 1),
    (1, -1),
    (1, 0),
    (1, 1),
)
BISHOP_DIRECTIONS = ((-1, -1), (-1, 1), (1, -1), (1, 1))
ROOK_DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))
QUEEN_DIRECTIONS = BISHOP_DIRECTIONS + ROOK_DIRECTIONS


def is_within_board(row, col):
    return 0 <= row < 8 and 0 <= col < 8


def get_piece_color(piece):
    if piece is None:
        return None
    return WHITE if piece.isupper() else BLACK


def get_opponent_color(color):
    return BLACK if color == WHITE else WHITE


def copy_board(board):
    return [row[:] for row in board]


def find_king(board, color):
    target = "K" if color == WHITE else "k"
    for row in range(8):
        for col in range(8):
            if board[row][col] == target:
                return (row, col)
    return None


def _has_castling_right(castling_rights, key):
    if not castling_rights:
        return False
    if isinstance(castling_rights, dict):
        return bool(castling_rights.get(key))
    return key in castling_rights


def is_square_attacked(board, row, col, by_color):
    pawn_symbol = "P" if by_color == WHITE else "p"
    pawn_source_row = row + 1 if by_color == WHITE else row - 1
    for dc in (-1, 1):
        pc = col + dc
        if (
            is_within_board(pawn_source_row, pc)
            and board[pawn_source_row][pc] == pawn_symbol
        ):
            return True

    knight_symbol = "N" if by_color == WHITE else "n"
    for dr, dc in KNIGHT_OFFSETS:
        nr, nc = row + dr, col + dc
        if is_within_board(nr, nc) and board[nr][nc] == knight_symbol:
            return True

    king_symbol = "K" if by_color == WHITE else "k"
    for dr, dc in KING_OFFSETS:
        kr, kc = row + dr, col + dc
        if is_within_board(kr, kc) and board[kr][kc] == king_symbol:
            return True

    bishop_attackers = ("B", "Q") if by_color == WHITE else ("b", "q")
    for dr, dc in BISHOP_DIRECTIONS:
        r, c = row + dr, col + dc
        while is_within_board(r, c):
            piece = board[r][c]
            if piece is not None:
                if piece in bishop_attackers:
                    return True
                break
            r += dr
            c += dc

    rook_attackers = ("R", "Q") if by_color == WHITE else ("r", "q")
    for dr, dc in ROOK_DIRECTIONS:
        r, c = row + dr, col + dc
        while is_within_board(r, c):
            piece = board[r][c]
            if piece is not None:
                if piece in rook_attackers:
                    return True
                break
            r += dr
            c += dc

    return False


def is_in_check(board, color):
    king_pos = find_king(board, color)
    if king_pos is None:
        return False
    return is_square_attacked(
        board, king_pos[0], king_pos[1], get_opponent_color(color)
    )


def _get_pawn_moves(board, row, col, color, en_passant_target=None):
    moves = []
    direction = -1 if color == WHITE else 1
    start_row = 6 if color == WHITE else 1
    opponent = get_opponent_color(color)

    one_step = row + direction
    if is_within_board(one_step, col) and board[one_step][col] is None:
        moves.append((one_step, col))
        two_steps = row + 2 * direction
        if row == start_row and board[two_steps][col] is None:
            moves.append((two_steps, col))

    for dc in (-1, 1):
        target_col = col + dc
        if not is_within_board(one_step, target_col):
            continue
        target_piece = board[one_step][target_col]
        if target_piece is not None and get_piece_color(target_piece) == opponent:
            moves.append((one_step, target_col))
        elif en_passant_target == (one_step, target_col) and target_piece is None:
            adjacent_piece = board[row][target_col]
            expected_enemy_pawn = "p" if color == WHITE else "P"
            if adjacent_piece == expected_enemy_pawn:
                moves.append((one_step, target_col))

    return moves


def _get_sliding_moves(board, row, col, color, directions):
    moves = []
    for dr, dc in directions:
        r, c = row + dr, col + dc
        while is_within_board(r, c):
            target = board[r][c]
            if target is None:
                moves.append((r, c))
            else:
                if get_piece_color(target) != color:
                    moves.append((r, c))
                break
            r += dr
            c += dc
    return moves


def _get_step_moves(board, row, col, color, offsets):
    moves = []
    for dr, dc in offsets:
        r, c = row + dr, col + dc
        if is_within_board(r, c) and get_piece_color(board[r][c]) != color:
            moves.append((r, c))
    return moves


def _get_castling_moves(board, row, col, color, castling_rights):
    moves = []
    home_row = 7 if color == WHITE else 0
    if (row, col) != (home_row, 4):
        return moves

    opponent = get_opponent_color(color)
    if is_square_attacked(board, home_row, 4, opponent):
        return moves

    rook_symbol = "R" if color == WHITE else "r"
    kingside_key = "K" if color == WHITE else "k"
    queenside_key = "Q" if color == WHITE else "q"

    if (
        _has_castling_right(castling_rights, kingside_key)
        and board[home_row][7] == rook_symbol
        and board[home_row][5] is None
        and board[home_row][6] is None
        and not is_square_attacked(board, home_row, 5, opponent)
        and not is_square_attacked(board, home_row, 6, opponent)
    ):
        moves.append((home_row, 6))

    if (
        _has_castling_right(castling_rights, queenside_key)
        and board[home_row][0] == rook_symbol
        and board[home_row][1] is None
        and board[home_row][2] is None
        and board[home_row][3] is None
        and not is_square_attacked(board, home_row, 3, opponent)
        and not is_square_attacked(board, home_row, 2, opponent)
    ):
        moves.append((home_row, 2))

    return moves


def _get_pseudo_legal_moves(
    board, row, col, castling_rights=None, en_passant_target=None
):
    piece = board[row][col]
    if piece is None:
        return []

    color = get_piece_color(piece)
    piece_type = piece.upper()

    if piece_type == "P":
        return _get_pawn_moves(board, row, col, color, en_passant_target)
    if piece_type == "N":
        return _get_step_moves(board, row, col, color, KNIGHT_OFFSETS)
    if piece_type == "B":
        return _get_sliding_moves(board, row, col, color, BISHOP_DIRECTIONS)
    if piece_type == "R":
        return _get_sliding_moves(board, row, col, color, ROOK_DIRECTIONS)
    if piece_type == "Q":
        return _get_sliding_moves(board, row, col, color, QUEEN_DIRECTIONS)
    if piece_type == "K":
        moves = _get_step_moves(board, row, col, color, KING_OFFSETS)
        moves.extend(_get_castling_moves(board, row, col, color, castling_rights))
        return moves

    return []


def is_promotion_move(board, start, end):
    piece = board[start[0]][start[1]]
    if piece is None or piece.upper() != "P":
        return False
    return (piece == "P" and end[0] == 0) or (piece == "p" and end[0] == 7)


def simulate_move(board, start, end, en_passant_target=None, promotion_piece="Q"):
    next_board = copy_board(board)
    start_row, start_col = start
    end_row, end_col = end
    piece = next_board[start_row][start_col]

    if piece is None:
        return next_board

    if (
        piece.upper() == "P"
        and en_passant_target == (end_row, end_col)
        and start_col != end_col
        and next_board[end_row][end_col] is None
    ):
        next_board[start_row][end_col] = None

    if piece.upper() == "K" and abs(end_col - start_col) == 2:
        if end_col == 6:
            next_board[start_row][5] = next_board[start_row][7]
            next_board[start_row][7] = None
        elif end_col == 2:
            next_board[start_row][3] = next_board[start_row][0]
            next_board[start_row][0] = None

    next_board[start_row][start_col] = None
    if is_promotion_move(board, start, end):
        promoted = (
            promotion_piece.upper() if piece.isupper() else promotion_piece.lower()
        )
        next_board[end_row][end_col] = promoted
    else:
        next_board[end_row][end_col] = piece

    return next_board


def get_valid_moves(board, row, col, castling_rights=None, en_passant_target=None):
    if not is_within_board(row, col):
        return []

    piece = board[row][col]
    if piece is None:
        return []

    color = get_piece_color(piece)
    valid_moves = []

    for end in _get_pseudo_legal_moves(
        board, row, col, castling_rights, en_passant_target
    ):
        next_board = simulate_move(board, (row, col), end, en_passant_target)
        if not is_in_check(next_board, color):
            valid_moves.append(end)

    return valid_moves


def is_valid_move(
    board, start, end, color=None, castling_rights=None, en_passant_target=None
):
    if not is_within_board(start[0], start[1]) or not is_within_board(end[0], end[1]):
        return False

    piece = board[start[0]][start[1]]
    if piece is None:
        return False
    if color is not None and get_piece_color(piece) != color:
        return False

    return end in get_valid_moves(
        board, start[0], start[1], castling_rights, en_passant_target
    )


def get_all_valid_moves(board, color, castling_rights=None, en_passant_target=None):
    all_moves = {}
    for row in range(8):
        for col in range(8):
            piece = board[row][col]
            if piece is not None and get_piece_color(piece) == color:
                moves = get_valid_moves(
                    board, row, col, castling_rights, en_passant_target
                )
                if moves:
                    all_moves[(row, col)] = moves
    return all_moves


def has_any_valid_moves(board, color, castling_rights=None, en_passant_target=None):
    for row in range(8):
        for col in range(8):
            piece = board[row][col]
            if piece is not None and get_piece_color(piece) == color:
                if get_valid_moves(board, row, col, castling_rights, en_passant_target):
                    return True
    return False


def is_checkmate(board, color, castling_rights=None, en_passant_target=None):
    return is_in_check(board, color) and not has_any_valid_moves(
        board, color, castling_rights, en_passant_target
    )


def is_stalemate(board, color, castling_rights=None, en_passant_target=None):
    return not is_in_check(board, color) and not has_any_valid_moves(
        board, color, castling_rights, en_passant_target
    )


def get_game_status(board, color, castling_rights=None, en_passant_target=None):
    if is_checkmate(board, color, castling_rights, en_passant_target):
        return "checkmate"
    if is_stalemate(board, color, castling_rights, en_passant_target):
        return "stalemate"
    if is_in_check(board, color):
        return "check"
    return "ongoing"
