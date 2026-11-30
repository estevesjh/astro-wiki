---
type: Source
title: "Ellipsoidal collapse and an improved model for the number and spatial distribution of dark matter haloes"
description: "Incorporates ellipsoidal collapse dynamics into the excursion set formalism via a mass-dependent moving barrier, improving object-by-object halo mass predictions, the halo mass function, and large-scale halo bias."
tags: ["cosmology", "halo-mass-function", "halo-bias"]
aliases: ["2001MNRAS.323....1S", "astro-ph/9907024"]
bibcode: "2001MNRAS.323....1S"
arxiv: "astro-ph/9907024"
doi: "10.1046/j.1365-8711.2001.04006.x"
year: 2001
first_author: "Sheth, Ravi K."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:56:40Z }
resource: "https://ui.adsabs.harvard.edu/abs/2001MNRAS.323....1S"
sources:
  - id: "raw"
    resource: "../../raw/2001MNRAS.323....1S"
    title: "Ellipsoidal collapse and an improved model for the number and spatial distribution of dark matter haloes"
    author: "human:sheth"
    last_modified: "2001-01-01T00:00:00Z"
---

# Sheth (2001): Ellipsoidal collapse and an improved model for the number and spatial distribution of dark matter haloes

## Summary
The standard Press--Schechter and excursion set formalism combines spherical collapse with Gaussian initial density fluctuations, yielding a constant collapse barrier $\delta_{\rm sc}(z)$ independent of halo mass.[^raw] While this model reproduces the high-mass end of the dark matter halo mass function reasonably well, it overpredicts the abundance of low-mass haloes compared to N-body simulations of hierarchical clustering.[^raw] Because perturbations in Gaussian random fields are inherently triaxial, their collapse depends on the surrounding tidal shear field—parametrized by the initial ellipticity $e$ and prolateness $p$—in addition to the initial overdensity.[^raw]

Using the homogeneous ellipsoidal collapse model (following Bond & Myers 1996) together with the statistics of Gaussian random fields, the authors relate the most probable ellipticity $e_{\rm mp} = (\sigma/\delta)/\sqrt{5}$ (at average prolateness $p = 0$) to the mass variance $\sigma(m)$, transforming the constant spherical barrier into a mass-dependent "moving" barrier $\delta_{\rm ec}(\sigma, z)$.[^raw] In this picture, less massive haloes experience stronger external tides and therefore require a higher initial overdensity to collapse by redshift $z$, whereas massive haloes ($\sigma/\sigma_* \ll 1$) approach the spherical collapse limit $\delta_{\rm sc}(z)$.[^raw]

Incorporating this moving barrier into the excursion set random-walk framework substantially reduces the object-by-object scatter between predicted and actual halo masses in N-body simulations.[^raw] Statistically, the first-crossing distribution of the ellipsoidal barrier reproduces the halo mass function measured in GIF simulations (across SCDM, $\Lambda$CDM, and OCDM cosmologies) and predicts a large-scale Eulerian halo-to-mass bias relation that exhibits the low-mass upturn seen in scale-free N-body simulations.[^raw]

## Key Claims & Measurements
- In an Einstein-de Sitter universe, the spherical collapse threshold is $\delta_{\rm sc}(z) = 1.68647\,(1+z)$, and virialization in both the spherical and ellipsoidal freeze-out prescriptions occurs at a density contrast of $179$ times the critical density.[^raw]
- The critical overdensity for ellipsoidal collapse $\delta_{\rm ec}(e,p)$ is well fit with $\beta = 0.47$ and $\gamma = 0.615$ (tested for initial $\delta = 0.04215$ and $e, p$ in steps of $0.025$ with $|p| \le e$).[^raw]
- For a Gaussian field with average $p = 0$ and most probable ellipticity $e_{\rm mp} = (\sigma/\delta)/\sqrt{5}$, the moving barrier scales as $\delta_{\rm ec}(\sigma, z) = \delta_{\rm sc}(z)[1 + \beta(\sigma^2/\sigma_*^2)^\gamma]$ with $\sigma_*(z) \equiv \delta_{\rm sc}(z)$.[^raw]
- The first-crossing distribution of independent random walks across the ellipsoidal moving barrier is accurately approximated with $q = 0.3$ and $A \approx 0.3222$, compared to $q = 0$ and $A = 1/2$ for the standard spherical constant-barrier model.[^raw]
- Using the GIF simulation barrier parameters $a = 0.707$, $b = 0.5$, and $c = 0.6$, the moving-barrier excursion set prediction for large-scale Eulerian bias $b_{\rm Eul}(\nu) = 1 + b_{\rm Lag}(\nu)$ reproduces the low-mass upturn observed in Jing's $n = -0.5$ scale-free simulations and matches GIF simulations of SCDM, $\Lambda$CDM, and OCDM across $z_{\rm form} = 0, 1, 2, 4$.[^raw]

