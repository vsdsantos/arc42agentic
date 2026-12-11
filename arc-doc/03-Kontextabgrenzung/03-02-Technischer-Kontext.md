# Technical Context

## 3.2 Technical Context

![Technical interactions between DokChess and its collaborators](../images/Abb09_05_TechnischerKontext.png)

---

### XBoard client (external system)

Human players interact with DokChess through a graphical frontend, which is not developed as part of DokChess. Any graphical frontend that supports the XBoard protocol can be used, including XBoard (or WinBoard on Windows), Arena, and Aquarium.

### Polyglot opening book (external system)

Polyglot Opening Book is a binary file format for opening books. DokChess optionally supports connecting to these books. Access is read-only.

---

### Endgames

Implementing a connection to endgame databases (e.g. Nalimov Endgame Tablebases) was ruled out due to the effort involved; see the risks in Section 11. The design remains open to such extensions.
