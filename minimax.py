"""Fixed-depth plain Minimax (no pruning)."""
from evaluation import evaluate

def search(board, depth=3):
    if depth < 1:
        raise ValueError('depth must be positive')
    nodes = 0
    def visit(d):
        nonlocal nodes
        nodes += 1
        if d == 0 or board.is_game_over():
            return evaluate(board), None
        maximize = board.turn
        best = float('-inf') if maximize else float('inf')
        choice = None
        for move in list(board.legal_moves):
            board.push(move)
            try:
                score, _ = visit(d-1)
            finally:
                board.pop()
            if choice is None or (score > best if maximize else score < best):
                best, choice = score, move
        return best, choice
    score, move = visit(depth)
    return move, score, nodes
