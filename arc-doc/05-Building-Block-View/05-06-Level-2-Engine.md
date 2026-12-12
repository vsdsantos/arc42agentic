# Level 2: Engine

## 5.6 Level 2: Engine (White Box)

As shown in the figure below, the Engine consists of move search and position evaluation. If an opening book is available, the engine first delegates move selection to it. Move search is used only if the book has no recommendation.

![Engine subsystem, building block view, Level 2](../images/Abb09_13_EngineSubsystem.png)
*Figure: Engine subsystem, building block view, Level 2*

| Module | Brief description |
| --- | --- |
| [Move Search](05-07-Move-Search.md) | Finds the best move for a position under specified conditions. |
| [Position Evaluation](05-08-Position-Evaluation.md) | Evaluates a position from a player's perspective. |
| *Table: Modules of the Engine subsystem* | |
