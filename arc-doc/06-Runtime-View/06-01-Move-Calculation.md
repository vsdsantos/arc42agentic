# Move Calculation

## 6.1 Move Calculation Walkthrough

After the XBoard protocol is initialized, the client (playing White) starts a game by sending a move. The sequence diagram below shows an example of the subsystem-level interaction, from the input `e2e4` (White's pawn moves from e2 to e4) to DokChess's response, `move b8c6` (Black's knight moves from b8 to c6, the [Nimzo-Indian Defense](https://en.wikipedia.org/wiki/Nimzo-Indian_Defence)).

![Example interaction for calculating a move](../images/Abb09_16_MoveCalculationWalkthrough.png)
*Figure: Example interaction for calculating a move*

First, the XBoard Protocol subsystem validates the input using the game rules ([→ 8.4, “Plausibility Checks and Validation”](../08-Cross-cutting-Concepts/08-04-Validation.md)). In this example, the move is accepted and executed by the stateful engine (the `ziehen` message). The XBoard Protocol subsystem then asks the engine to calculate its move.

Since move calculation can take a long time, but DokChess must remain responsive to input, the call is asynchronous. The engine returns possible moves.

First, the engine checks whether the opening book has a move. In this example, it does not. The engine must calculate its own move: it asks the game rules for all legal moves as candidates, then analyzes and evaluates them, and reports increasingly better moves (from the engine's perspective) to the caller, the XBoard Protocol subsystem. This uses the Observer pattern, implemented with Reactive Extensions.

The example diagram shows two moves being found (pawn e7-e5, knight b8-c6), followed by a message that the search is complete and the engine has no better moves to offer. The XBoard Protocol subsystem executes the last move in the engine, then formats it as a string on standard output according to the XBoard protocol: `move b8c6`.
