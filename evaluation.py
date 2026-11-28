"""Material baseline; scores are from White's perspective."""
import chess
VALUES = {chess.PAWN:100, chess.KNIGHT:320, chess.BISHOP:330, chess.ROOK:500, chess.QUEEN:900}

def evaluate(board):
    outcome = board.outcome()
    if outcome is not None:
        return 0 if outcome.winner is None else (100000 if outcome.winner else -100000)
    return sum(v * (len(board.pieces(p, chess.WHITE))-len(board.pieces(p, chess.BLACK))) for p,v in VALUES.items())
