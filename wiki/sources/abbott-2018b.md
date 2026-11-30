---
type: Source
title: "Dark Energy Survey year 1 results: Cosmological constraints from galaxy clustering and weak lensing"
description: "Joint analysis of galaxy clustering and weak gravitational lensing from Dark Energy Survey Year 1 data, yielding competitive and statistically consistent LCDM and wCDM constraints with Planck CMB, BAO, and supernovae."
tags: ["cosmology", "weak-lensing", "galaxy-clustering", "author-selection"]
author_selection: true
aliases: ["2018PhRvD..98d3526A", "1708.01530"]
bibcode: "2018PhRvD..98d3526A"
arxiv: "1708.01530"
doi: "10.1103/PhysRevD.98.043526"
year: 2018
first_author: "Abbott, T. M. C."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:16:45Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018PhRvD..98d3526A"
sources:
  - id: "raw"
    resource: "../../raw/2018PhRvD..98d3526A"
    title: "Dark Energy Survey year 1 results: Cosmological constraints from galaxy clustering and weak lensing"
    author: "human:abbott"
    last_modified: "2018-01-01T00:00:00Z"
---

# Abbott (2018): Dark Energy Survey year 1 results: Cosmological constraints from galaxy clustering and weak lensing

## Summary
This paper presents cosmological parameter constraints from a combined analysis of galaxy clustering and weak gravitational lensing using first-year imaging data from the Dark Energy Survey ([DES Year 1](../entities/des-y1.md)).[^raw] By jointly analyzing three two-point correlation functions of galaxy density and cosmic shear in optical bands at late cosmic times, the analysis achieves constraining power in the $\Omega_m$--$S_8$ plane comparable to cosmic microwave background (CMB) measurements from [Planck](../entities/planck.md).[^raw]

Within $\Lambda$CDM, the [DES Year 1](../entities/des-y1.md) constraints on $\Omega_m$ and $S_8$ are statistically compatible with [Planck](../entities/planck.md) according to Bayesian evidence tests, despite visual offsets at the $1$--$2\sigma$ level toward slightly lower clustering amplitude.[^raw] Combining [DES Year 1](../entities/des-y1.md) with [Planck](../entities/planck.md), baryon acoustic oscillations (BAO), and supernova (JLA) datasets tightens constraints on $\Omega_m$, $S_8$, and the dark energy equation of state $w$ in $w$CDM, while also informing the Hubble constant $H_0$ and the sum of neutrino masses $\sum m_\nu$.[^raw] All results were derived under a blinded analysis protocol with redundant implementations and marginalization over measurement systematics and neutrino mass unless explicitly stated otherwise.[^raw]

## Key Claims & Measurements
- **Joint $\Lambda$CDM constraints (DES Y1 + Planck + BAO + supernovae):** Combining [DES Year 1](../entities/des-y1.md) with [Planck](../entities/planck.md), BAO, and supernova data yields $S_8 = 0.802 \pm 0.012$ and $\Omega_m = 0.298 \pm 0.007$.[^raw]
- **$\Lambda$CDM consistency with Planck:** [DES Year 1](../entities/des-y1.md) and [Planck](../entities/planck.md) are consistent in $\Lambda$CDM with a Bayes factor of $R = 6.6$ when varying $\sum m_\nu$, and $R = 3.4$ when fixing $\sum m_\nu = 0.06\,\mathrm{eV}$.[^raw]
- **Fixed neutrino mass $S_8$ comparison:** Fixing $\sum m_\nu = 0.06\,\mathrm{eV}$ in $\Lambda$CDM gives $S_8 = 0.793^{+0.019}_{-0.026}$ for [DES Year 1](../entities/des-y1.md), compared to $S_8 = 0.801 \pm 0.032$ for KiDS+GAMA and $S_8 = 0.742 \pm 0.035$ for KiDS+2dFLenS+BOSS (a $\sim 1.2\sigma$ difference with the latter).[^raw]
- **Uncertainty comparison with KiDS-450:** [DES Year 1](../entities/des-y1.md) $S_8$ uncertainties are roughly $\sqrt{2}$ narrower than those from KiDS-450.[^raw]
- **$w$CDM dark energy equation of state:** Combining [DES Year 1](../entities/des-y1.md) with [Planck](../entities/planck.md), BAO, and supernova data constrains $w = -1.00_{-0.04}^{+0.05}$.[^raw]
- **Neutrino mass upper limit:** Combining DES, JLA, BAO, and [Planck](../entities/planck.md) yields a $95\%$ C.L. upper limit of $\sum m_\nu < 0.26\,\mathrm{eV}$, loosening the external bound by nearly $20\%$ (from $0.22\,\mathrm{eV}$).[^raw]
- **Hubble constant shift:** Combining [DES Year 1](../entities/des-y1.md) and [Planck](../entities/planck.md) shifts the [Planck](../entities/planck.md) $H_0$ constraint by more than $1\sigma$ toward local measurements.[^raw]

## Key Equations & Formalism
*(Note: The middle sections of the source text containing the two-point correlation function definitions were truncated in the provided excerpt; the equations below reflect the explicit mathematical relations present in the available text.)*

- **Joint 95% C.L. upper limit on the sum of neutrino masses in $\Lambda$CDM (DES + Planck + JLA + BAO):**
  $$\sum m_\nu < 0.26\,\mathrm{eV}$$
  where $\sum m_\nu$ is the sum of the masses of the three light neutrino species.[^raw]
