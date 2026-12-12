# Frontend Integration

## 11.1 Risk: Frontend Integration Fails

There is no prior experience connecting an engine to an existing chess frontend. Existing open-source engines are written in C and distributed as executable programs (e.g. `.exe` files on Windows). Since DokChess is developed in Java, these engines provide limited inspiration. Nothing is known about communication protocols.

If a working integration cannot be implemented, DokChess cannot be used with existing frontends. This would mean not only losing an important feature ([see Requirements Overview](../01-Introduction-and-Goals/01-01-Requirements-Overview.md)), but also undermining the credibility of the solution as a whole, especially as a reference example.

### Contingency plan

A simple text-based user interface could be implemented to interact with the engine. Creating a custom graphical frontend would require more effort (see also [Risk 11.2](11-02-Effort.md)).

### Risk mitigation

A proof of concept will provide confidence as early as possible.
