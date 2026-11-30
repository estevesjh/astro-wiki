---
type: Source
title: "Small- and large-scale galactic conformity in SDSS DR7"
description: "Tests 1-halo and 2-halo galactic conformity in SDSS DR7 using quenched fractions, the marked correlation function, and 100 mock catalogues, finding 1-halo conformity is spurious while detecting robust low-mass 2-halo conformity."
tags: ["galaxy-evolution", "galactic-conformity", "sdss"]
aliases: ["2018MNRAS.480.2031C", "1712.02797"]
bibcode: "2018MNRAS.480.2031C"
arxiv: "1712.02797"
doi: "10.48550/arXiv.1712.02797"
year: 2018
first_author: "Calderon, Victor F."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:14:23Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.480.2031C"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.480.2031C"
    title: "Small- and large-scale galactic conformity in SDSS DR7"
    author: "human:calderon"
    last_modified: "2018-01-01T00:00:00Z"
---

# Calderon (2018): Small- and large-scale galactic conformity in SDSS DR7

## Summary
This paper investigates both 1-halo (central-satellite) and 2-halo (central-central) galactic conformity at low redshift ($0.02 \le z \le 0.067$) using a volume-limited galaxy group catalogue constructed from the SDSS DR7 spectroscopic sample.[^raw] To improve upon previous conformity studies, the authors examine three distinct galaxy properties—$g - r$ colour, specific star formation rate ($\mathrm{sSFR}$), and Sérsic index—and introduce the marked correlation function ($\mathrm{MCF}$) alongside the traditional quenched fraction difference statistic.[^raw]

To quantify statistical significance and account for observational systematics, all SDSS measurements are compared against a suite of 100 mock galaxy catalogues produced by the LasDamas project that contain no built-in conformity, but share the same clustering, property distributions, group-finding algorithm, and mass-assignment errors as the real data.[^raw] In the 1-halo regime, strong quenched fraction signals appear at all group masses, but they are matched in amplitude by the conformity-free mocks, demonstrating that previously claimed 1-halo conformity signals are spurious artefacts of group mass errors and central/satellite mis-assignment.[^raw] After removing radial segregation, the 1-halo $\mathrm{MCF}$ likewise shows no conformity in any property.[^raw]

In the 2-halo regime, central-central quenched fraction differences show no significant conformity in $g - r$ colour or $\mathrm{sSFR}$, but reveal a significant signal in Sérsic index for low-mass groups ($\log M_{\mathrm{group}} < 12.4$).[^raw] Using the more sensitive $\mathrm{MCF}$ statistic, the authors detect a low-amplitude yet statistically significant ($\sim 3\sigma$) 2-halo conformity signal across all three properties in low-mass groups ($\log M_{\mathrm{group}} < 12$) on scales of $r_p \sim 0.6\text{--}4\ h^{-1}\mathrm{Mpc}$ (and out to $10\ h^{-1}\mathrm{Mpc}$ for colour and $\mathrm{sSFR}$, and to the largest probed scales for Sérsic index), representing a robust detection of 2-halo conformity.[^raw]

## Key Claims & Measurements
- **Volume-limited SDSS DR7 sample:** Galaxies brighter than $M_r = -19$ (cut back to apparent magnitude $m_r = -17.6$ and $k$-corrected to $z=0.1$) over $z_{\min} = 0.02$ to $z_{\max} = 0.067$ yield 90,893 galaxies ($n_{\mathrm{gal}} = 0.01503\ h^3\,\mathrm{Mpc}^{-3}$); removing 5.85\% without MPA-JHU $\mathrm{SFR}$ values leaves 85,578 galaxies.[^raw]
- **Spurious 1-halo quenched fraction conformity:** Quenched fraction differences between satellites of quenched and non-quenched centrals show strong 1-halo signals across all group masses (strongest in $g - r$, weaker in $\mathrm{sSFR}$, and significant only at low masses for Sérsic index), in agreement with Weinmann et al. (2006), but are equally strong in the 100 conformity-free mocks.[^raw]
- **1-halo radial segregation without conformity:** The 1-halo central-satellite $\mathrm{MCF}$ detects significant radial segregation for $g - r$ colour and $\mathrm{sSFR}$ at $r_p < 0.2\ h^{-1}\mathrm{Mpc}$ in massive groups ($\log M_{\mathrm{group}} > 13$), but not for Sérsic index; after renormalising galaxy properties to remove radial segregation, the 1-halo conformity signal vanishes in all three properties.[^raw]
- **2-halo quenched fraction conformity:** Central-central quenched fraction differences show no significant 2-halo signal for $g - r$ colour or $\mathrm{sSFR}$, but exhibit a highly significant, scale-independent signal for Sérsic index at $\log M_{\mathrm{group}} < 12.4$.[^raw]
- **2-halo $\mathrm{MCF}$ conformity detection:** In low-mass groups ($\log M_{\mathrm{group}} < 12$), the central-central $\mathrm{MCF}$ reveals significant conformity in all three properties: $g - r$ and $\mathrm{sSFR}$ peak at $r_p = 0.6\text{--}4\ h^{-1}\mathrm{Mpc}$ (with $\mathrm{sSFR}$ peaking below $\mathrm{MCF} = 1.007$ and $g - r$ at $\mathrm{MCF} \approx 1.02\text{--}1.03$) and hover at the $3\sigma$ level out to $r_p \sim 10\ h^{-1}\mathrm{Mpc}$, while Sérsic index maintains $\mathrm{MCF} = 1.02\text{--}1.03$ out to the largest probed scales with increasing significance.[^raw]
- **Mass-binning dependence of 2-halo $\mathrm{MCF}$:** In the $\log M_{\mathrm{group}} = 12.0\text{--}12.4$ mass bin, the 2-halo $\mathrm{MCF}$ signal nearly disappears for colour and $\mathrm{sSFR}$ while remaining significant for Sérsic index, and no 2-halo conformity signals are detected in higher group-mass bins.[^raw]

