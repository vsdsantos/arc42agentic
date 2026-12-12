# Playing Strategy

## 4.3 Playing Strategy

DokChess implements the “Polyglot Opening Book” file format for integrating opening books ([→ Building Block View 5.5, “Opening”](../05-Building-Block-View/05-05-Opening.md)). This lets DokChess respond with “book knowledge” at the beginning of a game.

A classic [Minimax algorithm](https://en.wikipedia.org/wiki/Minimax) with a fixed search depth in the game tree is responsible for playing the rest of the game. Its basic implementation is not concurrent, and position evaluation at a terminal node is based solely on material ([→ Building Block View, Level 2, 5.6, “Engine”](../05-Building-Block-View/05-06-Level-2-Engine.md)). These simple implementations already meet the quality scenarios under the given constraints.

An [alpha-beta search](https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning) demonstrates how easily algorithms can be replaced. It significantly improves playing strength and/or efficiency by searching deeper in the same amount of time. DokChess's immutable data structures also make it easier to implement concurrent algorithms; a parallel Minimax is included as an example.
