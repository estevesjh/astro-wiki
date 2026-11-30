---
type: Source
title: "The RedMaPPer Galaxy Cluster Catalog From DES Science Verification Data"
description: "Presents updates to the redMaPPer cluster finder (v6.3) and applies it to 150 deg^2 of DES Science Verification data and SDSS DR8, delivering locally volume-limited catalogs with validated photo-z, richness-mass scatter, and centering performance."
tags: ["cluster-cosmology", "redmapper", "des-sv", "author-selection"]
author_selection: true
aliases: ["2016ApJS..224....1R", "1601.00621"]
bibcode: "2016ApJS..224....1R"
arxiv: "1601.00621"
doi: "10.3847/0067-0049/224/1/1"
year: 2016
first_author: "Rykoff, E. S."
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:15:09Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016ApJS..224....1R"
sources:
  - id: "raw"
    resource: "../../raw/2016ApJS..224....1R"
    title: "The RedMaPPer Galaxy Cluster Catalog From DES Science Verification Data"
    author: "human:rykoff"
    last_modified: "2016-01-01T00:00:00Z"
---

# Rykoff (2016): The RedMaPPer Galaxy Cluster Catalog From DES Science Verification Data

## Summary
This paper presents version 6.3 of the **red**-sequence **Ma**tched-filter **P**robabilistic **Per**colation (**redMaPPer**) photometric cluster-finding algorithm and its first application to Dark Energy Survey (DES) Science Verification (SV / SVA1) imaging, alongside an updated run on Sloan Digital Sky Survey (SDSS) Data Release 8 (DR8).[^raw] Relative to earlier public releases (v5.2 and v5.10), v6.3 incorporates $10\sigma$ local survey depth maps to model small-scale depth variations, internally generates Bruzual & Charlot (BC03) passive-evolution curves, improves initial red-galaxy selection for sparser spectroscopic calibration, introduces a position-dependent redshift reach, and updates random-point generation accordingly.[^raw]

In DES SVA1, redMaPPer is applied to a fiducial footprint of $148\,\mathrm{deg}^2$ ($125\,\mathrm{deg}^2$ in SPT-E plus Supernova fields, with $\sim 100\,\mathrm{deg}^2$ effective area for extended clusters after masking) using `SExtractor` `MAG_AUTO` photometry and `ngmix` star/galaxy separation.[^raw] The resulting DES SV catalog is locally volume-limited and contains $786$ clusters with richness $\lambda > 20$ over $0.2 < z < 0.9$, while the updated SDSS DR8 catalog spans $10,401\,\mathrm{deg}^2$ and contains $26,311$ clusters over $0.08 < z < 0.6$.[^raw] Multiwavelength cross-checks with South Pole Telescope (SPT) Sunyaev–Zeldovich (SZ) and *Chandra* and *XMM* (XCS) X-ray observations confirm tight richness–mass scatter and well-calibrated centering probabilities.[^raw]

## Key Claims & Measurements
- **DES SV cluster catalog:** Contains $786$ clusters with richness $\lambda > 20$ (roughly $M_{500c} \gtrsim 10^{14}\,h_{70}^{-1}\,M_\odot$) across $0.2 < z < 0.9$ in a locally volume-limited sample over $\sim 150\,\mathrm{deg}^2$ ($148\,\mathrm{deg}^2$ input footprint; $\sim 100\,\mathrm{deg}^2$ effective area).[^raw]
- **SDSS DR8 cluster catalog:** Contains $26,311$ clusters over $0.08 < z < 0.6$ across $10,401\,\mathrm{deg}^2$ of BOSS-masked imaging, with a sharply increasing richness threshold at $z \gtrsim 0.35$.[^raw]
- **Photometric redshift performance:** Cluster photo-z uncertainties are controlled at $\sigma_z/(1+z) \sim 0.01$ for $z \lesssim 0.7$ in DES SV (rising to $\sim 0.02$ at $z \sim 0.9$) and $\sigma_z/(1+z) \leq 0.01$ in SDSS DR8 except at the highest redshifts.[^raw]
- **DES SV spectroscopic calibration sample:** From $36,607$ photometric galaxies with spectroscopic redshifts in the input catalog, $\sim 2000$ are red cluster members and $\sim 1400$ are used to self-calibrate the red sequence.[^raw]
- **Richness–mass scatter:** Cluster richness correlates tightly with mass at $\approx 20\%$ scatter (referencing Saro et al. 2015 and further validated via X-ray $T_X$–$\lambda$ scaling).[^raw]
- **Central galaxy selection:** For $\sim 15$–$20\%$ of clusters, the highest-likelihood central galaxy (CG) selected by redMaPPer is not the brightest cluster member.[^raw]
- **Joint X-ray / SZ centering constraints:** Across $74$ matched clusters (21 SPT, 35 *Chandra*, 29 XCS, with $\langle P_{\rm cen} \rangle = 0.81$), the joint fit yields a well-centered fraction $\rho_0 = 0.78^{+0.11}_{-0.11}$ (consistent with the redMaPPer prediction of $0.82$ and compared to $\approx 86\%$ in SDSS) and a miscentered offset width $\sigma_1 = 0.31^{+0.09}_{-0.05}\,R/R_\lambda$ ($\chi^2/\mathrm{DOF} = 9.9/10$).[^raw]
- **Individual-sample centering fits:** SPT gives $\rho_0 = 0.80^{+0.15}_{-0.37}$, $\sigma_1 = 0.27^{+0.21}_{-0.08}\,R/R_\lambda$; *Chandra* gives $\rho_0 = 0.68^{+0.22}_{-0.18}$, $\sigma_1 = 0.27^{+0.12}_{-0.05}\,R/R_\lambda$; and XCS gives $\rho_0 = 0.85^{+0.07}_{-0.11}$, $\sigma_1 = 0.22^{+0.08}_{-0.04}\,R/R_\lambda$.[^raw]
- **Insensitivity to masking and star/galaxy separation:** Cluster photo-z and richness estimates are shown to be relatively insensitive to imperfect star/galaxy separation and small-scale star masks.[^raw]