## Key Equations & Formalism
*(Note: Detailed mathematical definitions of the marked correlation function $\mathrm{MCF}$ and quenched fraction difference statistic appeared in the truncated methodology subsections; only explicit relations present in the provided text are listed below.)*

- **Specific star formation rate:**
  $$\mathrm{sSFR} = \frac{\mathrm{SFR}}{M_*}$$
  where $\mathrm{SFR}$ is the star formation rate and $M_*$ is the galaxy stellar mass from the MPA-JHU Value-Added Catalogue DR7.[^raw]
- **Volume-limited sample selection:**
  $$M_r < -19, \qquad 0.02 \le z \le 0.067$$
  where $M_r$ is the $r$-band absolute magnitude $k$-corrected to $z = 0.1$ and $z$ is the spectroscopic redshift, yielding $n_{\mathrm{gal}} = 0.01503\ h^3\,\mathrm{Mpc}^{-3}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Galaxy spectroscopic redshift | dimensionless ($0.02 \le z \le 0.067$) |
| $M_r$ | $r$-band absolute magnitude ($k$-corrected to $z=0.1$) | mag ($M_r < -19$) |
| $m_r$ | $r$-band apparent Petrosian magnitude | mag (complete to $m_r = -17.6$) |
| $n_{\mathrm{gal}}$ | Volume-limited galaxy number density | $h^3\,\mathrm{Mpc}^{-3}$ |
| $g - r$ | Optical broad-band colour | mag |
| $\mathrm{SFR}$ | Star formation rate | $M_\odot\,\mathrm{yr}^{-1}$ |
| $M_*$ | Galaxy stellar mass | $M_\odot$ |
| $\mathrm{sSFR}$ | Specific star formation rate ($\mathrm{SFR}/M_*$) | $\mathrm{yr}^{-1}$ |
| $M_{\mathrm{group}}$ | Assigned galaxy group halo mass | $M_\odot$ (binned in $\log M_{\mathrm{group}}$) |
| $r_p$ | Projected pair separation | $h^{-1}\,\mathrm{Mpc}$ |
| $\mathrm{MCF}$ | Marked correlation function | dimensionless |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS DR7 spectroscopic galaxy sample providing positions, redshifts, $g - r$ colours, and Sérsic indices.[^raw]
- [NYU Value-Added Galaxy Catalogue (NYU-VAGC)](../entities/nyu-vagc.md) — Source of the large-scale structure sample and $k$-corrected absolute magnitudes.[^raw]
- **MPA-JHU DR7 Value-Added Catalogue** (`entities/mpa-jhu-dr7`, candidate) — Source of stellar masses and star formation rates cross-matched via MJD, plate ID, and fibre ID.[^raw]
- **LasDamas Mock Catalogues** (`entities/lasdamas`, candidate) — Suite of 100 conformity-free mock galaxy catalogues used to model group-finding systematics and assess statistical significance.[^raw]
- [Astropy](../entities/astropy.md) — Core Python astronomy package used in the analysis pipeline.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary observational dataset (DR7, plus prior DR2/DR5/DR8 studies cited).[^raw]
- [Illustris](../entities/illustris.md) — Hydrodynamical simulation cited for prior 2-halo conformity predictions.[^raw]
- [Astropy](../entities/astropy.md) — Python analysis software cited in acknowledgements.[^raw]
- [NYU Value-Added Galaxy Catalogue (NYU-VAGC)](../entities/nyu-vagc.md) — Value-added SDSS LSS galaxy catalogue.[^raw]
- **MPA-JHU DR7 Value-Added Catalogue** (`entities/mpa-jhu-dr7`, candidate) — Value-added SDSS $\mathrm{SFR}$ and stellar mass catalogue.[^raw]
- **LasDamas Mock Catalogues** (`entities/lasdamas`, candidate) — Suite of 100 mock galaxy catalogues.[^raw]
- [PRIMUS Survey](../entities/primus.md) — Intermediate-redshift spectroscopic survey cited for prior conformity measurements at $0.2 < z < 1.0$.[^raw]
- **UKIDSS Ultra Deep Survey** (`entities/ukidss`, candidate) — High-redshift survey cited for conformity studies at $0.4 < z < 1.9$.[^raw]
- **ZFOURGE / CANDELS / UltraVISTA** (`entities/zfourge`, candidate) — Deep near-infrared surveys cited for conformity studies at $0.3 < z < 2.5$.[^raw]

