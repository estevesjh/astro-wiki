---
type: Source
title: "Analytical properties of Einasto dark matter haloes"
description: "Derives closed-form analytical expressions and series expansions for the projected surface mass density and gravitational lensing properties of Einasto dark matter haloes using Mellin integral transforms."
tags: ["dark-matter", "einasto-profile", "gravitational-lensing"]
aliases: ["2012A&A...540A..70R", "1202.5242"]
bibcode: "2012A&A...540A..70R"
arxiv: "1202.5242"
doi: "10.48550/arXiv.1202.5242"
year: 2012
first_author: "Retana-Montenegro, E."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:54:46Z }
resource: "https://ui.adsabs.harvard.edu/abs/2012A&A...540A..70R"
sources:
  - id: "raw"
    resource: "../../raw/2012A&A...540A..70R"
    title: "Analytical properties of Einasto dark matter haloes"
    author: "human:retana-montenegro"
    last_modified: "2012-01-01T00:00:00Z"
---

# Retana-Montenegro (2012): Analytical properties of Einasto dark matter haloes

## Summary

Retana-Montenegro et al. (2012) present an analytical investigation of the spatial and gravitational lensing properties of spherical dark matter haloes described by the three-parameter Einasto density profile, motivated by $N$-body cold dark matter (CDM) simulations showing that nonsingular Einasto models outperform two-parameter singular profiles such as the [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) across a wide mass range.[^raw] For the 3D spatial properties, the authors derive an asymptotic expansion for the dimensionless half-mass parameter $d_n$ and closed-form expressions in terms of incomplete gamma functions for the cumulative mass profile $M(r)$ and gravitational potential $\Psi(r)$.[^raw]

To address the absence of a general analytical formula for the projected surface mass density $\Sigma(\xi)$, the authors apply the Mellin integral transform formalism to the Abel projection integral, obtaining closed-form solutions for $\Sigma(x)$, cumulative surface mass $M(x)$, deflection angle $\alpha(x)$, deflection potential $\psi(x)$, convergence $\kappa(x)$, mean convergence $\bar{\kappa}(x)$, shear $\gamma(x)$, and magnification $\mu(x)$ in terms of the Fox $H$ function.[^raw] For integer and half-integer values of the Einasto index $n$, these expressions reduce to Meijer $G$ functions (and elementary or exponential-integral functions for $n = 1/2$), while power and logarithmic-power series expansions enable arbitrary-precision evaluation and asymptotic analysis at small and large radii.[^raw] Comparing the projected Einasto and S\'ersic surface mass densities at matching indices shows that the Einasto profile has higher central surface mass density, less sensitivity to $n$ and radius in the inner region, and more extended outer wings, leading to distinct strong- and weak-lensing properties.[^raw]

## Key Claims & Measurements

