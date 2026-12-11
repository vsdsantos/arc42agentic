# Business Context

## 3.1 Business Context

![Business context of DokChess](../images/Abb09_04_FachlicherKontext.png)

---

### Human opponent (user)

Chess is played by two opponents who take turns moving their pieces. DokChess takes the role of one opponent and plays against a human. The two sides need to exchange information, such as their moves and draw offers.

### Computer opponent (external system)

Instead of a human opponent, DokChess can also play against another engine. The information exchange requirements are the same.

### Opening books (external system)

There is a wealth of chess literature on openings, the early phase of a game. This knowledge is available in libraries and databases, some free and some commercial.

DokChess does not create an opening library. Instead, it can optionally connect to one to play knowledge-based moves in the opening, as human players expect.

### Endgame tablebases (external system)

When only a few pieces remain on the board (e.g. just the two kings and a queen), endgame tablebases can be used, similarly to opening books. They record whether every possible position with that combination of pieces is won, drawn, or lost, and may also provide the next move needed to win.

DokChess does not create an endgame tablebase. Instead, one can optionally be connected to ensure that clearly won games are converted to wins, or to use the tablebase knowledge for analysis and position evaluation.
