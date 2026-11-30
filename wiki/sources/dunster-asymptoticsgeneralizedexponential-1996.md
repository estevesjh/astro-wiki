---
type: Source
title: "Dunster-AsymptoticsGeneralizedExponential-1996"
description: "Derives uniform asymptotic approximations with explicit, realistic error bounds for the generalized exponential integral E_p(z) as p -> infinity and as |z| -> infinity across Stokes discontinuities."
tags: ["applied-mathematics", "asymptotic-analysis", "stokes-phenomenon"]
aliases: ["Dunster-AsymptoticsGeneralizedExponential-1996"]
bibcode: "Dunster-AsymptoticsGeneralizedExponential-1996"
arxiv: ""
doi: ""
year: 2026
first_author: "Unknown"
journal: "ter-A"
data_tier: "full-md"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:23:53Z }
resource: "https://ui.adsabs.harvard.edu/abs/Dunster-AsymptoticsGeneralizedExponential-1996"
sources:
  - id: "raw"
    resource: "../../raw/Dunster-AsymptoticsGeneralizedExponential-1996"
    title: "Dunster-AsymptoticsGeneralizedExponential-1996"
    author: "human:unknown"
    last_modified: "2026-01-01T00:00:00Z"
---

# Unknown (2026): Dunster-AsymptoticsGeneralizedExponential-1996

## Summary

This paper (T. M. Dunster, *Proc. R. Soc. Lond. A* 452, pp. 1351–1367, 1996) presents a rigorous asymptotic investigation of the generalized exponential integral $E_p(z)$ for real order $p$ and complex argument $z$, treating $E_p(z)$ as a solution of a linear differential equation rather than via its integral representation.[^raw] This differential-equation approach enables the derivation of explicit and realistic error bounds for all approximations obtained in both the large-order limit ($p \to \infty$) and the large-argument limit ($|z| \to \infty$).[^raw]

For $p \to \infty$, two complementary approximations are derived: first, a Liouville–Green expansion in inverse powers of $p$ involving elementary functions and recursively computed polynomial coefficients $U_s(q)$, uniformly valid in $|\arg(z)| \le \pi - \delta$ (excluding a neighbourhood of $z = -p$); and second, a uniform approximation valid in an unbounded domain containing the negative real axis ($\arg(z) = \pi$) based on the theory of almost coalescent turning points near $z = -p$, expressed in terms of the complementary error function.[^raw]

For $|z| \to \infty$ with $0 < p \le |z| + \alpha$ ($\alpha$ bounded), the paper refines earlier Stokes-smoothing results by providing explicit error bounds across $-\pi + \delta < \arg(z) < 3\pi - \delta$.[^raw] By splitting $E_p(z)$ into an $n$-term inverse-power series in $z$ plus a remainder proportional to $E_{p+n}(z)$ with $p + n \sim O(|z|)$, the first approximation applies the large-$p$ complementary error function result directly, while a higher-order expansion in inverse powers of $|z|$ is constructed by treating $\arg(z)$ as the independent variable and approximating via parabolic cylinder functions.[^raw]

## Key Claims & Measurements

- **Large-$p$ elementary expansion (Theorem 2.1):** Valid for $p > \{1 - \cos(\delta)\}^{-1}$ and uniformly for $|\arg(x)| \le \pi - \delta$ (where $x = z/p$ and $\delta > 0$ is an arbitrary small constant), with coefficients $U_s(q)$ that are polynomials of degree $2s$ in $q = (1 + x)^{-1}$.[^raw]
- **Large-$p$ turning-point approximation (Theorem 3.1):** Near $x = -1$ ($z = -p$), the differential equation has two turning points $x_1, x_2$ separated by $O(p^{-1/2})$ as $p \to \infty$; the resulting complementary error function approximation holds for $p > 0$ in an unbounded $x$-domain $X_1(a_1)$ containing the negative real axis.[^raw]
- **First Stokes-smoothing approximation (Corollary 4.1):** For $p > 0$ and $-\pi + \delta < \arg(z) < 3\pi - \delta$, truncating the asymptotic series at $n$ terms such that $p + n = |z| + \alpha$ ($\alpha$ bounded) yields a uniform complementary error function smoothing term with explicit error bounds.[^raw]
- **Higher-order Stokes-smoothing expansion (§5):** Treating $E_{p+n}(|z|e^{i\arg(z)})$ as a function of $\arg(z)$ with $|z|$ large yields a uniform expansion in inverse powers of $|z|$ valid for $p > 0$, $\alpha$ real and bounded, and $-\pi + \delta < \arg(z) < 3\pi - \delta$, expressed via parabolic cylinder functions.[^raw]
- **Publication metadata in source header:** Published in *Proceedings: Mathematical, Physical and Engineering Sciences*, Vol. 452, No. 1949 (8 June 1996), pp. 1351–1367, by The Royal Society; supported by NSF grant DMS 9404389.[^raw]