## Key Equations & Formalism
- **Ellipsoidal collapse threshold as a function of ellipticity and prolateness** (plus sign for $p < 0$, minus sign for $p > 0$):
  $$\frac{\delta_{\rm ec}(e,p)}{\delta_{\rm sc}} = 1 + \beta \left[5\,(e^2 \pm p^2)\,\frac{\delta^2_{\rm ec}(e,p)}{\delta^2_{\rm sc}}\right]^\gamma$$
  where $\beta = 0.47$, $\gamma = 0.615$, and $\delta_{\rm sc}$ is the spherical collapse threshold.[^raw]
- **Moving barrier for ellipsoidal collapse** (setting $p = 0$ and $e_{\rm mp} = (\sigma/\delta)/\sqrt{5}$):
  $$\delta_{\rm ec}(\sigma, z) = \delta_{\rm sc}(z)\left(1 + \beta \left[\frac{\sigma^2}{\sigma_*^2(z)}\right]^\gamma\right)$$
  where $\sigma_*(z) \equiv \delta_{\rm sc}(z)$ and $\sigma(m)$ is the rms density fluctuation on the Lagrangian scale of mass $m$.[^raw]
- **Ellipsoidal-collapse halo mass function** (first-crossing distribution):
  $$\nu\,f(\nu) = 2A\left(1 + \frac{1}{\nu^{2q}}\right)\left(\frac{\nu^2}{2\pi}\right)^{1/2}\exp\left(-\frac{\nu^2}{2}\right)$$
  where $\nu \equiv \delta_{\rm sc}(z)/\sigma(m)$, $q = 0.3$, and $A \approx 0.3222$.[^raw]
- **Large-scale Lagrangian and Eulerian halo bias** ($b_{\rm Eul}(\nu) = 1 + b_{\rm Lag}(\nu)$):
  $$b_{\rm Lag}(\nu) = \frac{1}{\sqrt{a}\,\delta_{\rm sc}(z)}\left[\sqrt{a}\,(a\nu^2) + \sqrt{a}\,b\,(a\nu^2)^{1-c} - \frac{(a\nu^2)^c}{(a\nu^2)^c + b\,(1-c)(1-c/2)}\right]$$
  where $a = 0.707$, $b = 0.5$, and $c = 0.6$ parametrize the GIF barrier shape.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $n(m,z)$ | Comoving number density of bound haloes of mass $m$ at redshift $z$ | $\mathrm{volume}^{-1}\,\mathrm{mass}^{-1}$ |
