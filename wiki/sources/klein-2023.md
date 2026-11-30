---
type: Source
title: "RASS-MCMF: a full-sky X-ray selected galaxy cluster catalogue"
description: "Presents the RASS-MCMF catalog of 8,465 X-ray selected galaxy clusters (90% purity) over 25,000 deg^2 by applying MCMF optical/IR confirmation to 2RXS using DESI Legacy Survey DR10 and WISE."
tags: ["cluster-cosmology", "xray-clusters", "catalog"]
aliases: ["2023MNRAS.526.3757K", "2305.20066"]
bibcode: "2023MNRAS.526.3757K"
arxiv: "2305.20066"
doi: "10.48550/arXiv.2305.20066"
year: 2023
first_author: "Klein, Matthias"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:13:47Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023MNRAS.526.3757K"
sources:
  - id: "raw"
    resource: "../../raw/2023MNRAS.526.3757K"
    title: "RASS-MCMF: a full-sky X-ray selected galaxy cluster catalogue"
    author: "human:klein"
    last_modified: "2023-01-01T00:00:00Z"
---

# Klein (2023): RASS-MCMF: a full-sky X-ray selected galaxy cluster catalogue

## Summary
Klein (2023) presents the RASS-MCMF galaxy cluster catalog, comprising 8,465 X-ray selected clusters across $\sim 25,000\text{ deg}^2$ of the extragalactic sky ($|b| > 17^\circ$).[^raw] Constructed by applying the Multi-Component Matched Filter ([MCMF](../entities/mcmf.md)) optical/IR confirmation algorithm to the second [ROSAT](../entities/rosat.md) All-Sky Survey source catalog (**2RXS**, `entities/2rxs`, candidate) using [DESI](../entities/desi.md) Legacy Survey DR10 ($grz$ and $gi$) and [WISE](../entities/wise.md) ($w1$, $w2$) photometry, the catalog achieves 90% purity and represents the largest intracluster medium (ICM)-selected cluster sample to date.[^raw]

By using optical richness $\lambda$ to reject random superpositions with AGN, stars, or X-ray noise fluctuations—which together make up $87\pm2\%$ of the 2RXS source list—RASS-MCMF recovers $\sim 80\%$ of the estimated $\sim 11,000$ X-ray clusters in the extragalactic 2RXS footprint.[^raw] The catalog spans from galaxy groups ($M_X < 10^{14}\,M_\odot$ out to $z \sim 0.15$) to the most massive clusters, peaks in redshift at $z \sim 0.1$, extends to $z \sim 1$, and provides higher cluster counts per redshift interval ($dN/dz$) than any other ICM-selected sample out to $z \sim 0.4$.[^raw]

Cross-matches against [Planck](../entities/planck.md) PSZ2, [MCXC](../entities/mcxc.md), [ACT](../entities/act.md)-DR5, **CODEX** (`entities/codex`, candidate), **MARD-Y3** (`entities/mard-y3`, candidate), and [eROSITA](../entities/erosita.md) eFEDS confirm the 90% purity and redshift accuracy ($\sigma_{\Delta z/(1+z)} = 0.0048 \pm 0.0001$).[^raw] A cosmological forecast using realistic RASS-MCMF mock catalogs combined with [DES](../entities/des.md) weak-lensing observable–mass priors predicts $1\sigma$ constraints of $0.026$ on $\Omega_\mathrm{m}$, $0.033$ on $\sigma_8$, and $0.15$ on $w$.[^raw]

