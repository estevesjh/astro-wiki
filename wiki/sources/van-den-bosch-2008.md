---
type: Source
title: "The importance of satellite quenching for the build-up of the red sequence of present-day galaxies"
description: "Uses an SDSS DR4 galaxy group catalogue to compare stellar-mass-matched central and satellite galaxies, showing that satellite quenching is halo-mass-independent (favoring strangulation over ram-pressure stripping or harassment) and accounts for ~70% of red-sequence satellites at 10^9 h^-2 M_sun but drops to ~0% at 10^11 h^-2 M_sun."
tags: ["galaxy-evolution", "satellite-quenching", "galaxy-groups"]
aliases: ["2008MNRAS.387...79V", "0710.3164"]
bibcode: "2008MNRAS.387...79V"
arxiv: "0710.3164"
doi: "10.48550/arXiv.0710.3164"
year: 2008
first_author: "van den Bosch, Frank C."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:58:42Z }
resource: "https://ui.adsabs.harvard.edu/abs/2008MNRAS.387...79V"
sources:
  - id: "raw"
    resource: "../../raw/2008MNRAS.387...79V"
    title: "The importance of satellite quenching for the build-up of the red sequence of present-day galaxies"
    author: "human:van-den-bosch"
    last_modified: "2008-01-01T00:00:00Z"
---

# van den Bosch (2008): The importance of satellite quenching for the build-up of the red sequence of present-day galaxies

## Summary
This paper investigates which satellite-specific physical mechanisms drive the transformation of blue, star-forming disk galaxies into red, early-type galaxies on the present-day red sequence, and in what halo environments they operate.[^raw] Using the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR4 galaxy group catalogue of Yang et al. (2007), the authors split $344,348$ galaxies ($m_r < 17.77$, $0.01 \leq z \leq 0.20$) into central galaxies and satellite galaxies, adopting the statistical hypothesis that central galaxies of a given stellar mass are the progenitors of satellite galaxies of the same stellar mass.[^raw]

Comparing stellar-mass-matched central–satellite pairs shows that satellites are on average slightly redder and slightly more concentrated than centrals, with differences that are larger at lower stellar masses and vanish for $M_* \gtrsim 10^{11}\,h^{-2} M_\odot$.[^raw] When pairs are matched in both stellar mass and color, no average concentration difference remains, whereas pairs matched in stellar mass and concentration still exhibit significant color differences below $M_* \lesssim 10^{11}\,h^{-2} M_\odot$; moreover, these differences are completely independent of the satellite's host halo mass.[^raw]

Because mechanisms restricted to massive clusters—such as [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) or galaxy harassment—cannot explain a transformation efficiency that is independent of halo mass, the authors conclude that strangulation (gradual removal of the hot gas reservoir) is the dominant [Galaxy Quenching](../concepts/galaxy-quenching.md) mechanism for satellites.[^raw] By comparing the red and blue fractions of centrals and satellites, they further show that satellite quenching is crucial at low stellar masses ($\sim 70\%$ of red-sequence satellites at $M_* = 10^9\,h^{-2} M_\odot$) but becomes negligible at high masses ($M_* \sim 10^{11}\,h^{-2} M_\odot$), where most satellites were already quenched as centrals prior to accretion.[^raw]

