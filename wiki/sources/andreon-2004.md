---
type: Source
title: "Extending the Butcher-Oemler effect up to z~ 0.7"
description: "Measures the blue galaxy fraction in three optically selected clusters at z ~ 0.64-0.71 and demonstrates that aperture, colour-cut, selection, and error-definition effects undermine claims of a confirmed Butcher-Oemler effect."
tags: ["cluster-evolution", "butcher-oemler-effect", "galaxy-clusters"]
aliases: ["2004MNRAS.349..889A", "astro-ph/0310019"]
bibcode: "2004MNRAS.349..889A"
arxiv: "astro-ph/0310019"
doi: "10.48550/arXiv.astro-ph/0310019"
year: 2004
first_author: "Andreon, S."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:57:32Z }
resource: "https://ui.adsabs.harvard.edu/abs/2004MNRAS.349..889A"
sources:
  - id: "raw"
    resource: "../../raw/2004MNRAS.349..889A"
    title: "Extending the Butcher-Oemler effect up to z~ 0.7"
    author: "human:andreon"
    last_modified: "2004-01-01T00:00:00Z"
---

# Andreon (2004): Extending the Butcher-Oemler effect up to z~ 0.7

## Summary

This paper measures the fraction of blue galaxies, $f_b$, in three galaxy clusters at $z \sim 0.7$—`cl0048-2942` ($z = 0.64$), `cl2245-3954` ($z = 0.66$), and `cl2249-3958` ($z = 0.71$)—selected from the ESO Imaging Survey (EIS) cluster candidate list of Lobo et al. (2000) and spectroscopically confirmed with VLT FORS1/FORS2.[^raw] Deep $B, V, R, I$ imaging was obtained with EFOSC2 on the 3.6 m ESO telescope at La Silla, reaching $I$-band completeness magnitudes of $22.8\text{--}23.2\text{ mag}$ (corresponding to an evolved $M_V \sim -20.0$ to $-19.5\text{ mag}$), with background and foreground contamination subtracted statistically using the Hubble Deep Field South (HDF-S) as the primary control field and SA57 and the Deep Lens Survey F11-22 field as secondary control fields.[^raw]

Adopting the original Butcher & Oemler (1984; BO) definitions—counting galaxies brighter than an evolving $M_V = -20\text{ mag}$ limit within $R_{30}$ and bluer than the red sequence by rest-frame $\Delta(B-V) = 0.2\text{ mag}$ ($\Delta(m_R - m_I) = 0.26\text{ mag}$)—and standard BO error bars, two of the three clusters exhibit a low blue fraction for their redshifts while the third is compatible with the expected BO trend.[^raw] The paper also critically re-examines alternative definitions used in the literature, showing that fixed metric apertures suffer from colour segregation, non-standard colour cuts such as $\Delta(g-r) = 0.2$ probe different star-formation histories, and non-evolving reference colours confound passive stellar aging at high redshift with the BO effect.[^raw]

Finally, the author tests two major methodological biases: optical cluster selection bias and statistical error estimation.[^raw] Re-inserting background-subtracted realizations of the three clusters without their blue galaxies into the EIS catalogue reduces their recovery rates to $33\%\text{--}65\%$, demonstrating that optical selection preferentially picks blue-rich clusters by a factor of $\sim 2$.[^raw] When parent-population sampling variance is properly included via Gehrels (1986) Poisson-plus-binomial errors alongside over-Poissonian background-subtraction errors, a constant $f_b$ with redshift cannot be excluded, indicating that the BO effect remains unconfirmed beyond doubt.[^raw]

## Key Claims & Measurements

