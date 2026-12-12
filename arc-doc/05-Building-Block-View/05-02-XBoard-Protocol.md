# XBoard Protocol

## 5.2 XBoard Protocol (Black Box)

### Purpose and responsibilities

This subsystem implements communication with a client (e.g. a graphical frontend) using the text-based XBoard protocol ([→ Decision 9.1](../09-Architecture-Decisions/09-01-Integration.md)).

It reads commands from standard input, validates them against the game rules, and passes them to the engine. The subsystem receives the engine's responses (especially its moves) as events, formats them according to the protocol, and sends them back through standard output. It therefore drives the entire game and also contains the `main` method.

### Interfaces

The subsystem exposes its functionality through the Java classes *de.dokchess.xboard.XBoard* and *de.dokchess.xboard.Main*:

![XBoard and Main classes](../images/Abb09_09_XBoardInterfaces.png)
*Figure: XBoard and Main classes*

| Method | Brief description |
| --- | --- |
| `setEingabe` | Sets the protocol input through dependency injection ([→ Concept 8.1](../08-Cross-cutting-Concepts/08-01-Dependencies.md)). This is typically standard input (`stdin`); automated tests, for example, use a different source. |
| `setAusgabe` | Sets the protocol output. This is typically standard output (`stdout`); automated tests use a different destination. |
| `setSpielregeln` | Sets an implementation of the game rules ([→ 5.3 Game Rules (Black Box)](05-03-Game-Rules.md)). |
| `setEngine` | Sets an implementation of the engine ([→ 5.4 Engine (Black Box)](05-04-Engine.md)). |
| `spielen` | Starts the communication loop (input, processing, output), which continues until the quit command. |
| *Table: Methods of the XBoard class* | |

### Location / files

The implementation is in the *de.dokchess.xboard…* packages.

### Open issues

The protocol implementation is incomplete, but it meets DokChess's requirements. In particular, it does not support:

- Time control
- Permanent brain (thinking while the other side is thinking)
- Draw offers and resignation by the other side
- Chess variants (alternative rules, e.g. Chess960)
