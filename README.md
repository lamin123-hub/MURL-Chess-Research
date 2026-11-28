# ♟️ Machine Learning, Chess & Mathematics

**MATH 496 — Mathematics Undergraduate Research Laboratory (MURL)**

University of Illinois Chicago | Fall 2026

An empirical investigation of chess search algorithms, focusing on Minimax, Monte Carlo Tree Search (MCTS), computational efficiency, and mathematical decision-making.

---

## 1. Research Overview

Chess provides a mathematical environment for studying artificial intelligence, optimization, and decision-making under computational constraints.

Through the Mathematics Undergraduate Research Laboratory at UIC, our research team investigated how different search algorithms evaluate chess positions and identify optimal moves.

Our study focused on comparing traditional game-tree search methods with simulation-based search approaches, examining their strengths, limitations, and computational trade-offs.

## 2. Research Questions

Our research addressed three primary questions:

- **RQ1 — Search Runtime:** How do Minimax and MCTS differ in computational runtime across chess positions?
- **RQ2 — First-Move Accuracy:** How accurately do these algorithms identify the verified first move in mate-in-three puzzles?
- **RQ3 — Search Errors:** How do search depth, legal-move branching, and computational limitations explain incorrect decisions?

## 3. Mathematical Background

### Minimax

Minimax is a deterministic adversarial search algorithm that evaluates possible moves by assuming optimal play from both players.

The maximizing player attempts to maximize the evaluation score, while the minimizing player attempts to minimize it.

Its computational complexity increases rapidly with search depth and branching factor.

### Monte Carlo Tree Search (MCTS)

MCTS uses repeated simulations to estimate the quality of potential decisions. Rather than exhaustively exploring the entire search tree, it balances exploration of new moves with exploitation of promising moves.

The algorithm consists of four main stages:

1. Selection
2. Expansion
3. Simulation
4. Backpropagation

### Alpha-Beta Pruning

Alpha-beta pruning improves Minimax by eliminating branches that cannot influence the final decision, reducing unnecessary computation while preserving the Minimax result.

## 4. Experimental Methodology

Our benchmark consisted of 20 verified mate-in-three chess positions.

A mate-in-three requires five plies, representing three attacking moves and two defending moves.

The primary experimental configurations included:

- Minimax with a search depth of 3 plies
- Minimax with a search depth of 5 plies
- MCTS with 1,000 simulations
- Three random seeds for MCTS
- A 20-second computational safety limit

An exhaustive verification procedure established the correct first move for each puzzle.

We evaluated the algorithms using wall-clock runtime, first-move accuracy, search completion rates, and computational complexity.

## 5. Experimental Results

### RQ1 — Search Runtime

The following results summarize Akbar Aman's October benchmark.

| Algorithm | Completed Runs | Median Runtime |
|---|---:|---:|
| Minimax — 3 plies | 20/20 | 0.535 s |
| MCTS — 1,000 simulations | 60/60 | 2.724 s |
| Minimax — 5 plies | 2/20 | 8.195 s |

Runtime medians include completed calls only. The algorithms were evaluated under different computational workloads.

Three-ply Minimax demonstrated lower median runtime than MCTS in this experimental configuration.

### RQ2 — First-Move Accuracy

| Algorithm | Correct First Moves | Accuracy |
|---|---:|---:|
| Minimax — 3 plies | 6/20 | 30% |
| MCTS — 1,000 simulations | 9/60 | 15% |
| Minimax — 5 plies | 2/2 completed | 100% of completed runs |

Although five-ply Minimax identified the correct move in both completed searches, 18 of its 20 searches exceeded the computational time limit.

This illustrates the trade-off between search depth, computational feasibility, and tactical accuracy.

### RQ3 — Analysis of Search Errors

Our research identified several factors contributing to incorrect move selection:

- Insufficient search depth
- Large legal-move branching factors
- Limitations of material-based evaluation functions
- Random simulation policies
- Restricted computational budgets

For example, in Puzzle 16, three-ply Minimax selected Kg4 rather than the verified move Rf7. Five-ply Minimax successfully identified Rf7 because the additional search depth reached the mating horizon.

## 6. Additional Benchmarks

Our research also incorporated separate experimental studies by other team members.

**Binh Tran's benchmark**

| Algorithm | Correct Moves | Mean Runtime |
|---|---:|---:|
| Alpha-beta Minimax — 6 plies | 20/20 | 14.1 s |
| MCTS — up to 10,000 iterations | 14/20 | 127.2 s |

**Hari Dokku's timing study**

- Minimax was faster in all 20 paired experimental records.
- The two algorithms selected identical moves in 5 of 20 positions.
- The reported configurations and hardware were unspecified.

These experiments used different configurations and should not be interpreted as directly controlled comparisons.

## 7. My Research Contributions

My contributions to this collaborative research project included:

- Developing and organizing the research questions.
- Synthesizing experimental findings from multiple team members.
- Comparing algorithm runtime, accuracy, and computational limitations.
- Designing visualizations for experimental results.
- Analyzing the relationship between search depth and tactical errors.
- Coordinating research poster development and presentation materials.

This experience allowed me to combine my interests in mathematics, artificial intelligence, chess, and algorithmic problem-solving while developing practical research and scientific communication skills.

## 8. Technologies and Research Concepts

- Python
- Minimax
- Monte Carlo Tree Search
- Alpha-beta pruning
- Game theory
- Computational complexity
- Experimental benchmarking
- Data visualization
- LaTeX

## 9. Conclusions and Future Research

Our findings demonstrate that algorithm performance depends heavily on search depth, branching factor, evaluation functions, and computational budgets.

While Minimax demonstrated stronger first-move accuracy in the primary three-ply benchmark, deeper searches introduced significant computational costs.

The study evaluates tactical puzzle performance rather than overall chess-playing strength.

Potential future research directions include:

- Comparing algorithms under matched computational budgets.
- Improving board evaluation functions.
- Exploring neural network-guided search.
- Investigating reinforcement learning and self-play.
- Expanding the experimental dataset.

## 10. Research Team

This research was conducted collaboratively through UIC's Mathematics Undergraduate Research Laboratory.


## 11 Research Poster

Our collaborative Fall 2026 MURL research poster summarizes
the experimental methodology, results, and conclusions.

[View Full Research Poster (PDF)]

---

This repository serves as a personal research portfolio documenting my contributions to the collaborative Fall 2026 MURL chess research project. Experimental results are attributed to their respective researchers.
