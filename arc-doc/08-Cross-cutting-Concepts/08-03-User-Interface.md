# User Interface

## 8.3 User Interface

DokChess has no graphical user interface of its own; it communicates with the outside world through the XBoard protocol ([→ Decision 9.1](../09-Architecture-Decisions/09-01-Integration.md)). This section provides a brief overview.

The protocol is text-based. Starting DokChess in a command-line environment (Unix shell, Windows command prompt, etc.) allows users to interact with the engine if they know the essential XBoard commands (see the image in [Section 4](../04-Solution-Strategy/04-01-Introduction.md)). The table below shows an example exchange. Each command ends with a newline. By default, the engine plays Black; this can be changed with the `white` protocol command.

| Client → DokChess | DokChess → Client | Description |
| --- | --- | --- |
| *xboard* | | Client requests the XBoard protocol (required because engines may support different or even multiple protocols). |
| | (newline) | |
| *protover 2* | | Protocol version 2 |
| | *feature done=1* | Line-by-line announcement of additional engine features (none in this case) |
| *e2e4* | | White moves the pawn from e2 to e4 |
| | *move b8c6* | Black (DokChess) moves the knight from b8 to c6 |
| *quit* | | The client ends the game (DokChess terminates) |
| *Table: Example XBoard communication between a client and DokChess* | | |

The protocol is described in detail in [Mann+2009]. The XBoard Protocol subsystem is responsible for its implementation in DokChess ([→ Building Block View 5.2](../05-Building-Block-View/05-02-XBoard-Protocol.md)).

DokChess is typically used with a graphical chess frontend such as Arena (see the image below). The frontend receives the opponent's moves—usually from a human—through a convenient interface, sends them to DokChess as XBoard commands (the “Client → DokChess” column above), and displays the responses graphically (the “DokChess → Client” column). The opponent can also be another chess engine.

![DokChess in the Arena chess frontend on Windows](../images/Abb09_21_ArenaFrontend.png)
