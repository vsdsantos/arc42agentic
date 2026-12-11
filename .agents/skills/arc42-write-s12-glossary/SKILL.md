---
name: arc42-write-s12-glossary
description: "Writes arc42 Section 12 (Glossary): domain and technical terms, definitions, and optional translations."
---

# Write arc42 Section 12: Glossary

## Purpose

Define the key domain and technical terms stakeholders need when discussing the architecture. Add translations where a multilingual environment requires them.

## Files

Use `12-Glossar/12-01-Begriffe.md`; split into domain terms, technical terms, or abbreviations only when the glossary is extensive.

## Questions for the user

Ask which domain terms are essential, which terms are interpreted differently, which abbreviations need expansion, whether translations are needed, which synonyms should be standardized, and which technical terms need explanation for non-technical stakeholders.

## Codebase analysis

Use entity/class names, enum values, domain packages, framework concepts, abbreviations, and domain-driven design value objects/events as sources for candidate terms. Confirm meaning with the user.

## Templates

```markdown
# Glossary
| Term | Definition |
|---|---|
| <Term> | <Concise definition in this system's context> |
```

For multilingual terms, add a translation column. For a large glossary, group domain terms, technical terms, and abbreviations, with synonyms and related terms where useful.

## Best practices

Use the glossary to establish shared understanding. Keep it concise, focus on domain terminology, resolve synonyms, add translations when needed, and include terms from the Section 8 domain model. Assign a maintainer (e.g. product owner or domain expert).

## Cross-references

- **Section 8:** Add domain-model terms.
- **Section 1:** Capture domain terminology from the requirements overview.
- **All sections:** Include specialized terms used throughout the documentation.
