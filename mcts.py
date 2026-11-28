"""UCT search with bounded random rollouts and material rewards."""
import math
import random
from dataclasses import dataclass, field
from evaluation import evaluate

@dataclass
class Node:
    board: object
    move: object = None
    visits: int = 0
    total: float = 0.0
    children: list = field(default_factory=list)
    untried: list = field(init=False)
    def __post_init__(self):
        self.untried = [] if self.board.is_game_over() else list(self.board.legal_moves)

def search(board, simulations=1000, seed=0, rollout_cap=40):
    if simulations < 1 or rollout_cap < 0:
        raise ValueError('invalid search budget')
    if board.is_game_over():
        return None, None, 0
    rng = random.Random(seed)
    root = Node(board.copy())
    root_color = board.turn
    for _ in range(simulations):
        node = root
        path = [node]
        # Selection: the opponent minimizes root-player reward.
        while not node.untried and node.children:
            sign = 1 if node.board.turn == root_color else -1
            node = max(node.children, key=lambda c: sign*c.total/c.visits + math.sqrt(2*math.log(node.visits)/c.visits))
            path.append(node)
        if node.untried:
            move = node.untried.pop(rng.randrange(len(node.untried)))
            child_board = node.board.copy()
            child_board.push(move)
            child = Node(child_board, move)
            node.children.append(child)
            node = child
            path.append(node)
        rollout = node.board.copy()
        for _ in range(rollout_cap):
            if rollout.is_game_over():
                break
            rollout.push(rng.choice(list(rollout.legal_moves)))
        outcome = rollout.outcome()
        if outcome is not None:
            reward = 0 if outcome.winner is None else (1 if outcome.winner == root_color else -1)
        else:
            score = evaluate(rollout) * (1 if root_color else -1)
            reward = math.tanh(score/1000)
        for item in path:
            item.visits += 1
            item.total += reward
    best = max(root.children, key=lambda c: c.visits)
    return best.move, best.total/best.visits, root.visits