## Key Claims & Measurements
- **Main catalog and pure subsamples:** The main RASS-MCMF catalog contains 8,465 clusters at 90% purity (10% contamination) over $25,000\text{ deg}^2$; two higher-purity subsamples contain 6,924 clusters at 95% purity (5% contamination) and 5,516 clusters at 99% purity (1% contamination).[^raw]
- **Completeness and non-cluster fraction:** Non-cluster sources account for $87\pm2\%$ of the extragalactic 2RXS catalog (135,000 total sources with $\mathrm{EXI\_ML} \ge 6.5$, $\sim 30\%$ spurious), leaving $\sim 11,000$ true X-ray clusters in the footprint, of which RASS-MCMF recovers $\sim 80\%$.[^raw]
- **Redshift distribution and accuracy:** The sample peaks at $z \sim 0.1$, extends to $z \sim 1$, and exceeds all other ICM-selected catalogs in $dN/dz$ out to $z \sim 0.4$ (above which ACT-DR5 dominates).[^raw] Spectroscopic redshifts are included for $\sim 53\%$ of the sample ($\sim 93\%$ in [SDSS](../entities/sdss.md) [BOSS](../entities/boss.md) regions), and MCMF photometric redshifts achieve $\sigma_{\Delta z/(1+z)} = 0.0048 \pm 0.0001$.[^raw]
- **Multi-band footprint and richness calibration:** MCMF is run in $grz$-mode ($g-r$, $r-z$, $z-w1$, $w1-w2$) over most of the footprint and $gi$-mode ($g-i$, $i-w1$, $w1-w2$) over $\sim 1,700\text{ deg}^2$ lacking $z$-band data; expanding the red-sequence luminosity range to $m^*-3 < m < m^*+2$ (0.75 mag fainter than prior runs) increases $\lambda$ by $\sim 1.5\times$.[^raw]
- **Cross-catalog validation:** Cross-matching yields 800–1,000 matches each with Planck PSZ2, MCXC, and ACT-DR5 ($\sim 2,000$ total); $>70\%$ of 2,815 clean CODEX clusters match 2RXS, with $\sim 85\%$ of those in RASS-MCMF; eROSITA eFEDS confirms 90% purity.[^raw]
- **Cosmological forecast (RASS-MCMF$\times$DES):** Using mocks with X-ray exposure/background variations, $\mathrm{EXI\_ML}$ selection, MCMF cleaning, and DES weak-lensing priors from MARD-Y3 and [SPT-SZ](../entities/spt-sz.md)/SPT, the forecast $1\sigma$ uncertainties are $\sigma(\Omega_\mathrm{m}) = 0.026$, $\sigma(\sigma_8) = 0.033$, and $\sigma(w) = 0.15$.[^raw]

## Key Equations & Formalism
- **MCMF color-magnitude weight** (using normalized Gaussians $G$ for observed colors $c_{i,j}$ relative to predicted red-sequence colors $\langle c(f,z)\rangle_j$ at reference magnitude $f$ and redshift $z$):
  $$w_i(z)=\frac{\prod\limits_{j=1}^{N}{G\left(c_{i,j}-\left<c(f,z)\right>_j,\sigma_{c_{i,j}}(f,z)\right)}}{N(\sigma_{c_{i,1}}(f,z),\sigma_{c_{i,2}}(f,z),\sigma_{c_{i,3}}(f,z))}$$
  where $\sigma_{c_{i,j}}(f,z)=\sqrt{\sigma^2_\mathrm{mcor}(f,z) + \sigma^2_\mathrm{meas,i}}$ combines intrinsic red-sequence scatter $\sigma_\mathrm{mcor}$ and measurement error $\sigma_\mathrm{meas,i}$.[^raw]
- **X-ray luminosity–mass scaling relation** (used to estimate the $r_{500}$ aperture from 2RXS count rate and redshift):
  $$L_{500,0.5-2.0 \mathrm{~keV}} = A_\mathrm{X}\left( \frac{M_{500}}{M_\mathrm{piv}} \right)^{B_\mathrm{X}} \left(\frac{E(z)}{E(z_\mathrm{piv})}\right)^2 \left( \frac{1+z}{1+z_\mathrm{piv}} \right)^{\gamma_\mathrm{X}}$$
  with $A_\mathrm{X} = 4.15\times 10^{44}\text{ erg s}^{-1}$, $B_\mathrm{X} = 1.91$, $\gamma_\mathrm{X} = 0.252$, $z_\mathrm{piv} = 0.45$, and $M_\mathrm{piv} = 6.35\times 10^{14}\,M_\odot$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Cluster optical richness from excess red-sequence galaxies within $r_{500}$ | dimensionless |
