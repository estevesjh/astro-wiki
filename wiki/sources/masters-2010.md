---
type: Source
title: "Galaxy Zoo: passive red spirals"
description: "Identifies a face-on, disk-dominated sample of 294 passive red spiral galaxies from Galaxy Zoo and SDSS to constrain how star formation ceases without destroying spiral morphology."
tags: ["galaxy-evolution", "galaxy-quenching", "galaxy-zoo"]
aliases: ["2010MNRAS.405..783M", "0910.4113"]
bibcode: "2010MNRAS.405..783M"
arxiv: "0910.4113"
doi: "10.1111/j.1365-2966.2010.16503.x"
year: 2010
first_author: "Masters, Karen L."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:53:53Z }
resource: "https://ui.adsabs.harvard.edu/abs/2010MNRAS.405..783M"
sources:
  - id: "raw"
    resource: "../../raw/2010MNRAS.405..783M"
    title: "Galaxy Zoo: passive red spirals"
    author: "human:masters"
    last_modified: "2010-01-01T00:00:00Z"
---

# Masters (2010): Galaxy Zoo: passive red spirals

## Summary
This paper investigates the physical properties, stellar populations, environments, active galactic nuclei (AGN) activity, and bar fractions of red (passive) spiral galaxies identified visually by over 160,000 volunteers in the **Galaxy Zoo (GZ1)** (`entities/galaxy-zoo`, candidate) project using [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) imaging and spectroscopy.[^raw] To isolate genuinely passive disk systems rather than dust-reddened edge-on spirals or bulge-dominated early-type galaxies, the authors construct a volume-limited sample ($0.03 < z < 0.085$, $M_r < -20.17$) of 5,433 face-on ($\log(a/b) < 0.2$), disk-dominated ($f_{\rm DeV} \le 0.5$) spirals with visible spiral arms ($p_{\rm CW} > 0.8$ or $p_{\rm ACW} > 0.8$).[^raw]

Of these 5,433 spirals, 294 ($\sim 6\%$) lie on the red sequence and are classified as red spirals, while the remaining 5,139 serve as a blue/normal spiral comparison sample.[^raw] Red spirals are preferentially massive, reside in intermediate local density environments, host significantly higher fractions of optical bars and LINER-like emission, and show older stellar populations with lower recent star formation at fixed stellar mass without excess dust reddening.[^raw] The authors conclude that red spirals are unlikely to be explained by a single mechanism; instead, they likely represent old spirals that have exhausted their gas reserves (potentially aided by strangulation/starvation in massive halos and bar instabilities redistributing disk gas), and their high bar fraction argues against disky red spirals being the direct progenitors of S0 galaxies.[^raw]

## Key Claims & Measurements
- **Red spiral fraction:** Out of 5,433 face-on, disk-dominated spirals with visible arms in the volume-limited GZ1 sample ($0.03 < z < 0.085$, $M_r < -20.17$), 294 ($\sim 6\%$) are classified as red spirals.[^raw]
- **Stellar mass dependence:** Red spirals represent an insignificant fraction of spirals at $M_\star < 10^{10}\,M_\odot$ but comprise a significant fraction of the spiral population at high stellar masses, demonstrating that massive galaxies are red regardless of morphology.[^raw]
- **Dust vs. stellar age:** At fixed stellar mass, face-on red spirals do not exhibit higher dust reddening (measured via the Balmer decrement, with a median of $0.3 \pm 0.3\text{ mag}$ in face-on GZ1 spirals) than blue spirals, confirming that their red colours reflect older stellar populations rather than dust attenuation.[^raw]
- **Gradual star formation cessation:** Red spirals have lower (but non-zero) ongoing and recent star formation than blue spirals even at fixed mass, yet show no post-starburst signatures within the last Gyr; combined with the persistence of spiral arms, this indicates a gradual cessation of star formation over a few Gyr.[^raw]
- **Environment:** Red spirals are preferentially found at intermediate local galaxy densities (typical $\Sigma$ values span $0.05\text{ Mpc}^{-2}$ in voids to $20\text{ Mpc}^{-2}$ in clusters) and are more likely to have close neighbours, though red spirals in all environments show suppressed star formation relative to blue spirals.[^raw]
- **AGN / LINER excess:** Red spirals are roughly four times more likely than normal spirals to host optically identified Seyfert/LINER/composite emission—a difference that persists at fixed stellar mass and after accounting for low-luminosity lines hidden by star formation—with LINERs comprising $82 \pm 12\%$ of Seyfert/LINERs in red spirals versus $57 \pm 7\%$ in blue spirals.[^raw]
- **Bar fraction:** Red spirals exhibit an optical bar fraction of $70 \pm 5\%$ compared to $27 \pm 5\%$ in blue spirals, indicating a strong correlation between bar instabilities and the cessation of star formation.[^raw]