## Key Equations & Formalism

*(Note: Displayed equations in the extracted Markdown source were marked `<!-- formula-not-decoded -->`; only explicit mathematical relations present in the decoded text are recorded below.)*[^raw]

- **Liouville–Green variable scaling (§2):**
  $$y = z^{p/2} e^{z/2} E_p(z), \qquad z = p x$$
  which transforms the differential equation for $E_p(z)$ into a form amenable to Olver's Liouville–Green theory with large parameter $p$.[^raw]
- **Polynomial argument for recursive coefficients (§2):**
  $$q = (1 + x)^{-1}$$
  where the expansion coefficients $A_s(\zeta) = U_s(q)$ are polynomials in $q$ of degree $2s$ with $A_0(\zeta) = 1$.[^raw]
- **Remainder scaling for Stokes smoothing (§4):**
  $$x = (p + n)^{-1} z, \qquad p + n = |z| + \alpha$$
  where $\alpha$ is bounded, allowing Theorem 3.1 to be applied directly to $E_{p+n}(z)$ in the remainder of the $n$-term inverse-power series.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $E_p(z)$ | Generalized exponential integral of order $p$ and argument $z$ | dimensionless; $p \in \mathbb{R}$, $z \in \mathbb{C}$ |
| $p$ | Order parameter of $E_p(z)$ | real ($p > 0$ or $p \to \infty$) |
| $z$ | Complex argument of $E_p(z)$ | complex ($z \in \mathbb{C}$) |
| $x$ | Scaled variable ($z/p$ in §2–3; $(p+n)^{-1}z$ in §4) | dimensionless |
| $\delta$ | Arbitrary small positive constant bounding sector angles | dimensionless ($\delta > 0$) |
| $q$ | Auxiliary variable $(1 + x)^{-1}$ | dimensionless |
| $U_s(q)$ | Polynomials of degree $2s$ in $q$ | dimensionless |
| $n$ | Truncation index of the inverse-power series in $z$ | integer |
| $\alpha$ | Bounded offset in $p + n = |z| + \alpha$ | dimensionless, bounded |
| $\zeta$ | Liouville-transformed independent variable | dimensionless |
| $\operatorname{erfc}$ | Complementary error function | dimensionless |

## Data, Mocks & Tools Used

- None (purely analytical asymptotic study of linear differential equations for $E_p(z)$).[^raw]

## Entities Mentioned

- None from the astrophysics controlled vocabulary.[^raw]

## Concepts Covered

- None from the astrophysics controlled vocabulary (focuses on uniform asymptotic expansions, turning-point theory, and Stokes smoothing for $E_p(z)$).[^raw]

## Limitations & Caveats

- The elementary-function expansion in Theorem 2.1 is restricted to $p > \{1 - \cos(\delta)\}^{-1}$ and $|\arg(x)| \le \pi - \delta$, and is not valid in a neighbourhood of $x = -1$ ($z = -p$).[^raw]
- In §3, points near the boundaries of $E_3$ and $E_2'$ in the second quadrant are excluded from $X_1(a_1)$ because connecting paths to $x = +\infty$ would pass close to singularities of $\psi(p, \zeta)$ or violate monotonicity requirements.[^raw]
- In §4, choosing $n$ so large that $|z| = o(p + n)$ causes series terms to grow rapidly after reaching a minimum near $n \sim O(|z|)$, making the expansion numerically unsatisfactory; conversely, choosing $p + n = o(|z|)$ shrinks the angular domain of validity below $[-\pi + \delta, 3\pi - \delta]$.[^raw]
- In §5, the parabolic-cylinder asymptotic solutions are not valid in unbounded domains, requiring matching at $\arg(z) = 0$ and $\arg(z) = 2\pi$ rather than at infinity.[^raw]
- In the raw Markdown extraction, displayed equations were not decoded (`<!-- formula-not-decoded -->`), so full closed-form expressions for the theorems and error bounds are not directly available in the text.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Unknown (2026). "Dunster-AsymptoticsGeneralizedExponential-1996." Dunster-AsymptoticsGeneralizedExponential-1996.
