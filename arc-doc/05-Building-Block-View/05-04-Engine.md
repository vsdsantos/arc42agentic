# Engine

## 5.4 Engine (Black Box)

### Purpose and responsibilities

This subsystem calculates the next move from a game position supplied externally. The engine is stateful and plays one game at a time. The default implementation requires an implementation of the game rules; the opening book is optional.

### Interfaces

The subsystem exposes its functionality through the Java interface *de.dokchess.engine.Engine*. The default implementation is the class *de.dokchess.engine.DefaultEngine*.

![Engine interface and implementation](../images/Abb09_11_EngineInterfaces.png)

| Method | Brief description |
| --- | --- |
| `figurenAufbauen` | Sets the engine's state to the given position. If a move calculation is in progress, it is cancelled. |
| `ermittleDeinenZug` | Starts calculating a move for the current position. Returns candidate moves asynchronously through an Observable ([→ Runtime View 6.1](../06-Runtime-View/06-01-Move-Calculation.md)). The engine does not execute the moves. |
| `ziehen` | Executes the specified move, changing the engine's state. If a move calculation is in progress, it is cancelled. |
| `schliessen` | Closes the engine and allows it to release resources. No further move calculations are allowed afterward. |
| *Table: Methods of the Engine interface* | |

| Method | Brief description |
| --- | --- |
| `setSpielregeln` | Sets an implementation of the game rules ([→ 5.3 Game Rules (Black Box)](05-03-Game-Rules.md)). |
| `setEroeffnungsbibliothek` | Sets an optional opening book whose moves take precedence over the engine's own analysis ([→ 5.5 Opening (Black Box)](05-05-Opening.md)). |
| *Table: DefaultEngine methods in addition to those of Engine* | |

[Concept 8.2, “Chess Domain Model”](../08-Cross-cutting-Concepts/08-02-Domain-Model.md) describes the input and return parameters used by the interface (*Move*, *Position*). Details about the Engine subsystem are in the white-box view in [Section 5.6](05-06-Level-2-Engine.md).

### Location / files

The implementation and unit tests are in the *de.dokchess.engine…* packages.