## Key Equations & Formalism
- **Cluster richness estimator:**
  $$\lambda = \sum p_{\rm mem}\,\theta_L\,\theta_R$$
  where $p_{\rm mem}$ is the red-sequence membership probability of each galaxy and $\theta_L$, $\theta_R$ are luminosity- and radius-dependent soft-cut weights over galaxies brighter than $0.2\,L_*$.[^raw]
- **Richness-dependent cluster scale radius:**
  $$R_\lambda = 1.0 \left(\frac{\lambda}{100}\right)^{0.2}\,h^{-1}\,\mathrm{Mpc}$$
  chosen to minimize scatter in the mass–richness relation.[^raw]
- **Mask and depth completeness correction:**
  $$\frac{\lambda}{S} = \sum_{\mathrm{gals}} p_{\rm mem}$$
  where $S$ is the scale factor correcting for cluster members lost to geometric masks and local survey depth limits.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Cluster optical richness | dimensionless |
| $p_{\rm mem}$ | Red-sequence cluster membership probability | dimensionless |
| $\theta_L, \theta_R$ | Luminosity and radial soft-cut weights | dimensionless |
| $R_\lambda$ | Richness-dependent cluster scale radius | $h^{-1}\,\mathrm{Mpc}$ ($h=1.0$) |
| $S$ | Mask and survey-depth completeness scale factor | dimensionless |
| $f_{\rm mask}$ | Geometric masked fraction of effective cluster area | dimensionless |
| $z_\lambda$ | Cluster red-sequence photometric redshift | dimensionless |
| $\sigma_z / (1+z)$ | Normalized photometric redshift scatter | dimensionless |
| $P_{\rm cen}$ | Central galaxy likelihood probability | dimensionless |
| $\rho_0$ | Fraction of well-centered clusters | dimensionless |
| $\sigma_1$ | Miscentered positional offset kernel width | $R / R_\lambda$ |
| $C_{\rm int}$ | Intrinsic red-sequence color covariance matrix | $\mathrm{mag}^2$ |
| $M_{500c}$ | Cluster mass within $500\rho_c$ overdensity | $h_{70}^{-1}\,M_\odot$ ($h=0.7$) |
| $z_{\rm lim}$ | $10\sigma$ `MAG_AUTO` $z$-band limiting magnitude | AB mag (SLR-corrected) |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) — SVA1 Gold photometric catalog ($griz$, excluding $Y$-band) over $148\,\mathrm{deg}^2$ ($125\,\mathrm{deg}^2$ SPT-E + SN fields, plus expanded SPT-W/COSMOS tests).[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 $ugriz$ photometric catalog ($10,401\,\mathrm{deg}^2$) and DR10 spectroscopy.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Updated to v6.3 for cluster detection, photo-z estimation, richness measurement, and centering.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — 21 matched SZ clusters used for centering and scaling-relation validation.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — 35 matched X-ray clusters used for centering and $T_X$–$\lambda$ checks.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — 29 matched XCS X-ray clusters used for centering and X-ray scaling validation.[^raw]
- [DECam](../entities/decam.md) — Dark Energy Camera on the 4-m Blanco Telescope at CTIO used for DES imaging.[^raw]
- [SExtractor](../entities/sextractor.md) — Object detection and `MAG_AUTO` coadd photometry in DESDM.[^raw]
- [ngmix](../entities/ngmix.md) — Multi-band, multi-epoch image fitting used for fiducial DES star/galaxy separation.[^raw]
- [2MASS](../entities/2mass.md) — Bright star catalog ($J < 13$) used for geometric masking in SVA1 Gold.[^raw]
- [OzDES](../entities/ozdes.md), [GAMA](../entities/gama.md), [BOSS](../entities/boss.md) — Spectroscopic redshift surveys and mask definitions used for calibration and footprint cuts.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Primary survey for the new SVA1 cluster catalog.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Benchmark survey for the updated DR8 cluster catalog and baseline centering/photo-z comparisons.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Core algorithm updated to v6.3 and validated in this work.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZ cluster sample overlapping SPT-E used for centering and mass–richness checks.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray cluster follow-up sample used for centering validation.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — XCS X-ray cluster sample used for centering validation.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Mentioned as an upcoming photometric survey benefiting from cluster cosmology.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Mentioned in cluster cosmology context and SDSS cluster verification.[^raw]
- [redMaGiC](../entities/redmagic.md) — Companion red-sequence galaxy catalog sharing the DES SVA1 footprint.[^raw]

## Concepts Covered
- [Optical richness estimator (lambda)](../concepts/cluster-richness.md) — Defines $\lambda$, $R_\lambda$, soft luminosity/radial weights, and completeness scale factor $S$.[^raw]
- [Cluster miscentering offset P(R_mis) and f_cen](../concepts/miscentering.md) — Quantifies $P_{\rm cen}$ and fits the two-component positional offset model ($\rho_0$, $\sigma_1$) against SPT, *Chandra*, and XCS.[^raw]
- [Mass-observable / richness-mass scaling relation P(lambda|M,z)](../concepts/mass-richness-relation.md) — Validates $\approx 20\%$ richness–mass scatter and X-ray $T_X$–$\lambda$ scaling.[^raw]
- [Cluster finder percolation / masking and blending](../concepts/percolation.md) — Evaluates geometric mask fraction $f_{\rm mask}$, small-scale star masks, and depth-map corrections.[^raw]
- [Joint optical + SZ / X-ray mass calibration](../concepts/multiwavelength-calibration.md) — Cross-matches DES SV redMaPPer clusters with SPT, *Chandra*, and XCS.[^raw]
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Motivates volume-limited cluster catalogs and controlled selection functions for dark energy constraints.[^raw]

## Limitations & Caveats
- DES SVA1 uses coadd `SExtractor` `MAG_AUTO` magnitudes rather than multi-epoch fitting photometry, adding color noise that widens the observed red sequence and slightly degrades photo-z precision.[^raw]
- DES $Y$-band imaging is excluded due to uncertain calibration and minimal redshift lever-arm over $0.2 < z < 0.9$.[^raw]
- Mask boundaries and holes reduce the $148\,\mathrm{deg}^2$ input footprint to $\sim 100\,\mathrm{deg}^2$ effective area for extended cluster sources.[^raw]
- In the X-ray centering fits, a fixed $10''$ positional error is assumed, which does not fully capture systematic centroid uncertainties in clusters with complex morphologies.[^raw]
- Current X-ray and SZ overlap samples in DES SV ($74$ combined clusters) provide only modest statistical precision on the miscentering parameters.[^raw]

## Key Figures
- `f1.pdf` — Map of $10\sigma$ limiting magnitude ($z_{\rm auto}$, SLR-corrected) across $\sim 125\,\mathrm{deg}^2$ of the SVA1 SPT-E footprint, illustrating small-scale depth variations from exposure counts, chip gaps, and observing conditions.[^raw]
- `f2.pdf`–`f10.pdf` — Additional analysis figures from the paper (including the $T_X$–$\lambda$ scaling relation with $\pm 1\sigma$ best-fit band and $2\sigma_{\rm int}$ intrinsic scatter constraints).[^raw]
- `f11.pdf` — Histogram of positional offsets in units of $R/R_\lambda$ for the combined XCS (magenta), *Chandra* (blue), and SPT (cyan) matched samples alongside the binned best-fit offset model ($\langle R_\lambda \rangle = 0.85\,h^{-1}\,\mathrm{Mpc}$).[^raw]
- `f12.pdf` — $1\sigma$ and $2\sigma$ posterior contours for $(\rho_0, \sigma_1)$ from the joint positional offset fit across XCS, *Chandra*, and SPT, consistent with $\langle P_{\rm cen} \rangle = 0.82$.[^raw]

[^raw]: Rykoff, E. S. (2016). "The RedMaPPer Galaxy Cluster Catalog From DES Science Verification Data." 2016ApJS..224....1R.
