"""Independent demonstration positions, not the original 20-puzzle dataset."""
import argparse
import csv
from pathlib import Path
from time import perf_counter
import chess
import minimax
import mcts

POSITIONS = {
    'starting_position': chess.STARTING_FEN,
    'white_mate_in_one': '7k/5Q2/6K1/8/8/8/8/8 w - - 0 1',
    'black_mate_in_one': '8/8/8/8/8/6k1/5q2/7K b - - 0 1',
}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--position', choices=POSITIONS, default='white_mate_in_one')
    p.add_argument('--fen', help='Optional custom FEN')
    p.add_argument('--depth', type=int, default=3)
    p.add_argument('--simulations', type=int, default=300)
    p.add_argument('--seed', type=int, default=0)
    p.add_argument('--output', default='results/demo.csv')
    args = p.parse_args()
    if args.depth < 1 or args.simulations < 1:
        p.error('budgets must be positive')
    board = chess.Board(args.fen or POSITIONS[args.position])
    if not board.is_valid() or board.is_game_over():
        p.error('choose a valid nonterminal position')
    print(board.unicode(borders=True))
    rows = []
    for name, budget, run in [('Minimax',args.depth,lambda: minimax.search(board,args.depth)), ('MCTS',args.simulations,lambda: mcts.search(board,args.simulations,args.seed))]:
        t = perf_counter()
        move, score, work = run()
        elapsed = perf_counter()-t
        san = board.san(move)
        board.push(move)
        mate = board.is_checkmate()
        board.pop()
        row = dict(algorithm=name,fen=board.fen(),budget=budget,budget_unit='plies' if name=='Minimax' else 'simulations',seed=args.seed if name=='MCTS' else '',move=san,score=score,score_unit='white_centipawns_or_terminal' if name=='Minimax' else 'mean_root_reward',work=work,work_unit='nodes' if name=='Minimax' else 'simulations',seconds=round(elapsed,6),immediate_mate=mate)
        rows.append(row)
        print(f'{name}: {san} | {elapsed:.4f} seconds | work={work} | immediate mate={mate}')
    target=Path(args.output)
    target.parent.mkdir(parents=True,exist_ok=True)
    with target.open('w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys())
        writer.writeheader(); writer.writerows(rows)
    print(f'Results saved to {target}')

if __name__=='__main__':
    main()
