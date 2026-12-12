# Game Rules

## 5.3 Game Rules (Black Box)

### Purpose and responsibilities

This subsystem contains the rules of chess as defined by the International Chess Federation (FIDE). For a position, it calculates all legal moves and determines whether the position is check, checkmate, or stalemate.

### Interface

The subsystem exposes its functionality through the Java interface *de.dokchess.regeln.Spielregeln*.

The default implementation of this interface is the class *de.dokchess.regeln.DefaultSpielregeln*.

![Game Rules interface](../images/Abb09_10_GameRulesInterface.png)

| Method | Brief description |
| --- | --- |
| `liefereGrundaufstellung` | Returns the initial position for a game. White moves first. |
| `liefereGueltigeZuege` | Returns all legal moves for the current player in a position. The player to move is determined from the position. In case of checkmate or stalemate, an empty collection is returned, never `null`. |
| `aufSchachPruefen` | Checks whether the king of the specified color is under attack, i.e. in check. |
| `aufMattPruefen` | Checks whether the given position is checkmate: the current player is in check and has no move that escapes the attack. This is a loss for the player to move. |
| `aufPattPruefen` | Checks whether the given position is stalemate: the current player has no legal move but is not in check. This is a draw. |
| *Table: Methods of the Game Rules interface* | |

[Concept 8.2, “Chess Domain Model”](../08-Cross-cutting-Concepts/08-02-Domain-Model.md) describes the input and return parameters used by the interface (*Move*, *Position*, *Color*). For more details, see the source-code documentation (Javadoc).

### Location / files

The implementation is in the *de.dokchess.regeln…* packages.

### Open issues

Apart from stalemate, the subsystem cannot detect a draw. In particular, the following rules have not been implemented ([→ Risk 11.2, “Implementation Effort”](../11-Risks-and-Technical-Debt/11-02-Effort.md)):

- 50-move rule
- Threefold repetition