## Concepts Covered
- **Galactic Conformity** (`concepts/galactic-conformity`, candidate) — Central topic: 1-halo and 2-halo correlations of galaxy properties at fixed halo mass.[^raw]
- **Marked Correlation Function** (`concepts/marked-correlation-function`, candidate) — Primary statistical probe ($\mathrm{MCF}$) introduced to detect weak conformity signals and radial segregation.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Probed via quenched fractions in $g - r$ colour, $\mathrm{sSFR}$, and Sérsic index.[^raw]
- [Halo Assembly Bias](../concepts/assembly-bias.md) — Physical mechanism linked to 2-halo galactic conformity via correlated halo assembly histories.[^raw]
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Modelling framework discussed in the context of prior clustering and halo-quenching conformity studies.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Highlighted in discussion of prior isolation-criteria and mock-catalogue conformity studies.[^raw]
- [Galaxy Bias](../concepts/galaxy-bias.md) — Discussed via secondary/assembly bias and environmental clustering of galaxies and haloes.[^raw]
- **Galaxy Group Finding** (`concepts/galaxy-group-finding`, candidate) — Friends-of-Friends group finder and mass assignment systematics tested via mocks.[^raw]

## Limitations & Caveats
- **Mock catalogue fidelity:** The conclusion that 1-halo conformity is spurious and 2-halo $\mathrm{MCF}$ signals are robust holds only to the extent that the 100 mock catalogues faithfully reproduce the real Universe's correlation between galaxy properties (such as $\mathrm{sSFR}$) and halo mass.[^raw]
- **Group-finding and mass-assignment errors:** Systematic errors in group mass estimation and central/satellite mis-assignment generate spurious 1-halo conformity signals in quenched fractions even when no conformity is built into the underlying galaxy-halo connection.[^raw]
- **Radial segregation in 1-halo $\mathrm{MCF}$:** Raw 1-halo $\mathrm{MCF}$ signals at $r_p < 0.2\ h^{-1}\mathrm{Mpc}$ in massive groups ($\log M_{\mathrm{group}} > 13$) reflect radial segregation of satellite $g - r$ colour and $\mathrm{sSFR}$ rather than conformity, vanishing once properties are renormalised.[^raw]
- **Unmodelled physical origin:** Detailed physical modelling of the detected low-mass 2-halo conformity signal—especially why the signal is strongest and scale-independent in Sérsic index—is left for future work.[^raw]

## Key Figures
- `Fig1_1_halo_fracs_data.pdf` — 1-halo quenched fraction measurements in the SDSS DR7 data.[^raw]
- `Fig2_1_halo_fracs_mocks.pdf` — Comparison of 1-halo quenched fraction measurements between SDSS DR7 and the 100 mock catalogues.[^raw]
- `Fig4_1_halo_mcf_mocks.pdf` — 1-halo marked correlation function ($\mathrm{MCF}$) measurements compared against the mock catalogues.[^raw]
- `Fig6_2_halo_fracs_mocks.pdf` — 2-halo central-central quenched fraction difference measurements compared against the mock catalogues.[^raw]
- `Fig8_2_halo_mcf_mocks.pdf` — 2-halo central-central marked correlation function ($\mathrm{MCF}$) measurements compared against the mock catalogues.[^raw]

[^raw]: Calderon, Victor F. (2018). "Small- and large-scale galactic conformity in SDSS DR7." 2018MNRAS.480.2031C.