- **Cluster sample and spectroscopic confirmation:** Three EIS clusters were confirmed with VLT FORS1/FORS2 spectroscopy: `cl0048-2942` at $z = 0.64$ ($N_z = 22$ redshifts, $R_{30} = 0.8\text{ arcmin}$, $N_{\rm red} = 40$, $N_{\rm all} = 50$), `cl2245-3954` at $z = 0.66$ ($N_z = 7$, $R_{30} = 0.2\text{ arcmin}$, $N_{\rm red} = 15$, $N_{\rm all} = 25$), and `cl2249-3958` at $z = 0.71$ ($N_z = 11$, $R_{30} = 0.2\text{ arcmin}$, $N_{\rm red} = 30$, $N_{\rm all} \sim 40$).[^raw]
- **Photometric calibration and depth:** ESO 3.6 m EFOSC2 $B, V, R, I$ observations achieved residual zero-point variations of $0.02\text{ mag}$ in $V, R, I$ and $0.04\text{ mag}$ in $B$, with $I$-band completeness magnitudes of $23.0$, $22.8$, and $23.2\text{ mag}$ for the three pointings (measured in $4.5\text{ arcsec}$ apertures).[^raw]
- **Blue fractions under standard BO definition:** Using the standard BO error definition, two of the three $z \sim 0.7$ clusters have low blue fractions for their redshifts, whereas the third cluster is compatible with the expected BO value.[^raw]
- **Sensitivity to luminosity and colour cuts:** Varying the luminosity cut by $\le 1\text{ mag}$ does not critically alter $f_b$, whereas adopting $\Delta(g-r) = 0.2$ instead of the standard $\Delta(B-V) = 0.2$ reduces the measured $f_b$ of the three clusters by $0.1$.[^raw]
- **Optical selection bias quantification:** Removing blue galaxies and re-inserting 101 background-subtracted realizations 10 times each ($1010$ simulations per cluster) into the $m_I = 22$ EIS catalogue yields recovery rates of $33\%$ (`cl2245-3954`), $50\%$ (`cl2249-3958`), and $65\%$ (`cl0048-2942`), implying that clusters without a strong blue population are underrepresented by a factor of $2$.[^raw]
- **Revised error analysis and redshift trend:** Incorporating Gehrels (1986) Poisson+binomial errors (for drawing a cluster from a parent distribution) and over-Poissonian background-subtraction errors makes the error on `cl2245-3954` non-zero and yields error bars across the combined BO and $z \sim 0.7$ sample large enough that a constant $f_b(z)$ cannot be excluded.[^raw]

## Key Equations & Formalism

- **Observer-frame colour cut transformation:** Mapping the rest-frame BO threshold $\Delta(B-V) = 0.2\text{ mag}$ using the $z = 0$ E-to-Sbc colour difference of $0.34\text{ mag}$ from Coleman, Wu & Weedman (1980) templates and Frei & Gunn (1994) K-corrections:
  $$\Delta(m_R - m_I) = \frac{0.2}{0.34}\left[(m_R - m_I)_{\rm Sbc}(z) - (m_R - m_I)_{\rm E}(z)\right] = 0.26\text{ mag}$$
  where $(m_R - m_I)_{\rm E}$ and $(m_R - m_I)_{\rm Sbc}$ are the observer-frame colours of elliptical and Sbc templates at the cluster redshift.[^raw]

- **Optical-selection underrepresentation factor:** Ratio of the total number of simulated clusters to the sum of their recovery fractions when blue galaxies are removed from the EIS catalogue:
  $$f_{\rm under} = \frac{3}{0.33 + 0.50 + 0.65} = 2$$
  where $0.33$, $0.50$, and $0.65$ are the detection fractions for `cl2245-3954`, `cl2249-3958`, and `cl0048-2942`, respectively.[^raw]

- **Binomial standard deviation:** Corrected variance formula noted against literature typos for $N$ galaxies with blue-fraction probability $p$:
  $$\sigma(p) = \sqrt{\frac{p(1 - p)}{N}}$$
  where $p$ is the success probability (blue fraction) and $N = n_1 + n_2$ is the total number of red and blue cluster galaxies (combined with Poisson fluctuations on $N$ in the Gehrels 1986 prescription).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster redshift | dimensionless |
| $f_b$ | Fraction of blue cluster galaxies | dimensionless |
| $R_{30}$ | Radius encompassing $30\%$ of cluster galaxies | $\text{arcmin}$ |
| $r_{200}$ | Virial-like cluster radius ($\sim 0.8\text{ Mpc}$ at $z=0.7$) | $\text{Mpc}$ or $\text{arcmin}$ |
| $M_V$ | Absolute $V$-band magnitude ($H_0 = 50\text{ km s}^{-1}\text{ Mpc}^{-1}$) | $\text{mag}$ |
| $m_I$ | Apparent $I$-band magnitude | $\text{mag}$ |
| $m_R - m_I$ | Observer-frame $R - I$ colour | $\text{mag}$ |
| $\Delta(m_R - m_I)$ | Observer-frame colour offset from the red sequence | $\text{mag}$ |
| $\Delta(B - V)$ | Rest-frame $B - V$ colour offset from early-type galaxies | $\text{mag}$ |
| $C$ | Cluster concentration parameter | dimensionless |
| $N_z$ | Number of galaxies with consistent spectroscopic redshifts | dimensionless |
| $N_{\rm red}$ | Asymptotic number of red member galaxies ($m_I < 22.5$) | dimensionless |
| $N_{\rm all}$ | Asymptotic total number of member galaxies ($m_I < 22.5$) | dimensionless |
| $\sigma(p)$ | Standard deviation of binomial proportion $p$ over $N$ trials | dimensionless |

