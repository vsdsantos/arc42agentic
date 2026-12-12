# Integration

## 4.4 Integration

DokChess does not have a graphical user interface. Instead, it communicates through standard input and output. It uses the text-based XBoard protocol ([→ Decision 9.1, “How does the engine communicate with the outside world?”](../09-Architecture-Decisions/09-01-Integration.md)). DokChess can be operated interactively from the command line if you know the XBoard commands and how to interpret the engine's responses ([→ Concept 8.3, “User Interface”](../08-Cross-cutting-Concepts/08-03-User-Interface.md)), as shown below.

![Operating DokChess from the command line](../images/Abb09_07_DokChess_CommandLine.png)

The DokChess engine is connected through a reactive approach (“Reactive Extensions”) ([→ Section 6, Runtime View, “Move Calculation Walkthrough”](../06-Runtime-View/06-01-Move-Calculation.md)). This lets DokChess remain responsive while calculating a move; for example, a user can force it to move immediately.

On Windows, DokChess is integrated with a UI through a batch file (`.bat`), which starts the Java Virtual Machine (JVM) with the class containing the `main` method ([→ Section 7, Deployment View](../07-Deployment-View/07-01-Windows-Infrastructure.md)).
