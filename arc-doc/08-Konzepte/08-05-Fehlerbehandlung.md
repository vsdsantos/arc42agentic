# Error Handling

## 8.5 Exception and Error Handling

DokChess has no user interface of its own, so it must communicate problems to the outside world.

DokChess subsystem methods throw runtime exceptions. During asynchronous move calculation, the Engine subsystem also reports errors through `onError` notifications. Custom extensions (e.g. a custom move-selection strategy) must handle errors accordingly; checked exceptions such as `java.io.IOException` should be wrapped as appropriate.

The Javadoc for the relevant methods and constructors documents the few expected exceptions in DokChess, such as problems reading an opening book or attempting to calculate a move for an invalid position (if detected). All other exceptions are programming errors; please report them at [https://github.com/DokChess/](https://github.com/DokChess/).

The XBoard subsystem catches all exceptions and reports them through the XBoard protocol using the `tellusererror` command. A graphical frontend typically displays them in an error dialog or alert box. The image below shows an example in the Arena chess frontend.

![Arena displays a DokChess error: file not found](../images/Abb09_22_FehlermeldungArena.png)

DokChess then continues to operate normally. The user decides whether continuing makes sense in the situation—for example, they can continue playing without an opening book.
