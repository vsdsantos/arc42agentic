# Introduction

## 4.1 Introduction to the Solution Strategy

The following table maps DokChess's quality goals (see [Section 1.2](../01-Einfuehrung-und-Ziele/01-02-Qualitaetsziele.md)) to architectural approaches that support them, providing an introduction to the solution.

| Quality goal | Supporting architectural approaches |
| --- | --- |
| Accessible example (analyzability) | - Architecture overview organized according to arc42<br>- Explicit object-oriented domain model<br>- German module, class, and method names to avoid English chess terminology<br>- Detailed documentation of public interfaces in Javadoc |
| Inviting experimentation platform (modifiability) | - Widely used Java programming language → **(a)**<br>- Interfaces for core abstractions (e.g. position evaluation, game rules)<br>- Immutable objects (position, move, etc.) make it easier to implement different algorithms<br>- Dependency injection to assemble components makes them interchangeable → **(b)**<br>- High test coverage as a safety net |
| Use existing frontends (interoperability) | - Widely used XBoard communication protocol → **(c)**<br>- Portable Java → **(a)** |
| Attractive playing strength (attractiveness) | - Integration of opening books → **(d)**<br>- Minimax algorithm and suitable position evaluation → **(e)**<br>- Integration tests using chess puzzles for tactical motifs and checkmate positions |
| Respond quickly to moves (efficiency) | - Reactive Extensions to calculate moves concurrently and publish newly found better moves as events → **(f)**<br>- Alpha-beta search to optimize Minimax → **(e)**<br>- Efficient implementation of the domain model<br>- Integration tests with time limits |

The lowercase letters in parentheses (**(x)**) locate individual approaches from the table in the schematic diagram below. The rest of Section 4 introduces key architectural aspects and points to further information.

![Informal overview diagram for DokChess](../images/Abb09_06_Ueberblick.png)
*Figure: Informal overview diagram for DokChess*