## Key Equations & Formalism
- **Early-type red sequence locus:**
  $$(g-r) = 0.73 - 0.02\,(M_r + 20)$$
  fitted to GZ1 early-type galaxies ($p_{\rm el} \ge 0.8$) with scatter $\sigma = 0.1\text{ mag}$.[^raw]
- **Red spiral colour threshold (blue edge of the red sequence):**
  $$(g-r) = 0.63 - 0.02\,(M_r + 20)$$
  where galaxies redder than this magnitude-dependent boundary are classified as red spirals.[^raw]
- **Local galaxy surface density estimator:**
  $$\Sigma_N = \frac{N}{\pi d_N^2}$$
  where $d_N$ is the projected distance to the $N$th nearest galaxy with $M_r < -20$ within $cz \pm 1000\text{ km s}^{-1}$, averaged over $N = 4$ and $N = 5$ to obtain $\Sigma$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $p_{\rm spiral}$ | GZ1 redshift-bias-corrected spiral likelihood | dimensionless |
| $p_{\rm CW},\,p_{\rm ACW}$ | GZ1 likelihoods for clockwise / anti-clockwise spiral arms | dimensionless |
| $p_{\rm el}$ | GZ1 early-type galaxy likelihood | dimensionless |
| $M_r$ | $r$-band Petrosian absolute magnitude | mag ($\Omega_m=0.3, \Omega_\Lambda=0.7, H_0=70\text{ km s}^{-1}\text{ Mpc}^{-1}$) |
| $(g-r)$ | Optical $g-r$ model colour | mag |
| $\log(a/b)$ | Logarithm of $r$-band isophotal axial ratio (inclination proxy) | dimensionless |
| $f_{\rm DeV}$ | Fraction of best-fit light profile from de Vaucouleurs fit (`fracdeV`) | dimensionless |
| $B/T$ | Bulge-to-total light ratio | dimensionless |
| $M_\star$ | Galaxy stellar mass from $(u-r)$ and $r$-band luminosity | $M_\odot$ |
| $\Sigma_N$ | Projected local galaxy surface density to $N$th nearest neighbour | $\text{Mpc}^{-2}$ |
| $d_N$ | Projected distance to $N$th nearest galaxy ($M_r < -20$, $cz \pm 1000\text{ km s}^{-1}$) | Mpc |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR6 photometry (model colours, Petrosian magnitudes, $r$-band axial ratios, `fracdeV`) and DR7 $3''$ fibre spectra with MPA-Garching emission/absorption measurements.[^raw]
- **Galaxy Zoo (GZ1)** (`entities/galaxy-zoo`, candidate) — Clean visual morphology catalogue providing $p_{\rm spiral}$, $p_{\rm CW}$, $p_{\rm ACW}$, and $p_{\rm el}$ for SDSS DR6 galaxies.[^raw]
- **Millennium Galaxy Catalogue (MGC)** (`entities/millennium-galaxy-catalogue`, candidate) — Used via prior calibration to relate `fracdeV` $\le 0.5$ to $B/T < 0.25$ ($\sim$Sb–Sc types).[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary imaging and spectroscopic dataset.[^raw]
- **Galaxy Zoo (GZ1)** (`entities/galaxy-zoo`, candidate) — Citizen-science morphological classification catalogue.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Prior high-redshift and cluster passive-spiral imaging studies.[^raw]
- [GALEX](../entities/galex.md) — Prior UV star-formation history studies of passive spirals.[^raw]
- [Spitzer](../entities/spitzer.md) — Prior $24\,\mu\text{m}$ infrared observations of dusty/passive late-type galaxies.[^raw]
- [COSMOS](../entities/cosmos.md) — Prior redshift-evolution studies of red-sequence disk galaxies.[^raw]
- [XMM Cluster Survey (XCS)](../entities/xcs.md) — Checked for X-ray overlap (220 blue and 6 red spirals in footprint; 1 blue spiral detected).[^raw]
- [ROSAT All-Sky Survey (RASS)](../entities/rass.md) — Discussed as having too high a flux limit for detecting these objects.[^raw]
- **STAGES** (`entities/stages`, candidate) — Prior cluster study of dusty red and optically passive late-types.[^raw]
- **ALFALFA** (`entities/alfalfa`, candidate) — Proposed blind HI survey to test residual neutral hydrogen content.[^raw]
- **NVSS** (`entities/nvss`, candidate) — Proposed radio continuum survey to test for radio-loud AGN.[^raw]
- **VESPA** (`entities/vespa`, candidate) — Proposed spectral modelling tool for time-resolved star formation histories.[^raw]

## Concepts Covered
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Gradual cessation of star formation in disk-dominated galaxies without morphological disruption.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Decoupling of colour and morphology in red spirals across intermediate density environments.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Discussed as a cluster-core gas-removal mechanism contrasted with gentler outer-halo processes.[^raw]
- **Strangulation / Starvation** (`concepts/strangulation`, candidate) — Gradual exhaustion of disk gas after stripping of the outer hot halo reservoir.[^raw]
- **Galaxy Harassment** (`concepts/galaxy-harassment`, candidate) — Heating of disk gas via repeated gentle tidal interactions and minor mergers.[^raw]
- **Active Galactic Nuclei (AGN) & LINERs** (`concepts/active-galactic-nuclei`, candidate) — Elevated Seyfert/LINER fraction in red spirals compared to blue spirals.[^raw]
- **Galactic Bars** (`concepts/galactic-bars`, candidate) — Strong correlation between optical bar instabilities ($70 \pm 5\%$) and red spiral classification.[^raw]

## Limitations & Caveats
- Stellar masses are estimated from an empirical fit to $(u-r)$ colour and $r$-band luminosity, which neglects variations in star formation history at fixed colour and luminosity.[^raw]
- Limiting to $\log(a/b) < 0.2$ reduces but does not eliminate central dust reddening (median Balmer decrement $0.3 \pm 0.3\text{ mag}$ in face-on GZ1 spirals).[^raw]
- Because `fracdeV` and $B/T$ are light-weighted, applying the same $f_{\rm DeV} \le 0.5$ cut imposes a slightly lower upper limit on bulge mass fraction for red spirals than for blue spirals.[^raw]
- SDSS $3''$ fibre spectra probe only the central regions of each galaxy rather than the outer disk.[^raw]
- The GZ1 clean spiral sample retains an estimated $\sim 3\%$ contamination from S0 galaxies.[^raw]

## Key Figures
- `fig12.eps` — Extracted figure file present in the raw archive.[^raw]
- `fig13.eps` — Extracted figure file present in the raw archive.[^raw]

[^raw]: Masters, Karen L. (2010). "Galaxy Zoo: passive red spirals." 2010MNRAS.405..783M.