- **Fixed-neutrino-mass ($\sum m_\nu = 0.06\,\mathrm{eV}$) $\Lambda$CDM comparison on $S_8$:**
  $$S_8 = 0.793^{+0.019}_{-0.026} \quad (\text{DES Y1})$$
  compared alongside KiDS+GAMA ($0.801 \pm 0.032$) and KiDS+2dFLenS+BOSS ($0.742 \pm 0.035$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_m$ | Present-day total matter density parameter | dimensionless |
| $\sigma_8$ | RMS linear matter density fluctuation amplitude at $8\,h^{-1}\,\mathrm{Mpc}$ | dimensionless |
| $S_8$ | Clustering amplitude parameter | dimensionless |
| $w$ | Dark energy equation-of-state parameter in $w$CDM | dimensionless |
| $\sum m_\nu$ | Sum of the three light neutrino masses | $\mathrm{eV}$ |
| $\Omega_\nu h^2$ | Physical neutrino energy density parameter | dimensionless |
| $R$ | Bayes factor measuring dataset consistency in parameter space | dimensionless |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |

## Data, Mocks & Tools Used
- [DES Year 1](../entities/des-y1.md) — First-year optical imaging galaxy clustering and weak gravitational lensing two-point correlation measurements.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB temperature/polarization constraints combined and tested for consistency against DES Y1.[^raw]
- [KiDS-450 / KiDS+GAMA / KiDS+2dFLenS+BOSS](../entities/kids.md) — External weak lensing and spectroscopic galaxy clustering datasets compared on $S_8$.[^raw]
- **JLA & BAO** (`entities/jla-bao`, candidate) — Supernova (JLA) and baryon acoustic oscillation datasets combined with DES Y1 and Planck.[^raw]
- [chainconsumer](../entities/chainconsumer.md) — Plotting package used to generate many of the paper's figures.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Parent optical imaging survey.[^raw]
- [DES Year 1](../entities/des-y1.md) — Primary dataset analyzed in this work.[^raw]
- [DES Year 3](../entities/des-y3.md) — Planned next-generation DES analysis covering $>3\times$ the Y1 area to greater depth.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB reference dataset used for consistency tests and joint cosmological fits.[^raw]
- [KiDS-450](../entities/kids.md) — Contemporary weak lensing survey compared in $S_8$ precision and value.[^raw]

## Concepts Covered
- [$S_8$ / $\sigma_8$ cosmological tension across probes](../concepts/s8-tension.md) — Comparison of low-redshift weak lensing + clustering ($\Omega_m$, $S_8$, $H_0$) against early-universe Planck CMB predictions.[^raw]
- **3x2pt Galaxy Clustering and Weak Lensing** (`concepts/three-by-two-point`, candidate) — Joint analysis of three two-point functions of galaxy density and cosmic shear.[^raw]
- **Neutrino Mass Constraints** (`concepts/neutrino-mass`, candidate) — Impact of varying vs. fixing $\sum m_\nu$ on $\Omega_m$--$S_8$ contours and joint upper limits.[^raw]

## Limitations & Caveats
- **Choice of neutrino mass prior:** Fixing $\sum m_\nu = 0.06\,\mathrm{eV}$ shrinks the Planck $\Omega_m$--$S_8$ contours and shifts DES contours to slightly lower $\Omega_m$ and higher $S_8$, reducing the DES+Planck Bayes factor from $R = 6.6$ to $R = 3.4$.[^raw]
- **Cross-survey uncertainty comparisons:** Direct comparison of $S_8$ values and uncertainties between DES Y1 and KiDS-450 is limited by differences in scale cuts, neutrino mass priors, and treatment of observational systematics.[^raw]
- **Truncated source excerpt:** The middle sections of the raw LaTeX text were omitted in the provided input excerpt, limiting extraction of intermediate methodology equations and systematics priors.[^raw]

## Key Figures
- `dpnl_l.pdf` — $\Lambda$CDM constraints comparing DES Y1 and Planck without lensing in the $\Omega_m$--$S_8$ plane.[^raw]
- `de_l.pdf` — Joint $\Lambda$CDM constraints combining DES Y1, Planck, BAO, and supernovae.[^raw]
- `dpnl_w_4.pdf` — $w$CDM constraints from DES, Planck, BAO, and supernovae.[^raw]
- `hubble.pdf` — Impact of combining DES Y1 and Planck on $H_0$ constraints relative to local measurements.[^raw]
- `de_nu.pdf` — Joint constraints on $\sum m_\nu$ from DES Y1, Planck, BAO, and JLA.[^raw]
- `dpnl_fixednu.pdf` — $\Lambda$CDM constraints on $\Omega_m$ and $\sigma_8$ from Planck without lensing and all three DES probes with $\sum m_\nu$ fixed at $0.06\,\mathrm{eV}$.[^raw]
- `bfhist.pdf`, `bias.pdf`, `cs_cl.pdf`, `dcosmos.pdf`, `dcov.pdf`, `dcut4.pdf`, `di3.pdf`, `hilo.pdf`, `plot_nofzs.pdf` — Additional figures present in the raw figure set (captions not included in the provided text excerpt).[^raw]

[^raw]: Abbott, T. M. C. (2018). "Dark Energy Survey year 1 results: Cosmological constraints from galaxy clustering and weak lensing." 2018PhRvD..98d3526A.
