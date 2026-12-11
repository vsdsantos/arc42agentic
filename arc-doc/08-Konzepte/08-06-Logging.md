# Logging and Tracing

## 8.6 Logging, Recording, and Tracing

Analysis capabilities are useful to anyone extending or improving DokChess, especially when investigating unexpected behavior.

The functionality can be checked effectively with unit tests. This is especially true for the correct implementation of the chess rules, the engine's playing behavior ([→ 8.7, “Testability”](08-07-Testbarkeit.md)), and custom extensions.

DokChess therefore does not produce fine-grained log output and does not use logging solutions such as log4j. This avoids a dependency on an external library that would otherwise spread throughout the source code, and keeps logging concerns from cluttering the code.

In addition to interacting with DokChess through a shell ([→ 8.3, “User Interface”](08-03-Benutzungsoberflaeche.md)), clients often provide a way to record communication over the XBoard protocol. Common chess frontends can write log files and/or display a protocol window during the game. The following image shows this feature in Arena.

![Arena's XBoard protocol window](../images/Abb09_23_ProtokollfensterArena.png)

These tools are invaluable when the engine hangs and it is unclear what happened over the XBoard protocol. Since they are readily available, DokChess does not implement its own communication-protocol tracing.