## Key Claims & Measurements
- **Halo mass ratio of matched pairs:** Satellite galaxies reside in dark matter haloes that are on average roughly 20 times more massive ($\langle \Delta\log M_h \rangle = 1.29$) than central galaxies of the same stellar mass ($|\Delta\log M_*| \leq 0.01$), with virtually no pairs having $\Delta\log M_h < 0$.[^raw]
- **Color and concentration shifts:** Across stellar-mass-matched pairs in sample IIb, satellites are slightly redder on average, with a mean (median) color difference of $0.056$ ($0.040$) mag, and more skewed toward higher concentration $C = r_{90}/r_{50}$, though differences vanish at $M_* \gtrsim 10^{11}\,h^{-2} M_\odot$.[^raw]
- **Color vs. morphology decoupling:** Central–satellite pairs matched in both stellar mass and color show zero average concentration difference, while pairs matched in stellar mass and concentration show significant color differences for $M_* \lesssim 10^{11}\,h^{-2} M_\odot$.[^raw]
- **Halo-mass independence:** Average color and concentration differences of stellar-mass-matched central–satellite pairs are independent of the host halo mass $M_h$ of the satellite, ruling out cluster-only mechanisms like ram-pressure stripping and harassment as the dominant driver.[^raw]
- **Blue-to-red transition efficiency:** Roughly $40\%$ of blue galaxies transit to the red sequence after becoming satellites; as a fraction of all satellites, the transition fraction drops from $\sim 35\%$ at $M_* = 10^9\,h^{-2} M_\odot$ to $\sim 0\%$ at $M_* = 10^{11}\,h^{-2} M_\odot$.[^raw]
- **Origin of red-sequence satellites:** Roughly $70\%$ of present-day red-sequence satellites at $M_* = 10^9\,h^{-2} M_\odot$ were quenched as satellites (with $30\%$ already red at accretion), dropping to $\sim 35\%$ at $M_* = 10^{10}\,h^{-2} M_\odot$ ($\sim 65\%$ already red at accretion) and virtually $0\%$ at $M_* = 10^{11}\,h^{-2} M_\odot$.[^raw]
- **Predicted red-sequence spheroid fraction:** Assuming pre-accretion red galaxies are spheroids and satellite-quenched galaxies retain disks, the spheroid fraction $1 - f_{\rm tr|r}$ ranges from $\sim 1$ at $M_* \gtrsim 10^{11}\,h^{-2} M_\odot$ to $\sim 60\%$ at $M_* = 10^9\,h^{-2} M_\odot$.[^raw]
- **Systematic error bounds:** Ignoring satellite stellar mass loss (upper limit $50\%$) overestimates transition fractions by $\lesssim 10\%$, while a group-finder interloper fraction of $15 \pm 5\%$ underestimates $f_{\rm tr|s}$ by $\lesssim 10\%$.[^raw]

## Key Equations & Formalism
- **Petrosian concentration index:**
  $$C = \frac{r_{90}}{r_{50}}$$
  where $r_{90}$ and $r_{50}$ are the radii containing $90\%$ and $50\%$ of the Petrosian $r$-band flux, respectively ($C > 2.6$ indicates early-type morphology).[^raw]
- **Stellar-mass matching and halo-mass offset:**
  $$|\Delta\log M_*| \leq 0.01, \qquad \Delta\log M_h \equiv \log M_{h,\mathrm{sat}} - \log M_{h,\mathrm{cen}}$$
  where $M_*$ is stellar mass and $M_{h,\mathrm{sat}}$, $M_{h,\mathrm{cen}}$ are the host halo masses of the satellite and matched central galaxy.[^raw]
- **Predicted spheroid fraction of red-sequence satellites:**
  $$f_{\rm spheroid}(M_*) = 1 - f_{\rm tr|r}(M_*)$$
  where $f_{\rm tr|r}$ is the fraction of present-day red-sequence satellites that underwent satellite quenching after accretion.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_*$ | Galaxy stellar mass | $h^{-2} M_\odot$ |
