---
type: Source
title: "MACS: A Quest for the Most Massive Galaxy Clusters in the Universe"
description: "Design, X-ray selection function, and preliminary status of the MAssive Cluster Survey (MACS), compiling a statistically complete sample of X-ray luminous galaxy clusters at z > 0.3 from the ROSAT All-Sky Survey."
tags: ["cluster-cosmology", "xray-surveys", "galaxy-clusters"]
aliases: ["2001ApJ...553..668E", "astro-ph/0009101"]
bibcode: "2001ApJ...553..668E"
arxiv: "astro-ph/0009101"
doi: "10.48550/arXiv.astro-ph/0009101"
year: 2001
first_author: "Ebeling, H."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:49:44Z }
resource: "https://ui.adsabs.harvard.edu/abs/2001ApJ...553..668E"
sources:
  - id: "raw"
    resource: "../../raw/2001ApJ...553..668E"
    title: "MACS: A Quest for the Most Massive Galaxy Clusters in the Universe"
    author: "human:ebeling"
    last_modified: "2001-01-01T00:00:00Z"
---

# Ebeling (2001): MACS: A Quest for the Most Massive Galaxy Clusters in the Universe

## Summary
The MAssive Cluster Survey (MACS) is designed to compile a statistically complete sample of the most X-ray luminous—and therefore most massive—galaxy clusters at $z > 0.3$, bridging the gap between well-studied local systems ($z \lesssim 0.3$) and the small, often conflicting samples from serendipitous high-redshift X-ray surveys.[^raw] By targeting the rarest, fastest-evolving tail of the cluster mass function, MACS aims to provide strong constraints on cosmological parameters such as $\Omega_0$ and $\sigma_8$ as well as on the astrophysics of cluster evolution, mergers, and intracluster gas.[^raw]

Starting from the 18,811 sources in the ROSAT Bright Source Catalogue (RASS-BSC) from the ROSAT All-Sky Survey (RASS), MACS applies geometric sky cuts ($22,735\text{ deg}^2$ observable from Mauna Kea), an X-ray hardness-ratio cut, a detect-cell flux limit of $f_{\rm X} \ge 1 \times 10^{-12}\text{ erg cm}^{-2}\text{ s}^{-1}$ (0.1–2.4 keV), and a completeness threshold of 17 net photons, deliberately avoiding any X-ray extent criterion.[^raw] Optical follow-up combines catalogue cross-correlations, APM colours, Digitized Sky Survey inspection, CCD imaging, and spectroscopy with the University of Hawaii 2.2m and Keck 10m telescopes.[^raw]

As of December 2000, MACS has identified over 850 clusters across all redshifts (787 with spectroscopic redshifts) and confirmed 101 clusters at $0.3 \le z \le 0.6$, more than two-thirds of which are new discoveries.[^raw] This preliminary sample is already 15 times larger than the EMSS in the same redshift and X-ray luminosity regime.[^raw]

## Key Claims & Measurements
- **Survey footprint and candidate selection:** Within $|b| \ge 20^\circ$ and $-40^\circ \le \delta\,(\mathrm{J2000}) \le 80^\circ$ ($22,735\text{ deg}^2$), 11,112 RASS-BSC sources are reduced to 6,750 by the hardness-ratio cut, 5,654 by $f_{\rm X} \ge 1 \times 10^{-12}\text{ erg cm}^{-2}\text{ s}^{-1}$ (0.1–2.4 keV), and 5,504 by the 17 net photon limit.[^raw]
- **Completeness and sky coverage:** Although the RASS-BSC lists sources down to 15 counts and $0.05\text{ ct s}^{-1}$, power-law fitting of source counts establishes 17 net photons as the completeness limit; the bright subsample ($f_{\rm X} \ge 2 \times 10^{-12}\text{ erg cm}^{-2}\text{ s}^{-1}$) is complete over 93% of the $22,735\text{ deg}^2$ area, dropping to 59% when including the faint extension ($f_{\rm X} = 1\text{--}2 \times 10^{-12}\text{ erg cm}^{-2}\text{ s}^{-1}$).[^raw]
- **Limiting cluster luminosities:** Assuming a 5 arcmin default extraction radius (used for $>97\%$ of clusters at $z > 0.3$) and core radius $r_{\rm c} = 250\text{ kpc}$, minimal total cluster luminosities (0.1–2.4 keV) are $4.7 \times 10^{44}\text{ erg s}^{-1}$ (faint) and $9.5 \times 10^{44}\text{ erg s}^{-1}$ (bright) at $z > 0.3$, and $8.1 \times 10^{44}\text{ erg s}^{-1}$ and $16.3 \times 10^{44}\text{ erg s}^{-1}$ at $z > 0.4$.[^raw]
- **Model predictions:** Folding the local BCS X-ray luminosity function through the MACS selection function out to $z = 1$ under a no-evolution assumption predicts $\sim 300$ clusters at $z > 0.3$ and $\sim 10$ clusters at $z > 0.7$ (whereas strong negative evolution could reduce the total to $\sim 100$).[^raw]
- **Preliminary sample (December 2000):** Follow-up of 349 CCD-imaged candidates yielded 131 newly measured redshifts, >850 clusters overall (787 spectroscopic), and 101 spectroscopically confirmed clusters at $0.3 \le z \le 0.6$ (only 29 previously known), with 37 additional imaging-confirmed $z_{\rm est} > 0.2$ candidates awaiting spectroscopy.[^raw]
- **Comparison with EMSS:** Only 6 EMSS clusters reach comparable luminosities at $z > 0.3$ (4 rediscovered by MACS: MS2137.3$-$2353, MS1358.4+6245, MS0451.6$-$0305, MS0015.9+1609; 2 just below the MACS flux limit: MS0353.6$-$3642, MS1008.1$-$1224), making the preliminary MACS sample $>15$ times larger than EMSS in this $L_{\rm X}\text{--}z$ regime.[^raw]
- **Failure of RASS-BSC extent selection:** 34% of MACS clusters at $z > 0.3$ are classified as X-ray point sources by the RASS-BSC algorithm, and imposing a 35 arcsec extent threshold would reduce sample completeness to 44%.[^raw]