- Derived a five-term asymptotic expansion for the half-mass constant $d_n$ solving $2\Gamma(3n, d_n) = \Gamma(3n)$ up to $\mathcal{O}(n^{-5})$: $d_n \approx 3n - \frac{1}{3} + \frac{8}{1215 n} + \frac{184}{229635 n^2} + \frac{1048}{31000725 n^3} - \frac{17557576}{1242974068875 n^4}$.[^raw]
- Showed that the Einasto halo has a finite total mass $M = 4\pi \rho_0 h^3 n \Gamma(3n)$, a finite central gravitational potential $\Psi_0 = (GM/h)\,\Gamma(2n)/\Gamma(3n)$ with parabolic inner fall-off and Keplerian outer behaviour, and a finite central surface mass density $\Sigma(0) = 2n \rho_0 h \Gamma(n)$.[^raw]
- Derived closed-form analytical expressions for the Einasto surface mass density and lensing quantities ($\Sigma$, $M$, $\alpha$, $\psi$, $\kappa$, $\bar{\kappa}$, $\gamma$, $\mu$) in terms of the Fox $H$ function for general $n$, reducing to Meijer $G$ functions for integer and half-integer $n$.[^raw]
- Established distinct small-radius ($x \ll 1$) asymptotic scaling of $\Sigma(x)$ across three regimes: $\propto x^2$ correction for $n < 1$, $x^2$ with $\ln(1/2)$ coefficient for $n = 1$, and $\propto x^{1 + 1/n}$ correction for $n > 1$, while $M(x) \propto x^2$ and $\psi(x) \sim (\kappa_{\text{c}}/2)x^2$ for all $n$.[^raw]
- Demonstrated that at large radii ($x \gg 1$), the projected surface mass density decays as $\Sigma(x) \sim \sqrt{8n\pi}\,\rho_0 h\,\mathrm{e}^{-x^{1/n}}\,x^{1 - 1/(2n)}$.[^raw]
- Showed that for $n = 1/2$ (the Gaussian case), all lensing functions reduce to elementary or exponential-integral expressions, including $\Sigma(x) = \sqrt{\pi}\rho_0 h\,\mathrm{e}^{-x^2}$ and $\kappa(x) = \kappa_{\text{c}}\,\mathrm{e}^{-x^2}$.[^raw]
- Confirmed via profile comparison that Einasto and S\'ersic surface mass densities differ: for fixed index, the Einasto profile exhibits higher central surface mass density and more spread-out external wings, implying different lensing properties.[^raw]

## Key Equations & Formalism

- Einasto 3D mass density profile (central-density and scale-length parameterization):
  $$\rho(r) = \rho_0 \exp\left[-\left(\frac{r}{h}\right)^{1/n}\right]$$
  where $\rho_0 = \rho_{\text{s}}\mathrm{e}^{d_n} = \rho_{-2}\mathrm{e}^{2n}$ is the central density, $h = r_{\text{s}}/d_n^n = r_{-2}/(2n)^n$ is the scale length, and $n$ is the Einasto index.[^raw]
- Half-mass parameter $d_n$ asymptotic expansion:
  $$d_n \approx 3n - \frac{1}{3} + \frac{8}{1215\,n} + \frac{184}{229635\,n^2} + \frac{1048}{31000725\,n^3} - \frac{17557576}{1242974068875\,n^4} + \mathcal{O}\left(\frac{1}{n^5}\right)$$
  ensuring that $r_{\text{s}}$ encloses half of the total mass $M$.[^raw]
- Projected surface mass density (Abel transform integral):
  $$\Sigma(x) = 2\,\rho_0\,h\,\int_x^{\infty} \frac{\mathrm{e}^{-s^{1/n}}\,s\,\mathrm{d}s}{\sqrt{s^2 - x^2}}$$
  where $x = \xi/h$ is the dimensionless projected radius in the sky plane and $s = r/h$ is the dimensionless 3D radius.[^raw]
- Small-radius ($x \ll 1$, $n > 1$) and large-radius ($x \gg 1$) asymptotic expansions of $\Sigma(x)$:
  $$\Sigma(x) \sim \rho_0\,h\left[\,2\Gamma(n+1) - \frac{\sqrt{\pi}}{n+1}\,\frac{\Gamma\left(\tfrac{n-1}{2n}\right)}{\Gamma\left(\tfrac{2n-1}{2n}\right)}\,x^{1+\frac{1}{n}}\,\right] \quad (x \ll 1,\, n > 1)$$
  $$\Sigma(x) \sim \sqrt{8n\pi}\,\rho_0\,h\,\mathrm{e}^{-x^{1/n}}\,x^{1-\frac{1}{2n}} \quad (x \gg 1)$$
  governing the central cuspiness and outer exponential fall-off in lensing applications.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $r$ | 3D radial distance from halo centre | length |
