# Position Evaluation

## 5.8 Position Evaluation (Black Box)

### Purpose and responsibilities

This module evaluates a position from a player's perspective. The result is a number: 0 represents an equal position, a positive number an advantage for the player, and a negative number a disadvantage. The higher the absolute value, the greater the advantage or disadvantage. This makes it possible to compare positions.

### Interfaces

The module exposes its functionality through the *de.dokchess.engine.bewertung.Bewertung* interface. *de.dokchess.engine.bewertung.ReineMaterialBewertung* is a very simple implementation. The interface contains constants for typical evaluations.

![Bewertung interface and ReineMaterialBewertung class](../images/Abb09_15_SchnittstellenBewertung.png)

| Method | Brief description |
| --- | --- |
| `bewerteStellung` | Returns an evaluation of the given position from the perspective of the specified color. A higher value is better. |
| *Table: Methods of the Bewertung interface* | |

### ReineMaterialBewertung

This implementation considers only the pieces on the board (material). Each piece type has a value (pawn 1, knight 3, …, queen 9), and the values of the pieces are summed. The player's pieces count positively and the opponent's negatively. Thus, equal material has a value of 0; losing a queen, for example, reduces the value by 9.

### Location / files

The implementation is in the *de.dokchess.engine.bewertung…* packages.

### Open issues

Pure material evaluation does not consider where a piece is located. A pawn on its starting square is worth the same as one about to promote, and a knight on the edge is equivalent to one in the center. There is plenty of room for improvement, deliberately left open because DokChess is intended to invite experimentation.
