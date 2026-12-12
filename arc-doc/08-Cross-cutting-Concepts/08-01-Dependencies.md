# Dependencies Between Modules

## 8.1 Dependencies Between Modules

DokChess is intended to invite experimentation and extension of the engine ([→ Section 1, Requirements Overview](../01-Introduction-and-Goals/01-01-Requirements-Overview.md)). Its modules are therefore loosely coupled through interfaces.

Modules are implementations of Java interfaces. Java classes that need other modules indicate this through methods such as `set<Module>(<Interface> …)`. They do not resolve dependencies themselves—for example, by constructing instances with `new` or using a factory. Instead, the caller resolves dependencies by creating suitable implementations and wiring them together through setter methods ([Dependency Injection](https://martinfowler.com/articles/injection.html), or DI).

This allows alternative implementations within DokChess and lets users add functionality using the Decorator pattern [Gamma+94]. Aspect-oriented programming (AOP) approaches based on dynamic proxies also work well with Java interfaces. This approach to dependencies also improves testability ([→ Concept 8.7](08-07-Testability.md)).

DokChess does not use a dedicated DI framework. Modules are wired directly in source code, but only in unit tests and glue code (e.g. the `Main` class). To let experimenters choose a DI implementation, configuration is not driven by annotations.

Since the Java modules are plain old Java objects (POJOs), they can be configured with frameworks such as [Spring](https://projects.spring.io/spring-framework/) or CDI (Contexts and Dependency Injection for the Java EE Platform).
