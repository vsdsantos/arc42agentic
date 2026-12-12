# Opening

## 5.5 Opening (Black Box)

### Purpose and responsibilities

This subsystem provides opening books and implements the Polyglot Opening Book format. Currently, this is the only widely used non-proprietary format. The corresponding book files and tools are freely available online.

### Interfaces

The subsystem exposes its functionality through the Java interface *de.dokchess.eroeffnung.Eroeffnungsbibliothek*. Its implementation is the class *de.dokchess.eroeffnung.polyglot.PolyglotOpeningBook*.

![Opening book interface and PolyglotOpeningBook implementation](../images/Abb09_12_OpeningInterfaces.png)

| Method | Brief description |
| --- | --- |
| `liefereZug` | Returns a move from the book for the given position, or `null` if there is none. |
| *Table: Methods of the Opening Book interface* | |

### PolyglotOpeningBook

The *PolyglotOpeningBook* class is an adapter for the Polyglot Opening Book file format. It implements the *Eroeffnungsbibliothek* interface, reads a binary file in that format, and returns a move for the given position if one is available.

| Method | Brief description |
| --- | --- |
| `PolyglotOpeningBook` | Constructor that takes the file to read. |
| `setAuswahlModus` | Sets how to select a move when the book contains multiple candidates for a position. |

[Concept 8.2, “Chess Domain Model”](../08-Cross-cutting-Concepts/08-02-Domain-Model.md) describes the input and return parameters used by the interface (*Move*, *Position*).

### Location / files

The Polyglot Opening Book implementation, unit tests, and test data are in the *de.dokchess.eroeffnung…* packages.

### Open issues

- The available methods for selecting a move when the opening book contains multiple candidates are limited: first move, most frequently played move, or random move.
- The implementation cannot use multiple book files at the same time and combine their knowledge.
