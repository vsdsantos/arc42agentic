# Playing Strength

## 11.3 Risk: Target Playing Strength Is Not Achieved

The [quality goals](../01-Einfuehrung-und-Ziele/01-02-Qualitaetsziele.md) require both acceptable playing strength and a simple, accessible solution. There are also efficiency requirements. It is uncertain whether the planned Java solution, with its object-oriented domain model and simple move selection, can meet these competing goals.

The risk could manifest as weak play, long response times, or both. This would be especially problematic during live demonstrations, because the audience might not take the solution seriously and see it as merely a toy.

It is unclear at what point playing strength would be considered unacceptably weak.

### Contingency plan

Parts of the live demonstration could be omitted from presentations. Games played in advance could be shown instead.

### Risk mitigation

We make the quality goals concrete using suitable [scenarios](../10-Qualitaetsanforderungen/10-02-Qualitaetsszenarien.md). We then use chess literature (specifically, chess problems) to develop test cases (unit and integration tests) that define the expected playing strength. This lets us determine early where the engine stands.