## Key Equations & Formalism
- **X-ray hardness ratio definition:**
  $$\mathrm{HR} = \frac{h - s}{h + s}$$
  where $s$ and $h$ are the ROSAT PSPC count rates in the soft (PHA channels 11 to 41) and hard (PHA channels 52 to 201) bands, respectively.[^raw]
- **Minimum hardness-ratio selection threshold:**
  $$\mathrm{HR}_{\min} = \max \left[ -0.2, -0.55 + \log \left( \frac{n_{\rm H}}{10^{20}\;{\rm cm}^{-2}} \right) \right]$$
  with the additional upper bound $\mathrm{HR}_{\min} < 0.7$, where $n_{\rm H}$ is the Galactic neutral hydrogen column density in the cluster direction.[^raw]
- **Beta-model X-ray surface brightness profile:**
  $$I \propto \left(1 + \frac{r^2}{r_{\rm c}^2}\right)^{-3\beta + 0.5}$$
  adopted with $\beta = 2/3$ and core radius $r_{\rm c} = 250\text{ kpc}$ (convolved with the RASS PSF) to convert circular-aperture detect fluxes to total cluster fluxes.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster redshift | dimensionless |
| $L_{\rm X}$ | Cluster X-ray luminosity (0.1–2.4 keV unless noted) | $\text{erg s}^{-1}$ |
| $f_{\rm X}$ | Detect-cell X-ray flux in 0.1–2.4 keV band | $\text{erg cm}^{-2}\text{ s}^{-1}$ |
| $kT$ | Intracluster gas temperature | $\text{keV}$ |
| $\mathrm{HR}$ | ROSAT PSPC X-ray hardness ratio $(h-s)/(h+s)$ | dimensionless |
| $\mathrm{HR}_{\min}$ | Minimum hardness-ratio selection threshold | dimensionless |
| $n_{\rm H}$ | Galactic neutral hydrogen column density | $\text{cm}^{-2}$ |
| $r_{\rm c}$ | Cluster X-ray surface-brightness core radius | $\text{kpc}$ (fiducial $250\text{ kpc}$) |
| $\beta$ | Beta-model surface-brightness slope parameter | dimensionless (fiducial $2/3$) |
| $\Omega_0$ | Present-day normalized matter density | dimensionless |
| $\sigma_8$ | Amplitude of matter density fluctuations | dimensionless |
| $h$ | Dimensionless Hubble parameter $H_0 / 50$ | $H_0 / (50\text{ km s}^{-1}\text{ Mpc}^{-1})$, fiducial $0.5$ |

## Data, Mocks & Tools Used
- [ROSAT](../entities/rosat.md) / [RASS](../entities/rass.md) — ROSAT All-Sky Survey PSPC data and exposure maps (median exposure 360 s in the MACS footprint).[^raw]
- **RASS Bright Source Catalogue (RASS-BSC)** (`entities/rass-bsc`, candidate) — Parent catalog of 18,811 X-ray sources down to $0.05\text{ ct s}^{-1}$.[^raw]
- [XSPEC](../entities/xspec.md) — Spectral modeling using a Raymond-Smith plasma ($Z = 0.3$, $kT = 8\text{ keV}$) with Galactic absorption to convert count rates to fluxes.[^raw]
- [APM](../entities/apm.md) & **Digitized Sky Survey (DSS)** (`entities/dss`, candidate) — Optical colors and photographic imaging for candidate screening.[^raw]
- **University of Hawaii 2.2m** (`entities/uh-2.2m`, candidate) & [Keck 10m](../entities/keck.md) — Optical CCD imaging and spectroscopic follow-up observations.[^raw]

