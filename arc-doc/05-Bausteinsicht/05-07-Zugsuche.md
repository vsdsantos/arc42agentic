# Move Search

## 5.7 Move Search (Black Box)

### Purpose and responsibilities

This module finds the best move for a position under specified conditions. In theory, chess has a universally optimal move. In practice, the large number of possible moves—and the staggering number of resulting positions to evaluate—makes finding it impossible. Common algorithms such as Minimax therefore explore the game tree only to a certain depth.

### Interfaces

The module exposes its functionality through the *de.dokchess.engine.suche.Suche* interface.

The Minimax algorithm is implemented in the *de.dokchess.engine.suche.MinimaxAlgorithmus* class. *MinimaxParalleleSuche* uses this algorithm and also implements the *Suche* interface. It searches several subtrees in parallel. When it finds a better move, it sends the caller an `onNext` notification through the Observer pattern. It signals the end of the search with `onComplete`.

![Suche interface, MinimaxAlgorithmus and MinimaxParalleleSuche classes](../images/Abb09_14_Schnittstellen_Zugsuche.png)

| Method | Brief description |
| --- | --- |
| `zugSuchen` | Starts searching for a move for the given position. Sends increasingly better moves as events to the supplied observer. The observer is also notified when the search ends and no better move can be found. |
| `sucheAbbrechen` | Cancels the current search. |
| `schliessen` | Closes the search module. No further moves can be calculated afterward. |
| *Table: Methods of the Suche interface* | |

| Method | Brief description |
| --- | --- |
| `setSpielregeln` | Sets an implementation of the game rules through dependency injection ([→ 5.3 Game Rules (Black Box)](05-03-Spielregeln.md)). |
| `setBewertung` | Sets the evaluation function used to evaluate positions when the maximum search depth is reached ([→ 5.8 Position Evaluation (Black Box)](05-08-Stellungsbewertung.md)). |
| `setTiefe` | Sets the maximum search depth in plies; at a depth of 4, each player moves twice. |
| `ermittleBestenZug` | Calculates the best move for the given position using Minimax, the specified position evaluation, and a fixed search depth. The method is blocking and deterministic. |
| *Table: MinimaxAlgorithmus methods* | |

### Location / files

The implementation is in the *de.dokchess.engine.suche…* packages.