## Data, Mocks & Tools Used

- **ESO 3.6 m Telescope / EFOSC2** (`entities/eso-3-6m`, candidate) — $B, V, R, I$ imaging of `cl0048-2942`, `cl2245-3954`, and `cl2249-3958` with the Loral \#40 CCD.[^raw]
- **VLT / FORS1 & FORS2** (`entities/vlt`, candidate) — Spectroscopic follow-up yielding redshifts for cluster membership confirmation.[^raw]
- **ESO Imaging Survey (EIS)** (`entities/eis`, candidate) — Parent optical survey from which the three $z \sim 0.7$ cluster candidates were selected and into which red-only realizations were re-inserted.[^raw]
- **Hubble Deep Field South (HDF-S)** (`entities/hdf-s`, candidate) — Primary $0.5\text{ deg}^2$ control field observed with the Big Throughput Camera on the CTIO Blanco 4 m telescope.[^raw]
- **Deep Lens Survey (DLS)** (`entities/dls`, candidate) — Secondary $0.34\text{ deg}^2$ control field (F11-22) observed with the Mosaic camera on the KPNO 4 m telescope.[^raw]
- **Selected Area 57 (SA57)** (`entities/sa57`, candidate) — Secondary $0.18\text{ deg}^2$ $R$-band control field observed with the UH8k camera at CFHT.[^raw]
- [SExtractor](../entities/sextractor.md) — Source detection in double-image mode ($I$-band detection) and star/galaxy separation (`Class_Star`).[^raw]
- **IRAF** (`entities/iraf`, candidate) — Bias subtraction, flat-fielding, fringing correction, and image combination (`imcombine`).[^raw]
- **MIDAS** (`entities/midas`, candidate) — Cosmic-ray flagging (`FILTER/COSMIC`) and filter response curves for K-corrections.[^raw]

## Entities Mentioned

- **ESO 3.6 m Telescope** (`entities/eso-3-6m`, candidate) — Primary imaging facility for the three cluster fields.[^raw]
- **VLT** (`entities/vlt`, candidate) — Spectroscopic confirmation facility using FORS1 and FORS2.[^raw]
- **ESO Imaging Survey (EIS)** (`entities/eis`, candidate) — Optical parent survey for cluster selection and completeness simulations.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Referenced for morphological studies of `cl 0939+4713` and high-$z$ cluster galaxies.[^raw]
- **Hubble Deep Field South (HDF-S)** (`entities/hdf-s`, candidate) — Primary background control field.[^raw]
- **Deep Lens Survey (DLS)** (`entities/dls`, candidate) — Secondary background control field (F11-22).[^raw]
- [SExtractor](../entities/sextractor.md) — Photometric cataloguing and star/galaxy classification software.[^raw]
- **IRAF** (`entities/iraf`, candidate) — Optical image reduction and combination software.[^raw]
- **MIDAS** (`entities/midas`, candidate) — Cosmic-ray rejection and filter transmission environment.[^raw]

## Concepts Covered

- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Demonstrated via EIS re-insertion simulations showing that optical selection underrepresents red-only clusters by a factor of $2$.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Discussed via the Butcher-Oemler effect, blue-to-S0 morphological transformation, and star-formation history differences across colour cuts.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Referenced through radial colour segregation in clusters and spiral-to-S0 evolution.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Referenced via the $\sim 1\text{ mag}$ brightening of $M^*$ between $z = 0$ and $z \sim 0.7$ used to define the evolving $M_V = -20\text{ mag}$ cut.[^raw]

## Limitations & Caveats

- **Small sample size and compact cluster radii:** Only three clusters at $z \sim 0.64\text{--}0.71$ are studied, and their $R_{30}$ radii ($0.2\text{--}0.8\text{ arcmin}$) are much smaller than the majority of clusters in the original BO sample, suggesting they may represent the "tip of the iceberg" of optically detected systems.[^raw]
- **Contaminating outskirts in `cl2249-3958`:** The asymptotic total member count $N_{\rm all}$ could not be measured directly for `cl2249-3958` due to a contaminating population in its outskirts and had to be estimated assuming the global blue fraction of `cl0048-2942`.[^raw]
- **Incomplete error information for literature BO clusters:** When plotting revised error bars for the original BO sample, Gehrels (1986) errors were added in quadrature to the published BO errors due to lack of raw count details in the original paper.[^raw]
- **Optical selection bias in the sample itself:** Because the three clusters were optically selected in EIS, their measured blue fractions are biased high relative to an unbiased mass-selected or X-ray-selected cluster sample.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Andreon, S. (2004). "Extending the Butcher-Oemler effect up to z~ 0.7." 2004MNRAS.349..889A.
