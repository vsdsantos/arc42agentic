---
name: arc42-write-s03-context
description: "Writes arc42 Section 3 (Context and Scope): system boundaries, business and technical context, and external interfaces."
---

# Write arc42 Section 3: Context and Scope

## Purpose

Define the system boundary and its communication partners (neighboring systems and users). Always describe external interfaces from a business perspective; include the technical perspective when useful. This is a core arc42 section.

## Files

```text
03-Kontextabgrenzung/
├── 03-01-Fachlicher-Kontext.md
└── 03-02-Technischer-Kontext.md
```

## Questions for the user

### 3.1 Business context

Ask who uses the system and which roles exist; which external systems it communicates with; what data each partner sends and receives; whether batch or scheduled interactions exist; and which business domains are involved.

### 3.2 Technical context

Ask about protocols (HTTP/REST, gRPC, AMQP, MQTT, JDBC), network topology, communication channels, authentication/authorization, and interface quality-of-service requirements (latency, throughput, availability).

## Codebase analysis

Identify external systems from connection strings, clients, and database configuration; protocols from dependencies; interfaces from controllers/specifications/listeners; authentication from security configuration; and roles from authorization configuration.

## Templates

```markdown
# Business Context

## Context Diagram
<!-- Show the system as a black box and all external communication partners. -->

## Communication Partners
| Partner | Input to the system | Output from the system | Description |
|---|---|---|---|
| <User/system> | <Data sent> | <Data received> | <Brief description> |
```

```markdown
# Technical Context

## Technical Context Diagram
<!-- Show channels and protocols to communication partners. -->

## Channel Mapping
| Partner | Channel/protocol | Data format | Authentication | Notes |
|---|---|---|---|---|
| <Partner> | <e.g. REST/HTTPS> | <e.g. JSON> | <e.g. OAuth2> | <Optional> |

## Business-to-Technical Mapping
| Business interface | Technical implementation |
|---|---|
| <e.g. order intake> | <e.g. POST /api/orders over HTTPS, JSON> |
```

## Best practices

Include a context diagram and partner table; show every external interface; give an overview rather than implementation detail; show data flows (not only dependencies); distinguish what flows from how it is transported; call out risky interfaces; and group partners when there are many.

## Cross-references

- **Section 5:** External interfaces in the context must appear in the Level 1 building-block view.
- **Section 7:** Technical context overlaps with deployment.
- **Section 10:** Capture interface quality-of-service requirements.
