# Structure

## 4.2 Structure of DokChess

DokChess is implemented as a Java program with a `main` routine. At a high level, it consists of:

- an implementation of the chess rules
- the engine, which calculates moves
- a connection to a graphical user interface using the XBoard protocol
- an adapter for a specific opening-book format (Polyglot Opening Book)

This decomposition makes it possible to replace parts such as the communication protocol or opening-book format when needed. Every part is abstracted behind interfaces, and the implementations are assembled through dependency injection ([→ Section 5, Building Block View](../05-Building-Block-View/05-01-Level-1.md), [→ Concept 8.1, “Dependencies Between Modules”](../08-Cross-cutting-Concepts/08-01-Dependencies.md)). The decomposition also makes the software—especially the chess algorithms—easy to test automatically ([→ Concept 8.7, “Testability”](../08-Cross-cutting-Concepts/08-07-Testability.md)).

Algorithms communicate by exchanging domain-oriented data structures implemented as classes (*Piece*, *Move*, etc.; [→ Concept 8.2, “Chess Domain Model”](../08-Cross-cutting-Concepts/08-02-Domain-Model.md)). The design deliberately favors understandability over efficiency. Nevertheless, DokChess achieves acceptable playing strength, as demonstrated by the corresponding scenarios ([→ Section 10, Quality Scenarios](../10-Quality-Requirements/10-02-Quality-Scenarios.md)).

The central data structure is the game position: which pieces are currently on which squares and other information about the position (e.g. whose turn it is). Here too, the implementation of the domain-oriented class favors readability over efficiency. One important aspect is that, like all other domain classes, it is immutable ([→ Decision 9.2, “Should position objects be mutable?”](../09-Architecture-Decisions/09-02-Position-Objects.md)).
