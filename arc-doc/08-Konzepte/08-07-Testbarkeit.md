# Testability

## 8.7 Testability

Nothing is more embarrassing for a chess engine than making an illegal move.

Extensive unit tests ensure the functionality of the individual DokChess modules. Alongside `src/main`, which contains the Java source code for the modules, the source tree includes a `src/test` directory. It mirrors the package structure and contains JUnit 4 unit tests for the corresponding classes.

Pure unit tests of individual classes use the class name followed by `Test`. There are also tests that check how modules work together, and in some cases the whole system. These tests verify that DokChess plays correctly, including with checkmate puzzles. More extensive and longer-running integration tests, such as playing through complete games, are under `src/integTest`.

Many tests require a position as input. They use Forsyth–Edwards Notation (FEN), which represents a complete game position as a compact, single-line string, making it well suited to automated tests. For example, the initial position is written in FEN as:

```text
"rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
```

Lowercase letters represent black pieces and uppercase letters represent white pieces. The notation uses English piece names (Rook, Pawn, etc.).

![Example position (White to move is checkmated)](../images/Abb09_24_Beispielstellung.png)

The position shown above, with White to move before move 79, after 30 plies without a capture or pawn move, would be written in FEN as:

```text
"6r1/6pp/7r/1B5K/1P3k2/N7/3R4/8 w - - 30 79"
```

This can be read as “six empty squares, a black rook, one empty square, next rank …”.

More details about the notation are available, for example, on Wikipedia. The *Stellung* class has a constructor that accepts a FEN string, and its `toString` method also returns FEN.

In addition to functional correctness, tests check whether the required response times are met for representative positions. These use the `@Test` annotation's timeout parameter. The results depend on the hardware being used.