## Entities Mentioned
- [MAssive Cluster Survey (MACS)](../entities/macs.md) — Primary X-ray cluster survey introduced and analyzed in this paper.[^raw]
- [ROSAT](../entities/rosat.md) / [RASS](../entities/rass.md) — X-ray observatory and all-sky survey underlying MACS, BCS, and REFLEX.[^raw]
- [REFLEX](../entities/reflex.md) — Contiguous RASS-based southern cluster survey compared in selection-function coverage.[^raw]
- **EMSS** (`entities/emss`, candidate) — Einstein Medium Sensitivity Survey, serving as the primary $z > 0.3$ comparison sample.[^raw]
- [BCS / BCS-E](../entities/bcs.md) — ROSAT Brightest Cluster Sample ($z < 0.3$), providing the local XLF and hardness-ratio calibration.[^raw]
- **RDCS**, **WARPS**, **SHARC-S**, **Bright SHARC**, **CfA 160 deg$^2$**, **NEP**, **RASS-BS** — Earlier serendipitous and contiguous X-ray cluster surveys compared in Fig. 1.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Constraining $\Omega_0$ and $\sigma_8$ from the abundance and evolution of the most massive clusters.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Theoretical Press-Schechter motivation for rapid evolution at the high-mass tail.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — X-ray selection noted as essentially unaffected by line-of-sight projection compared to optical selection.[^raw]
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Highlighted as a redshift-independent probe for which massive MACS clusters are prime targets.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Synergies between X-ray selection, gravitational lensing, and SZ observations for cluster mass and gas studies.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — RASS PSF ($\sim 45\text{ arcsec}$ FWHM) making $z > 0.3$ clusters nearly point-like and requiring PSF convolution for flux corrections.[^raw]
- **X-ray Selection Function** (`concepts/xray-selection-function`, candidate) — Effective survey solid angle as a function of X-ray flux and count-rate completeness.[^raw]
- **Beta Model** (`concepts/beta-model`, candidate) — Surface-brightness profile used to extrapolate detect-cell fluxes to total cluster fluxes.[^raw]

## Limitations & Caveats
- **Core-radius uncertainty:** Because individual cluster core radii $r_{\rm c}$ are unknown in RASS data, varying $r_{\rm c}$ between 200 and 300 kpc is the second-largest source of uncertainty in total fluxes and luminosities (after photon Poisson noise).[^raw]
- **Point-source approximation in RASS-BSC:** The RASS-BSC detection algorithm is optimized for point sources and assigns spurious or zero extent to 34% of $z > 0.3$ MACS clusters, making extent-based selection unusable.[^raw]
- **XLF extrapolation uncertainty:** No-evolution predictions (~300 clusters) carry substantial uncertainty from errors in the local BCS Schechter XLF parameterization and assumed core radius.[^raw]
- **Cosmology and spectral assumptions:** Fluxes and luminosities assume $h = H_0/(50\text{ km s}^{-1}\text{ Mpc}^{-1}) = q_0 = 0.5$ and a fixed $kT = 8\text{ keV}$, $Z = 0.3$ Raymond-Smith spectrum (though the selection function is insensitive to $kT \in [6, 10]\text{ keV}$).[^raw]

## Key Figures
- `fig1.eps` — Selection functions (solid angle vs. flux limit) of major X-ray cluster surveys of the past decade compared with MACS.[^raw]
- `fig2.eps` — Histogram of net detected counts for RASS-BSC sources with 200–300 s exposure, establishing the 17-photon completeness limit.[^raw]
- `fig3.eps` — Aitoff projection of the RASS exposure map showing the MACS survey boundaries and excluded Galactic plane ($|b| < 20^\circ$).[^raw]
- `fig4.eps` — MACS count-rate selection function for the 17-photon completeness limit, showing truncation at $0.05\text{ ct s}^{-1}$.[^raw]
- `fig5.eps` — MACS X-ray flux selection function (0.1–2.4 keV) for $kT = 6, 8, 10\text{ keV}$, marking the bright and faint subsample limits.[^raw]
- `fig6.eps` — Flux correction factors converting detect flux to total cluster flux vs. redshift for extraction radii of 5–15 arcmin and $r_{\rm c} = 200\text{--}300\text{ kpc}$.[^raw]
- `fig7.eps` — Figure from the cluster identification section (caption not present in provided text excerpt).[^raw]
- `fig8.eps` — Predicted cumulative number of MACS clusters above redshift $z$ under the no-evolution BCS XLF model.[^raw]
- `fig9.eps` — Redshift distribution of 787 spectroscopically confirmed MACS clusters, highlighting the 101 systems at $z > 0.3$.[^raw]
- `fig10.eps` — X-ray luminosity vs. redshift distribution comparing the 101 preliminary MACS clusters ($z > 0.3$) against BCS ($z < 0.3$) and 23 EMSS clusters ($0.3 < z < 0.6$).[^raw]
- `fig11.eps` — Cumulative RASS-BSC extent distribution of the 101 preliminary MACS clusters, showing only 44% completeness above a 35 arcsec extent threshold.[^raw]

[^raw]: Ebeling, H. (2001). "MACS: A Quest for the Most Massive Galaxy Clusters in the Universe." 2001ApJ...553..668E.