| $M_h$ | Dark matter halo mass (group mass from stellar-mass ranking) | $h^{-1} M_\odot$ |
| $M_{h,\mathrm{cen}}, M_{h,\mathrm{sat}}$ | Host halo mass of central and satellite galaxies | $h^{-1} M_\odot$ |
| $\Delta\log M_h$ | Logarithmic halo mass difference $\log M_{h,\mathrm{sat}} - \log M_{h,\mathrm{cen}}$ | dex |
| $C$ | Galaxy concentration $r_{90}/r_{50}$ in Petrosian $r$-band | dimensionless |
| $(g-r)$ | Optical galaxy color $K$- and evolution-corrected to $z = 0.1$ | mag |
| $m_r$ | Extinction-corrected $r$-band apparent magnitude | mag |
| $\mathcal{C}_z$ | Spectroscopic redshift completeness | dimensionless |
| $f_{\rm tr|s}$ | Fraction of all satellites that transited from blue to red as satellites | dimensionless |
| $f_{\rm tr|r}$ | Fraction of red-sequence satellites quenched as satellites | dimensionless |
| $h$ | Dimensionless Hubble parameter $H_0 / (100\,\mathrm{km\,s^{-1}\,Mpc^{-1}})$ | dimensionless |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR4 Main Galaxy Sample ($m_r < 17.77$, $0.01 \leq z \leq 0.20$, $\mathcal{C}_z > 0.7$) via the NYU-VAGC and the Yang et al. (2007) halo-based group catalogue ($344,348$ galaxies in Sample IIa: $278,085$ in Sample IIb with assigned halo masses and $66,263$ in Sample IIc without assigned halo masses).[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary photometric and spectroscopic galaxy survey (DR4) underlying the group catalogue.[^raw]
- **NYU-VAGC** (`entities/nyu-vagc`, candidate) — New York University Value-Added Galaxy Catalogue providing $K$-corrected and evolution-corrected photometry ($z=0.1$) for the group finder.[^raw]

## Concepts Covered
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Central focus of the paper, comparing satellite-specific quenching (strangulation vs. ram-pressure stripping) to central quenching mechanisms.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Evaluated and ruled out as the dominant satellite quenching mechanism due to the halo-mass independence of color differences.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Investigated via concentration $C = r_{90}/r_{50}$ differences between matched centrals and satellites, showing color transforms more strongly than morphology.[^raw]

## Limitations & Caveats
- **Evolution of infalling centrals:** Comparing $z \sim 0.1$ satellites to $z \sim 0.1$ centrals neglects redshift evolution in the red fraction of central galaxies since the satellites were accreted, though evolution over $0.01 \leq z \leq 0.20$ is modest.[^raw]
- **Stellar mass non-conservation:** Satellites may experience star formation or tidal stellar mass loss after accretion; assuming a conservative upper limit of $50\%$ mass loss lowers low-mass transition fractions by $\sim 10\%$ and yields unphysical negative transition fractions at the high-mass end.[^raw]
- **Group-finder interlopers:** Mock redshift survey tests indicate an interloper fraction of $15 \pm 5\%$ (mostly blue low-mass centrals misassigned as satellites), which can underestimate $f_{\rm tr|s}$ by up to $10\%$.[^raw]
- **Truncated source text:** The middle sections of the provided LaTeX source (including the full derivation of $f_{\rm tr|s}$ and $f_{\rm tr|r}$ and details of Figures 5–10) were truncated in the input excerpt.[^raw]

## Key Figures
- `fig_vdB1.eps` — Normalized distributions of $(g-r)$ color, concentration $C$, and stellar mass $M_*$ for centrals and satellites in samples IIb and IIc.[^raw]
- `fig_vdB2.eps` — Density contours in concentration–color space for sample IIb centrals, sample IIb satellites, and sample IIc centrals.[^raw]
- `fig_vdB3.eps` — Distributions of halo mass, color, and concentration, along with pairwise differences ($\Delta\log M_h$, color difference, concentration difference), for stellar-mass-matched central–satellite pairs in sample IIb.[^raw]
- `fig_vdB4.eps` — Contour plots of satellite-minus-central color difference versus concentration difference across three stellar mass bins, with quadrant percentages.[^raw]
- `fig_vdB5.eps`, `fig_vdB6.eps`, `fig_vdB7.eps`, `fig_vdB8.eps`, `fig_vdB9.eps`, `fig_vdB10.eps` — Additional analysis figures present in the raw directory (captions omitted in the truncated source excerpt).[^raw]

[^raw]: van den Bosch, Frank C. (2008). "The importance of satellite quenching for the build-up of the red sequence of present-day galaxies." 2008MNRAS.387...79V.
