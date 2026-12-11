# Quality Scenarios

## 10.2 Quality Scenarios

The first letter of each scenario ID in the following table indicates its overarching quality attribute; for example, W stands for maintainability. These IDs are also used in the [quality tree](10-01-Qualitaetsbaum.md). A scenario does not always map uniquely to one attribute, so it may appear more than once in the tree.

| ID | Scenario |
| --- | --- |
| W01 | Someone with basic UML and chess knowledge wants an introduction to DokChess's architecture. They understand the solution strategy and design within 15 minutes. |
| W02 | An architect who wants to use arc42 looks for concrete example content for any chapter of the template and finds it immediately in the documentation. |
| W03 | An experienced Java developer looks for the implementation of a module described in the design. They find it in the source code without detours or outside help. |
| W04 | A developer implements a new position evaluation. They can integrate it into existing strategies without changing or recompiling existing code. |
| W05 | A developer implements a piece-centric bitboard representation of the game position. The work, including replacing the existing square-centric representation, takes no more than one week. |
| K01 | A user wants to use DokChess with a chess frontend that supports a communication protocol implemented by the solution. Integration requires no programming, and configuration and testing in the frontend take no more than ten minutes. |
| F01 | The engine has one or more legal moves available in a game position. It responds with one of them. |
| F02 | In a game against the engine, a weak player carelessly moves a piece to a square attacked by the engine. When it is the engine's turn, it captures the “hanging” piece. |
| F03 | The engine can use a knight fork to win a queen or rook. It wins the queen (or rook) in exchange for the knight. |
| F04 | The engine has a forced mate in two. It reliably plays the winning sequence. |
| E01 | During a game, the engine responds to an opponent's move within five seconds. |
| E02 | An engine integrated into a graphical frontend plays Black, and the human player moves first. The engine responds to the first move within ten seconds, and the user receives feedback that the engine is “thinking” within five seconds. |
| Z01 | The engine is presented with an illegal opponent move during a game. It rejects the move, allows another move to be entered, and continues playing correctly. |
| Z02 | The engine is presented with an illegal position at the start of a game. It detects the problem and ends the game. |
| P01 | A Java developer wants to use DokChess with a chess frontend that supports engine integration but not any protocol implemented by the solution. They can implement the new protocol without changing existing code and then integrate the engine as usual. |
