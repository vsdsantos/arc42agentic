# Implementation Effort

## 11.2 Risk: Implementation Effort Is Too High

There is no prior experience with chess programming. At the same time, the rules we need to implement in full ([see Requirements Overview](../01-Introduction-and-Goals/01-01-Requirements-Overview.md)) seem extensive and complicated. Different piece types move differently, and there are special rules such as stalemate and promotion. Castling and en passant depend on the history of the game, not just the current board position.

Implementing the algorithms is also non-trivial. Connecting to opening books and endgame databases requires extensive research.

DokChess is being developed in the team's free time. It is unclear whether there will be enough time to produce demonstrable results on schedule ([→ 2.2 Organizational Constraints](../02-Constraints/02-02-Organizational-Constraints.md)).

### Contingency plan

If no working version is available for the talks in March and May 2011, the live demonstration could be omitted. The free evening talk at the training company in March could even be cancelled entirely (with reputational damage).

### Risk mitigation

We reduce the effort by initially not implementing the following chess rules:

- 50-move rule
- Threefold repetition

Their absence has little impact on playing strength and does not affect the correctness of the engine's play.

We assign low priority to connecting opening books and endgame databases.