| $\xi$ | Projected radius in the sky plane | length |
| $n$ | Einasto index defining steepness of logarithmic slope $\gamma(r) \propto r^{1/n}$ | dimensionless |
| $m$ | S\'ersic index | dimensionless |
| $\rho_0$ | Central 3D mass density ($\rho_0 = \rho_{\text{s}}\mathrm{e}^{d_n} = \rho_{-2}\mathrm{e}^{2n}$) | mass per volume |
| $h$ | Einasto scale length ($h = r_{\text{s}}/d_n^n = r_{-2}/(2n)^n$) | length |
| $r_{\text{s}}$ | 3D half-mass radius | length |
| $r_{-2}$ | Radius where $\rho(r) \propto r^{-2}$ | length |
| $d_n$ | Dimensionless constant ensuring $r_{\text{s}}$ encloses half the total mass | dimensionless |
| $x$ | Dimensionless projected radius ($x = \xi/h$) | dimensionless |
| $s$ | Dimensionless 3D radius ($s = r/h$) | dimensionless |
| $\Sigma(x)$ | Projected surface mass density | mass per area |
| $\kappa_{\text{c}}$ | Characteristic convergence normalization | dimensionless |
| $\psi(x)$ | Dimensionless lensing deflection potential | dimensionless |

## Data, Mocks & Tools Used

- **Mathematica** (`entities/mathematica`, candidate) — Used for evaluating the Meijer $G$ function representation of the Einasto surface mass density in the profile comparison against the S\'ersic profile.[^raw]

## Entities Mentioned

- [Millennium Run](../entities/millennium.md) — Cited for $N$-body simulation Einasto index trends ($n \sim 5.88$ for galaxy-sized haloes, $n \sim 4.35$ for cluster-sized haloes, and $n \sim 3.33$ for the most massive haloes).[^raw]
- **Aquarius** (`entities/aquarius`, candidate) — Cited for high-resolution galaxy-sized dark matter halo fits using the Einasto profile.[^raw]
- **THINGS** (`entities/things`, candidate) — Cited for spiral galaxy HI rotation-curve modelling with the Einasto profile.[^raw]
- **Mathematica** (`entities/mathematica`, candidate) — Software package used to evaluate Meijer $G$ functions for the Einasto-vs-S\'ersic surface mass density comparison.[^raw]

## Concepts Covered

- [Einasto Profile](../concepts/einasto-profile.md) — Core subject: derives 3D spatial quantities, $d_n$ expansion, projected surface mass density, and gravitational lensing observables via Mellin transforms.[^raw]
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Contrasted as the standard singular two-parameter halo model commonly used in lensing studies and $N$-body comparisons.[^raw]
- **S\'ersic Profile** (`concepts/sersic-profile`, candidate) — Compared directly against the projected Einasto surface mass density at matching indices $m = n$, demonstrating differences in central density and outer wings.[^raw]
- **Gravitational Lensing** (`concepts/gravitational-lensing`, candidate) — Derives closed-form strong- and weak-lensing quantities ($\Sigma$, $\alpha$, $\psi$, $\kappa$, $\bar{\kappa}$, $\gamma$, $\mu$, critical curves) for spherical Einasto lenses.[^raw]
- **Cusp-Core Problem** (`concepts/cusp-core-problem`, candidate) — Motivating context comparing cored galaxy rotation-curve observations against cuspy $N$-body CDM predictions.[^raw]

## Limitations & Caveats

- The analytical derivations assume a spherically symmetric mass distribution and do not treat triaxiality or substructure.[^raw]
- General values of the Einasto index $n$ yield expressions in terms of the Fox $H$ function (and infinite series expansions), which require numerical evaluation of special functions or series truncation rather than elementary functions (except in special cases such as $n = 1/2$).[^raw]
- The asymptotic expansion for $d_n$ is derived in the large-$n$ regime and truncated at $\mathcal{O}(n^{-5})$.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Retana-Montenegro, E. (2012). "Analytical properties of Einasto dark matter haloes." 2012A&A...540A..70R.
