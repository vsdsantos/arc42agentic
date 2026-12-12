# Chess Domain Model

## 8.2 Chess Domain Model

> “A game of chess is played between two opponents who move their pieces alternately on a square board called a chessboard.”
>
> (Quote from the FIDE Laws of Chess)

The different parts of the system exchange chess-specific data, especially the board position and the moves made by both sides. All modules use the same classes for input and return parameters.

This section provides a high-level overview of these data structures and their dependencies. Details are in the source-code documentation (Javadoc). The classes and enums are in the *de.dokchess.allgemein* package.

A chess piece is defined by its color (black or white) and type (king, queen, etc.). In DokChess's domain model, a piece does not know where it is located. Like all other classes in the domain model, it is immutable.

![A piece has a color (e.g. white) and a type (e.g. pawn)](../images/Abb09_18_Piece.png)

The chessboard consists of 8 × 8 squares arranged in 8 ranks (1–8) and 8 files (a–h). The *Feld* class represents a square. Since a square can contain at most one piece, a move needs only to specify its origin and destination. The only exception is pawn promotion on the opponent's back rank, where the player chooses which piece to promote to (usually, but not necessarily, a queen). Castling is represented as a king move of two squares in the relevant direction.

![A move goes from one square to another](../images/Abb09_19_Move.png)

The *Stellung* class represents the current board position. It primarily contains the pieces on the board, represented internally as a two-dimensional array (8 × 8). Empty squares are represented by `null`. The complete game state also includes whose turn it is, whether castling is still possible, and whether an en passant capture is available.

![The Stellung class (excerpt; castling details omitted)](../images/Abb09_20_Position.png)

The *Stellung* class is also immutable. Its `fuehreZugAus()` method returns a new position with the updated game state ([→ Decision 9.2, “Should position objects be mutable?”](../09-Architecture-Decisions/09-02-Position-Objects.md)).