| $\bar\rho$ | Mean background matter density | $\mathrm{mass}\,\mathrm{volume}^{-1}$ |
| $\sigma(m), \sigma(r)$ | Linear rms density fluctuation on Lagrangian scale $r$ enclosing mass $m$ | dimensionless |
| $\delta_{\rm sc}(z)$ | Critical linear overdensity for spherical collapse at redshift $z$ | dimensionless |
| $\delta_{\rm ec}(e,p), \delta_{\rm ec}(\sigma,z)$ | Critical linear overdensity for ellipsoidal collapse | dimensionless |
| $\nu$ | Peak-height parameter, $\delta_{\rm sc}(z)/\sigma(m)$ | dimensionless |
| $\sigma_*(z)$ | Characteristic variance scale $\sigma_*(z) \equiv \delta_{\rm sc}(z)$ | dimensionless |
| $e, p$ | Initial shear-field ellipticity and prolateness ($|p| \le e$) | dimensionless |
| $B(\sigma, z)$ | Excursion set absorbing barrier height | dimensionless |
| $f(\nu)$ | First-crossing distribution of random walks across the barrier | dimensionless |
| $b_{\rm Lag}(\nu), b_{\rm Eul}(\nu)$ | Large-scale Lagrangian and Eulerian halo-to-mass bias | dimensionless |
| $\beta, \gamma$ | Ellipsoidal collapse barrier fit parameters ($\beta = 0.47$, $\gamma = 0.615$) | dimensionless |
| $a, b, c$ | GIF moving-barrier shape parameters ($a = 0.707$, $b = 0.5$, $c = 0.6$) | dimensionless |

## Data, Mocks & Tools Used
- **GIF Simulations** (`entities/gif`, candidate) — N-body simulations of SCDM, $\Lambda$CDM, and OCDM cosmologies used to test the mass function and rescaled halo bias across $z_{\rm form} = 0, 1, 2, 4$.[^raw]
- **Jing Scale-Free Simulations** (`entities/jing-scale-free`, candidate) — $n = -0.5$ scale-free N-body simulations used to test the low-mass upturn in the large-scale halo-to-mass bias relation.[^raw]

## Entities Mentioned
- None from the canonical controlled vocabulary appear in the provided text; the paper compares analytic excursion set predictions against **GIF Simulations** (`entities/gif`, candidate) and scale-free N-body simulations.[^raw]

## Concepts Covered
- [Halo Mass Function](../concepts/halo-mass-function.md) — Derives an improved analytic mass function from the first-crossing distribution of an ellipsoidal moving barrier.[^raw]
- [Halo Model](../concepts/halo-model.md) — Derives the large-scale halo-to-mass bias relation $b_{\rm Eul}(\nu)$ from two-barrier excursion set crossings.[^raw]
- **Ellipsoidal Collapse** (`concepts/ellipsoidal-collapse`, candidate) — Models triaxial halo collapse in an external shear field parametrized by ellipticity $e$ and prolateness $p$.[^raw]
- **Excursion Set Formalism** (`concepts/excursion-set`, candidate) — Extends random-walk barrier crossings from a constant spherical barrier to a mass-dependent moving barrier.[^raw]
- [Navarro-Frenk-White (NFW) Density Profile](../concepts/nfw-profile.md) — Noted in the discussion as qualitatively consistent with the moving-barrier result that less massive haloes form from higher-overdensity regions at earlier times.[^raw]

## Limitations & Caveats
- The freeze-out radius along each collapsing axis is a free parameter chosen so that virialization occurs at $179$ times the critical density, matching spherical collapse.[^raw]
- Relating $\sigma(m)$ to ellipticity $e$ via $e_{\rm mp} = (\sigma/\delta)/\sqrt{5}$ at $p = 0$ is a deterministic approximation that neglects the substantial scatter in $g(e, p|\delta)$ present in Gaussian random fields.[^raw]
- The mass function and bias formulas are derived using unconstrained Brownian-motion random walks as a practical approximation rather than a fully rigorous treatment of spatial correlations and stochasticity.[^raw]
- In the comparison to Jing's scale-free simulations, the bias curve was evaluated using the GIF barrier parameters ($a=0.707, b=0.5, c=0.6$) even though the scale-free mass function differs slightly from the GIF fit.[^raw]

## Key Figures
- `ecmodelf5.eps` — Figure from the paper (caption lies in the truncated middle section of the provided text).[^raw]
- `ecmodelf6.eps` — Figure from the paper (caption lies in the truncated middle section of the provided text).[^raw]

[^raw]: Sheth, Ravi K. (2001). "Ellipsoidal collapse and an improved model for the number and spatial distribution of dark matter haloes." 2001MNRAS.323....1S.