| $f_\mathrm{cont}$ | Estimated contamination probability of a candidate counterpart | dimensionless |
| $w_i(z)$ | Color-magnitude red-sequence weight for galaxy $i$ at redshift $z$ | dimensionless |
| $L_{500,0.5-2.0\mathrm{~keV}}$ | Soft-band X-ray luminosity within $r_{500}$ | $\text{erg s}^{-1}$ |
| $M_{500}$ / $M_X$ | Halo mass within overdensity radius $r_{500}$ | $M_\odot$ |
| $m^*$ | Characteristic red-sequence galaxy apparent magnitude | mag |
| $\mathrm{EXI\_ML}$ | 2RXS X-ray source existence likelihood | dimensionless |
| $\sigma_{\Delta z/(1+z)}$ | Characteristic photometric redshift uncertainty | dimensionless |
| $\Omega_\mathrm{m}$ | Present-day matter density parameter | dimensionless |
| $\sigma_8$ | Present-day RMS linear matter fluctuation amplitude on $8\,h^{-1}\text{Mpc}$ scales | dimensionless |
| $w$ | Dark energy equation-of-state parameter | dimensionless |
| $h$ | Dimensionless Hubble parameter ($H_0 = 100\,h\text{ km s}^{-1}\text{ Mpc}^{-1}$) | dimensionless |

## Data, Mocks & Tools Used
- [ROSAT](../entities/rosat.md) / [RASS](../entities/rass.md) (**2RXS**, `entities/2rxs`, candidate) — X-ray source positions, count rates, exposure maps, and existence likelihoods ($\mathrm{EXI\_ML} \ge 6.5$).[^raw]
- [DESI](../entities/desi.md) Legacy Imaging Surveys DR10 ([DECaLS](../entities/decals.md), [DECam](../entities/decam.md), [DES](../entities/des.md), **BASS**, **MzLS**, **BLISS**, **DeROSITAS**) and [WISE](../entities/wise.md) / **NEOWISE** — $grz$, $gi$, and $w1, w2$ optical/mid-IR photometry for red-sequence counterpart confirmation.[^raw]
- [MCMF](../entities/mcmf.md) — Multi-Component Matched Filter algorithm for redshift estimation, richness measurement, and contamination rejection.[^raw]
- [SDSS](../entities/sdss.md) [BOSS](../entities/boss.md) — Public spectroscopic redshifts for validation and photo-$z$ calibration.[^raw]
- **APEC** (`entities/apec`, candidate) — Plasma model ($0.4\text{ solar}$ metallicity, $5\text{ keV}$ temperature) used for X-ray count-rate-to-luminosity conversion.[^raw]
- **RASS-MCMF mock catalogs** — Survey mocks incorporating X-ray exposure, background variations, $\mathrm{EXI\_ML}$ selection, MCMF cleaning, and DES weak-lensing priors for cosmological forecasting.[^raw]

