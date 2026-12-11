# Plausibility Checks and Validation

## 8.4 Plausibility Checks and Validation

DokChess is, in simplified terms, an algorithm that responds to an opponent's moves with its own. There are two relevant input channels to validate: interactive opponent input through the XBoard protocol, and opening books provided as files.

Input received through the XBoard protocol is parsed by the corresponding subsystem. For unknown or unimplemented commands, DokChess sends the client an XBoard `Error` command.

For a move command, the Game Rules subsystem checks whether the move complies with the rules. DokChess responds to illegal moves with the XBoard `Illegal move` command. This should not happen when using a graphical frontend, since these typically send only legal moves. It is mainly relevant when interacting through the command line ([→ 8.3, “User Interface”](08-03-Benutzungsoberflaeche.md)).

When setting up a position, DokChess checks compliance with the protocol, but not whether the position itself is legal. In extreme cases, this can cause the Engine subsystem to throw errors during a game—for example, if no kings are placed on the board.

For opening books, DokChess only checks whether it can open and read the file. If it cannot (e.g. because the file was not found), it throws an exception ([→ 8.5](08-05-Fehlerbehandlung.md)). The Opening subsystem also reports problems it detects while reading the file (e.g. an invalid format) as runtime errors.

However, DokChess does not validate the contents of the opening book. For example, it does not detect illegal moves recorded for a position. Users are responsible for the quality of the book ([→ Section 3, Business Context](../03-Kontextabgrenzung/03-01-Fachlicher-Kontext.md)). In extreme cases, the engine may respond with an illegal move.
