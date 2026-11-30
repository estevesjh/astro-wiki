# Astro Page Templates (OKF v0.2)

## Source

```markdown
---
type: Source
title: "<Paper Title>"
description: "<One-sentence summary of the paper's core scientific contribution.>"
tags: ["<domain>", "<topic>"]
aliases: ["<CamelCaseKey>", "<bibcode>", "<arxiv_id>"]
bibcode: "<bibcode>"
arxiv: "<arxiv_id>"
doi: "<doi>"
year: <YYYY>
first_author: "<First Author>"
journal: "<Journal>"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/<model>", at: YYYY-MM-DDTHH:MM:SSZ }
resource: "https://ui.adsabs.harvard.edu/abs/<bibcode>"
sources:
  - id: "raw"
    resource: "../../raw/<bibcode>"
    title: "<Paper Title>"
    author: "human:<author-slug>"
    last_modified: YYYY-01-01T00:00:00Z
---

# <Author (Year)>: <Short Paper Title>

## Summary
[2-3 paragraphs synthesizing the scientific problem, methodology, and main findings.][^raw]

## Key Claims & Measurements
- <Specific quantitative finding, parameter constraint, or theoretical claim with numbers.>[^raw]

## Key Equations & Formalism
- <Equation name/context>:
  $$<LaTeX equation>$$
  where <brief variable definitions>.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Cluster optical richness | dimensionless |

## Data, Mocks & Tools Used
- [<Entity Name>](../entities/<slug>.md) — <how used in this paper>[^raw]

## Entities Mentioned
- [<Entity Name>](../entities/<slug>.md) — <role in this paper>

## Concepts Covered
- [<Concept Name>](../concepts/<slug>.md) — <how this paper treats it>

## Limitations & Caveats
- <Explicit assumption, systematic limit, or regime of validity.>[^raw]

## Key Figures
- `<figure_filename>` — <one-line description of what the figure shows>[^raw]

[^raw]: <First Author et al. (Year)>. "<Paper Title>." <Bibcode>.
```

---

## Entity

```markdown
---
type: Entity
title: "<Entity Display Name>"
description: "<One-sentence summary of what this survey, simulation, code, telescope, or collaboration is.>"
tags: ["<survey|telescope|simulation|code|catalog|collaboration>", "<domain>"]
generated: { by: "llm-wiki-agy/<model>", at: YYYY-MM-DDTHH:MM:SSZ }
sources:
  - id: "<source-slug>"
    resource: "../sources/<source-slug>.md"
    title: "<Source title>"
    author: "human:<author-slug>"
    last_modified: YYYY-01-01T00:00:00Z
---

# <Entity Display Name>

## Overview
[1-2 paragraphs describing the entity, scope, footprint/specs, and scientific role.][^<source-slug>]

## Key Facts
- **Subtype:** survey | telescope | simulation | code | catalog | collaboration
- **Domain:** <domain>[^<source-slug>]
- **Key Specifications:** <footprint, depth, resolution, cosmology, or algorithm summary>[^<source-slug>]

## Relevance
[Why this entity matters across the papers in this wiki.][^<source-slug>]

## Related
- [<Related Entity>](../entities/<slug>.md) — <relationship>
- [<Related Concept>](../concepts/<slug>.md) — <connection>

## Source History
- [<source-slug>](../sources/<source-slug>.md) — <contribution>

[^<source-slug>]: <Source title>. <Author>. <Year>.
```

---

## Concept

```markdown
---
type: Concept
title: "<Concept Display Name>"
description: "<One-sentence definition of this astrophysics/cosmology concept.>"
tags: ["<physical-effect|observable|method|scaling-relation|systematic|model>", "<domain>"]
generated: { by: "llm-wiki-agy/<model>", at: YYYY-MM-DDTHH:MM:SSZ }
sources:
  - id: "<source-slug>"
    resource: "../sources/<source-slug>.md"
    title: "<Source title>"
    author: "human:<author-slug>"
    last_modified: YYYY-01-01T00:00:00Z
---

# <Concept Display Name>

## Definition
[Clear, rigorous astrophysics definition.][^<source-slug>]

## Mathematical Formulation
$$<Canonical LaTeX relation or estimator>$$
[Define key terms and conventions consistently with the Master Table of Notations.][^<source-slug>]

## How It Works
[Physical mechanism, statistical model, or algorithmic workflow.][^<source-slug>]

## Key Points
- <Atomic scientific insight or scaling behavior.>[^<source-slug>]

## Measurement & Model Evolution
- **<Newest Year>:** <Latest measurement/model.>[^<new-source-slug>]
- **<Older Year>:** <Earlier value/model> *(superseded by [<new-source-slug>](../sources/<new-source-slug>.md))*.[^<old-source-slug>]

## Applications
[Where it is applied across surveys, mocks, or mass calibration.][^<source-slug>]

## Related Concepts
- [<Related Concept>](../concepts/<slug>.md) — <connection>
- [<Relationship Page>](../relationships/<slug>.md) — <what it covers>

## Source History
- [<source-slug>](../sources/<source-slug>.md) — <what this paper contributed>

[^<source-slug>]: <Source title>. <Author>. <Year>.
```

---

## Relationship

```markdown
---
type: Relationship
title: "<A Name> <Relation> <B Name>"
description: "<One sentence stating how A and B relate scientifically.>"
tags: ["<domain>"]
relation: compares | tensions-with | calibrates | biases | extends | supersedes | validates-on | cross-correlates
between: ["<id-a>", "<id-b>"]
generated: { by: "llm-wiki-agy/<model>", at: YYYY-MM-DDTHH:MM:SSZ }
sources:
  - id: "<source-slug>"
    resource: "../sources/<source-slug>.md"
    title: "<Source title>"
    author: "human:<author-slug>"
    last_modified: YYYY-01-01T00:00:00Z
---

# <A Name> <Relation> <B Name>

## Summary
[1-2 paragraphs explaining the scientific relationship between A and B.][^<source-slug>]

## Key Differences
(Include comparison table when `relation: compares`; otherwise summarize mechanism/impact.)

## Evidence
- <Specific empirical or theoretical evidence from a paper.>[^<source-slug>]

## Tradeoffs / Physical Mechanism
- <Key tension, systematic bias, or calibration lever.>[^<source-slug>]

## Related
- [<A>](../<dir>/<slug>.md) — <role>
- [<B>](../<dir>/<slug>.md) — <role>

## Source History
- [<source-slug>](../sources/<source-slug>.md) — <contribution>

[^<source-slug>]: <Source title>. <Author>. <Year>.
```

---

## Overview

```markdown
---
type: Overview
title: "<Overview Title>"
description: "<One-sentence scope of this synthesis.>"
tags: ["overview", "<domain>"]
generated: { by: "llm-wiki-agy/<model>", at: YYYY-MM-DDTHH:MM:SSZ }
sources:
  - id: "<source-slug>"
    resource: "../sources/<source-slug>.md"
    title: "<Source title>"
    author: "human:<author-slug>"
    last_modified: YYYY-01-01T00:00:00Z
---

# <Overview Title>

## Big Picture
[Synthesis of the field state across the cited papers.][^<source-slug>]

## Key Concepts
- [<Concept>](../concepts/<slug>.md) — <role>

## Key Entities
- [<Entity>](../entities/<slug>.md) — <role>

## Relationships
- [<Relationship>](../relationships/<slug>.md) — <insight>

## Open Questions and Contradictions
- <Unresolved systematic, cosmological tension, or next-generation requirement.>[^<source-slug>]

[^<source-slug>]: <Source title>. <Author>. <Year>.
```
