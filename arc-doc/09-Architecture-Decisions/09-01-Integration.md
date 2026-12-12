# 09-01 Frontend Integration

## Status

Accepted (2026-03-10)

## Context

A key requirement is that DokChess works with existing chess frontends. This decision addresses how to connect the engine to those frontends.

Several graphical interfaces for chess programs exist. DokChess can work with different frontends depending on the communication protocol used. This directly affects interoperability and the ability to adapt to future chess software.

Relevant factors:

- Frontends must run at least on Windows desktop operating systems
- Support for freely available frontends
- Preference for established (chess) standards ([→ 2.3 Conventions](../02-Constraints/02-03-Conventions.md))
- Relevant quality attributes ([→ 1.2 Quality Goals](../01-Introduction-and-Goals/01-02-Quality-Goals.md))
- Quality goal: use existing frontends (interoperability)
- Quality goal: inviting experimentation platform (modifiability)
- Risk: frontend integration fails ([→ 11.1](../11-Risks-and-Technical-Debt/11-01-Frontend.md))

Assumption:

- Reviewing a small selection of available frontends will reveal all relevant integration options.

Alternatives considered:

- Option 1: UCI Protocol (Universal Chess Interface, [details](https://www.chessprogramming.org/UCI))
- Option 2: XBoard Protocol (also known as WinBoard or Chess Engine Communication Protocol, [details](https://www.chessprogramming.org/Chess_Engine_Communication_Protocol))

Frontends investigated (as of 2011):

- Arena Chess GUI (freely available, Windows)
- Fritz for Fun (commercial, Windows)
- WinBoard/XBoard (open source, Windows, macOS, Linux/Unix)

Both protocols are text-based. Communication uses stdin/stdout, and the frontend starts the engine in a separate process.

| | Arena 3 | Fritz for Fun | WinBoard/XBoard |
| --- | --- | --- | --- |
| UCI protocol | Yes | Yes | — |
| XBoard protocol | Yes | — | Yes |
| *Table: Protocols and frontends* | | | |

## Decision

DokChess implements the **XBoard protocol** as its primary communication protocol.

XBoard was selected because it supports freely available frontends on Windows as well as other operating systems, especially macOS and Linux. Arena is the preferred frontend on Windows and supports both protocols.

DokChess's structure remains open to adding alternative protocols (e.g. UCI) later without changing the engine itself ([→ 5.1](../05-Building-Block-View/05-01-Level-1.md)).

## Consequences

Positive:

- Broader interoperability with freely available frontends across multiple operating systems
- Low barrier to adoption through free tools
- Good debugging support through the preferred frontend, Arena
- Extensibility is preserved: additional protocols can be added later

Negative:

- UCI is not implemented natively at first, so UCI-specific integrations are initially unavailable
- The evaluation of integration options is based on a limited selection of frontends

Neutral / implications for further development:

- The communication interface must remain stable so that protocols can be added later without changing the engine.
