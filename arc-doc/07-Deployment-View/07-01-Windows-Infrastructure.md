# Windows Infrastructure

## 7.1 Windows Infrastructure

The deployment diagram below shows DokChess running on Windows without an opening book. Arena is used as an example frontend ([→ Decision 9.1, “How does the engine communicate with the outside world?”](../09-Architecture-Decisions/09-01-Integration.md)).

![DokChess deployed on a Windows PC](../images/Abb09_17_DeploymentDokChess.png)

Software prerequisites on the PC:

- Java Runtime Environment SE 11 or later
- The JVM (`javaw.exe`) must be on the path; otherwise, `dokchess.bat` must be adjusted
- Arena (see [http://www.playwitharena.de](http://www.playwitharena.de))

*DokChess.jar* contains the compiled Java code for all modules and all required dependencies (a “fat JAR”). The `dokchess.bat` script starts the Java Virtual Machine with DokChess. Both files are in the same directory on the PC, because `dokchess.bat` refers to the JAR using a relative path.

In Arena, register the script using the German menu item “Engines | Install New Engine…”. In the file chooser, filter the file type to `.bat` files, then select “Winboard” as the engine type. Other chess frontends register an engine in a similar way; see their documentation.

### Open issues

Some Windows frontends allow only `.exe` files to be registered as engines. In that case, DokChess would need an appropriate wrapper.
