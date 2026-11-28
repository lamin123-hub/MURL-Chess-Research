import unittest
import chess
import minimax
import mcts
from benchmark import POSITIONS

class SearchTests(unittest.TestCase):
    def test_minimax_mates_both_colors(self):
        for name in ('white_mate_in_one','black_mate_in_one'):
            board=chess.Board(POSITIONS[name]); before=board.fen()
            move,_,_=minimax.search(board,1)
            self.assertEqual(board.fen(),before)
            board.push(move); self.assertTrue(board.is_checkmate())
    def test_mcts_legal_reproducible(self):
        board=chess.Board(); before=board.fen()
        a=mcts.search(board,20,seed=7,rollout_cap=4)
        b=mcts.search(board,20,seed=7,rollout_cap=4)
        self.assertEqual(a,b); self.assertIn(a[0],board.legal_moves)
        self.assertEqual(board.fen(),before); self.assertEqual(a[2],20)
    def test_terminal(self):
        board=chess.Board('7k/6Q1/6K1/8/8/8/8/8 b - - 0 1')
        self.assertTrue(board.is_checkmate())
        self.assertIsNone(minimax.search(board,1)[0]); self.assertIsNone(mcts.search(board,1)[0])