## Entities Mentioned
- [ROSAT](../entities/rosat.md) — X-ray satellite that conducted RASS (1990–1991).[^raw]
- [RASS](../entities/rass.md) — ROSAT All-Sky Survey underlying the 2RXS catalog.[^raw]
- [MCMF](../entities/mcmf.md) — Cluster confirmation and contamination-rejection algorithm.[^raw]
- [DESI](../entities/desi.md) — Legacy Imaging Surveys DR10 optical/IR imaging program.[^raw]
- [DECaLS](../entities/decals.md) — DECam Legacy Survey component of Legacy Survey DR10.[^raw]
- [DECam](../entities/decam.md) — Dark Energy Camera used for southern Legacy Survey DR10 imaging.[^raw]
- [DES](../entities/des.md) — Dark Energy Survey imaging included in DR10 and source of weak-lensing mass priors.[^raw]
- [WISE](../entities/wise.md) — Mid-IR $w1$ ($3.4\,\mu\text{m}$) and $w2$ ($4.6\,\mu\text{m}$) photometry extending redshift reach.[^raw]
- [eROSITA](../entities/erosita.md) — X-ray mission whose eFEDS catalog was used to verify RASS-MCMF 90% purity.[^raw]
- [Planck](../entities/planck.md) — CMB and PSZ2 SZE cluster catalog used for cross-matching and cosmological comparison.[^raw]
- [ACT](../entities/act.md) — Atacama Cosmology Telescope (ACT-DR5) SZE cluster catalog used for cross-matching.[^raw]
- [MCXC](../entities/mcxc.md) — Meta-Catalog of X-ray Detected Clusters used for cross-matching.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — South Pole Telescope cluster survey used for cosmological comparison and weak-lensing priors.[^raw]
- [SPTpol](../entities/sptpol.md) — SPTpol 500d SZE survey referenced for ongoing MCMF+DES analyses.[^raw]
- [SDSS](../entities/sdss.md) and [BOSS](../entities/boss.md) — Spectroscopic survey providing $\sim 93\%$ redshift completeness in overlap regions.[^raw]
- [KiDS](../entities/kids.md) and [HSC](../entities/hsc.md) — Deep multi-band optical/weak-lensing surveys discussed in context.[^raw]
- [HST](../entities/hst.md) and [Spitzer](../entities/spitzer.md) — Space telescopes referenced for high-redshift cluster passive-fraction studies.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological parameter constraints from cluster abundance and weak-lensing mass calibration.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Red-sequence optical richness $\lambda$ measured within $r_{500}$ and $m^*-3$ to $m^*+2$.[^raw]
- [Mass–Richness Relation](../concepts/mass-richness-relation.md) — Observable–mass scaling relations calibrated with DES weak lensing for forecasts.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Mapping the halo observable function (HOF) to the underlying HMF.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Projected NFW radial filter used in MCMF richness estimation.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Combining X-ray ICM selection with optical/IR confirmation and weak-lensing mass calibration.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Multi-band optical+WISE red-sequence photo-$z$ estimation ($\sigma_{\Delta z/(1+z)} = 0.0048 \pm 0.0001$).[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight "contrast" challenge for optical selection vs. random X-ray/optical superpositions.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — $w$CDM forecast constraint ($\sigma(w) = 0.15$).[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Comparison with DES $3\times 2$-point weak-lensing constraints.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Passive galaxy populations in ICM-selected clusters and groups.[^raw]

## Limitations & Caveats
- The main 8,465-cluster catalog retains an estimated 10% contamination from residual non-cluster sources (reducible to 5% or 1% at the cost of sample size).[^raw]
- Poor ROSAT angular resolution ($\sim 4\text{ arcmin}$) and low signal-to-noise in 2RXS prevent clean cluster selection from X-ray data alone without optical/IR confirmation.[^raw]
- High Galactic neutral hydrogen column density ($N_H > 10^{21}\text{ cm}^{-2}$) and high stellar density regions near the Galactic plane ($|b| \lesssim 17^\circ$) are excluded from the cluster search.[^raw]
- Legacy Survey North (BASS/MzLS) uses different instruments than DECam and requires color/magnitude calibration and independent initial processing before merging.[^raw]
- Cosmological constraints presented are forecasts based on mock catalogs and external DES weak-lensing priors rather than a direct weak-lensing measurement on the full RASS-MCMF catalog.[^raw]

## Key Figures
- `2RXS_optfoot_2.png` — DESI Legacy Survey DR10 $grz$ and $gi$ extragalactic footprints (top) and 2RXS exposure map with masked high-$N_H$/high stellar density regions (bottom).[^raw]
- `2RXS_givsgriz_lambda.pdf` — Comparison of MCMF richness $\lambda$ measured in $gi,w1,w2$ mode versus $grz,w1,w2$ mode.[^raw]
- `2RXS_givsgriz_z.pdf` — Comparison of MCMF photometric redshifts $z$ measured in $gi,w1,w2$ mode versus $grz,w1,w2$ mode.[^raw]
- `MARDELS_forecast_comparison_lcdm_oms8.pdf` — Forecast $1\sigma$ and $2\sigma$ contours in $\Omega_\mathrm{m}$–$\sigma_8$ ($\Lambda$CDM) for RASS-MCMF compared to eFEDS, SPT-SZ, WtG, DES 3$\times$2pt, and Planck.[^raw]
- `MARDELS_forecast_comparison_wcdm_omw.pdf` — Forecast $1\sigma$ and $2\sigma$ contours in $\Omega_\mathrm{m}$–$w$ ($w$CDM) for RASS-MCMF compared to eFEDS, SPT-SZ, DES 3$\times$2pt, and Planck.[^raw]

[^raw]: Klein, Matthias (2023). "RASS-MCMF: a full-sky X-ray selected galaxy cluster catalogue." 2023MNRAS.526.3757K.
