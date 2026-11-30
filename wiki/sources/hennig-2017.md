---
type: Source
title: "Galaxy populations in massive galaxy clusters to z = 1.1: colour distribution, concentration, halo occupation number and red sequence fraction"
description: "Joint SPT-SZ and DES-SV analysis of 74 SZE-selected massive galaxy clusters up to z = 1.1, measuring galaxy radial concentrations, halo occupation numbers, red-sequence color widths, and red-fraction evolution."
tags: ["cluster-galaxy-evolution", "spt-sz", "des-sv"]
aliases: ["2017MNRAS.467.4015H", "1604.00988"]
bibcode: "2017MNRAS.467.4015H"
arxiv: "1604.00988"
doi: "10.48550/arXiv.1604.00988"
year: 2017
first_author: "Hennig, C."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:05:03Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017MNRAS.467.4015H"
sources:
  - id: "raw"
    resource: "../../raw/2017MNRAS.467.4015H"
    title: "Galaxy populations in massive galaxy clusters to z = 1.1: colour distribution, concentration, halo occupation number and red sequence fraction"
    author: "human:hennig"
    last_modified: "2017-01-01T00:00:00Z"
---

# Hennig (2017): Galaxy populations in massive galaxy clusters to z = 1.1: colour distribution, concentration, halo occupation number and red sequence fraction

## Summary
This paper investigates the galaxy populations in 74 Sunyaev-Zel'dovich Effect (SZE) selected galaxy clusters from the [SPT-SZ](../entities/spt-sz.md) 2500 deg$^2$ survey that overlap with [DES](../entities/des.md) Science Verification (DES-SV) multi-band optical imaging.[^raw] The cluster sample spans redshifts up to $z \sim 1.1$ and masses $4 \times 10^{14} M_{\odot} \le M_{200} \le 3 \times 10^{15} M_{\odot}$, enabling a homogeneous study of cluster galaxy properties over $\sim 10\text{ Gyr}$ of cosmic evolution without selection biases tied to the galaxy population itself.[^raw]

Using [DECam](../entities/decam.md) $griz$ coadd photometry calibrated against [SDSS](../entities/sdss.md) and [2MASS](../entities/2mass.md) stellar loci and completeness-tested against [COSMOS](../entities/cosmos.md), the authors analyze cluster galaxies down to $\sim m_* + 2$ using the photometric band containing the $4000\text{ \AA}$ break and its redward neighbor.[^raw] They separate the galaxy population into the red sequence (RS), blue non-RS, and full populations to measure the radial density profile concentration, halo occupation number $N_{200}$, RS intrinsic color scatter, and RS fraction as functions of cluster mass and redshift.[^raw]

They find that the spatial distribution of cluster galaxies is well described by an [NFW Profile](../concepts/nfw-profile.md) out to $4R_{200}$, with the RS population significantly more concentrated than the blue population and no statistically significant redshift or mass trends in concentration.[^raw] Meanwhile, $N_{200}$ exhibits a mass trend indicating fewer galaxies per unit total mass in the most massive clusters, while the RS fraction declines with redshift from $\sim 80\%$ at $z = 0.1$ to $\sim 55\%$ at $z = 1$, favoring a $2$ to $3\text{ Gyr}$ transformation timescale for infalling field galaxies to join the RS.[^raw]

## Key Claims & Measurements
- **Sample definition:** 74 [SPT-SZ](../entities/spt-sz.md) clusters with detection significance $\xi > 4.5$, redshifts up to $z \sim 1.1$, and masses $4 \times 10^{14} M_{\odot} \le M_{200} \le 3 \times 10^{15} M_{\odot}$ imaged in DES-SV $griz$ bands.[^raw]
- **Red sequence intrinsic color width:** The intrinsic rest-frame $g-r$ color width of the RS population is $\sim 0.03$ out to $z \sim 0.85$, with a preference for an increase to $\sim 0.07$ at $z = 1$, while RS prominence declines beyond $z \sim 0.6$.[^raw]
- **NFW radial concentrations:** Out to $4R_{200}$, the galaxy radial profiles follow an NFW profile with concentrations $c_{\mathrm{g}} = 3.59^{+0.20}_{-0.18}$ (full population), $c_{\mathrm{g}} = 5.37^{+0.27}_{-0.24}$ (RS population), and $c_{\mathrm{g}} = 1.38^{+0.21}_{-0.19}$ (blue non-RS population), with $\sim 40\%$ to $55\%$ cluster-to-cluster variation and no statistically significant redshift or mass trends.[^raw]
- **Halo occupation number ($N_{200}$):** $N_{200}$ within $R_{200}$ shows a mass trend indicating fewer galaxies per unit total mass in the most massive clusters, no statistically significant redshift trend for the full population, and a characteristic cluster-to-cluster intrinsic scatter of $31\%$ to $37\%$ at fixed mass and redshift (beyond Poisson and measurement noise).[^raw]
- **Red sequence fraction & quenching timescale:** The RS fraction within $R_{200}$ is $(68 \pm 3)\%$ at $z = 0.46$, varies from $\sim 55\%$ at $z = 1$ to $\sim 80\%$ at $z = 0.1$, has an intrinsic cluster-to-cluster variation of $\sim 14\%$, and favors an infall-to-RS transformation timescale of $2$ to $3\text{ Gyr}$.[^raw]
- **DES-SV photometric quality & completeness:** Single-epoch photometric repeatability has median bright-end scatter of $7.6$, $7.6$, $7.7$, and $8.3\text{ mmag}$ in $griz$, with stellar locus orthogonal scatter of $17$, $32$, and $57\text{ mmag}$ ($r-i$ vs. $i-z$, $g-r$ vs. $r-i$, and $g-r$ vs. $r-J$) and mean $50\%$ completeness limits of $24.2$, $23.9$, $23.3$, and $22.8\text{ mag}$ in $griz$ (RMS $0.05$, $0.05$, $0.05$, $0.04$).[^raw]

## Key Equations & Formalism
- **Critical density at cluster redshift:**
  $$\rho_{\mathrm{c}}(z) = \frac{3H^2(z)}{8\pi G}$$
  where $H(z)$ is the Hubble parameter and $G$ is the gravitational constant; cluster masses $M_{200,c}$ are defined within a virial sphere of radius $R_{200}$ enclosing a mean matter density of $200\,\rho_{\mathrm{c}}(z)$, adopting a flat $\Lambda$CDM cosmology with $\Omega_{\mathrm{m}} = 0.292$ and $H_0 = 68.6\text{ km s}^{-1}\text{ Mpc}^{-1}$.[^raw]
- *(Note: Explicit radial profile, color-magnitude, and richness fitting equations from the middle sections of the paper were not present in the truncated raw text excerpt.)*[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200}$ / $M_{200,c}$ | Cluster mass within sphere of mean density $200\,\rho_{\mathrm{c}}(z)$ | $M_\odot$ (or $10^{14}\,M_\odot$) |
| $R_{200}$ | Virial radius enclosing $M_{200,c}$ | physical/comoving radius |
| $\rho_{\mathrm{c}}(z)$ | Critical density of the Universe at redshift $z$ | $3H^2(z)/(8\pi G)$ |
| $z$ | Cluster redshift | dimensionless |
| $\xi$ | SPT-SZ detection signal-to-noise ratio | dimensionless ($\xi > 4.5$) |
| $c_{\mathrm{g}}$ | NFW concentration of the cluster galaxy radial profile | dimensionless |
| $c_{\mathrm{g,RS}}$ | NFW concentration of the red sequence galaxy population | dimensionless |
| $c_{\mathrm{g,nRS}}$ | NFW concentration of the blue non-RS galaxy population | dimensionless |
| $N_{200}$ | Number of cluster galaxies within $R_{200}$ (full population) | dimensionless |
| $N_{200,\mathrm{RS}}$ | Number of red sequence galaxies within $R_{200}$ | dimensionless |
| $N_{200,\mathrm{nRS}}$ | Number of blue non-RS galaxies within $R_{200}$ | dimensionless |
| $m_*$ | Characteristic galaxy apparent magnitude | mag |

## Data, Mocks & Tools Used
- [SPT-SZ](../entities/spt-sz.md) — 2500 deg$^2$ mm-wave survey providing the 74 SZE-selected galaxy clusters ($\xi > 4.5$).[^raw]
- [DES](../entities/des.md) / [DECam](../entities/decam.md) — DES-SV $griz$ optical imaging acquired between November 2012 and February 2013.[^raw]
- [SExtractor](../entities/sextractor.md) — Model-fitting photometry (`mag_auto`, `mag_detmodel`) and star-galaxy separation (`spread_model > 0.002` in $z$-band) on PSF-homogenized coadds.[^raw]
- **SCAMP** (`entities/scamp`, candidate) — First-pass ($\sim 200\text{ mas}$) and second-pass ($20\text{ mas}$ internal RMS) astrometric calibration.[^raw]
- **PSFEx** (`entities/psfex`, candidate) — Position-dependent PSF modeling for single-epoch images and coadd homogenization.[^raw]
- [2MASS](../entities/2mass.md) — Astrometric reference catalog and $J$-band absolute photometric calibration anchor.[^raw]
- [SDSS](../entities/sdss.md) — Calibrated stellar photometry used to bootstrap DECam stellar locus color terms.[^raw]
- [COSMOS](../entities/cosmos.md) ([HST](../entities/hst.md) + [Subaru](../entities/subaru.md)) — Reference deep number counts used to measure $50\%$ and $90\%$ DES-SV completeness limits.[^raw]
- [WMAP](../entities/wmap.md) — Joint cosmological constraints (via Bocquet et al. 2015) providing $\Omega_{\mathrm{m}} = 0.292$ and $H_0 = 68.6\text{ km s}^{-1}\text{ Mpc}^{-1}$.[^raw]

## Entities Mentioned
- [SPT-SZ](../entities/spt-sz.md) — Primary cluster survey sample
- [DES](../entities/des.md) — Optical imaging survey (DES-SV phase)
- [DECam](../entities/decam.md) — Imaging camera used for DES-SV observations
- [SExtractor](../entities/sextractor.md) — Source detection and model-fitting photometry software
- [2MASS](../entities/2mass.md) — Astrometric and $J$-band photometric calibration reference
- [SDSS](../entities/sdss.md) — Stellar locus photometric calibration reference
- [COSMOS](../entities/cosmos.md) — Deep galaxy count reference field for completeness estimation
- [HST](../entities/hst.md) — Space telescope providing COSMOS ACS imaging
- [Subaru](../entities/subaru.md) — Ground-based telescope supplementing COSMOS $griz$ counts
- [Pan-STARRS](../entities/pan-starrs.md) — Benchmark for stellar locus and photometric repeatability scatter (PS1)
- [WMAP](../entities/wmap.md) — CMB dataset in the adopted cosmological parameter prior

## Concepts Covered
- [NFW Profile](../concepts/nfw-profile.md) — Radial spatial distribution model fitted to full, RS, and blue galaxy populations out to $4R_{200}$
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Halo occupation number $N_{200}$ scaling with cluster mass and redshift
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Environmental transformation of infalling field galaxies onto the red sequence over $2$–$3\text{ Gyr}$
- [Cluster Richness](../concepts/cluster-richness.md) — Optical galaxy counts $N_{200}$ within $R_{200}$ and comparison to cluster mass
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — Central galaxy growth and potential impact on galaxy radial concentration
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Passive vs. star-forming galaxy populations and stellar mass fraction comparison between field and clusters
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF homogenization across coadds to avoid star-galaxy separation and color systematics
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Distance constraints included in the adopted Bocquet et al. (2015) cosmology

## Limitations & Caveats
- **LMC stellar contamination:** Four clusters at declination $\delta < -63^\circ$ suffer from elevated stellar contamination (including binary stars unresolved by `spread_model`) near the Large Magellanic Cloud and are excluded from the main fits.[^raw]
- **Variable DES-SV depth:** The median number of exposures per band in DES-SV is $6.5$ to $7.5$ rather than the full 10-layer DES target, yielding field-to-field completeness variations across the 74 cluster tiles.[^raw]
- **Completeness ratio scatter:** Mismatches between the power-law slope of DES and COSMOS number counts and count noise can cause estimated completeness ratios to scatter above unity.[^raw]
- **Sample size for BCG/concentration evolution:** No statistically significant redshift trend is detected in $c_{\mathrm{g}}$ or $N_{200}$, leaving the impact of central galaxy growth on the overall radial profile unresolved without a larger cluster sample.[^raw]

## Key Figures
- `SV_qa_slr.eps` / `SV_qa_slr.pdf` — Single-epoch photometric repeatability scatter ($7.6$–$8.3\text{ mmag}$ in $griz$) and orthogonal scatter around the stellar locus ($17$, $32$, and $57\text{ mmag}$) across the 74 cluster tiles.[^raw]
- `M200.eps` / `M200.pdf` — Cluster mass ($M_{200}$) distribution of the SPT-SZ + DES-SV sample.[^raw]
- `color_mag_stack.eps` / `color_mag_stack.pdf` — Stacked color-magnitude diagram of cluster galaxies.[^raw]
- `RSstack_8bins_color_hist.eps` / `RSstack_8bins_color_hist.pdf` — Stacked color histograms across 8 bins illustrating the red sequence and blue population.[^raw]
- `RSwidth_june_color.eps` / `RSwidth_june_color.pdf` — Intrinsic red-sequence color width as a function of redshift.[^raw]
- `RP_stack_all_bin1.png` — Stacked radial galaxy profile.[^raw]
- `RP_stack_contour.eps` / `RP_stack_contour.pdf` — Radial profile fit parameter contours.[^raw]
- `RP_result_N200.eps` / `RP_result_N200.pdf` — Radial profile and $N_{200}$ scaling results.[^raw]

[^raw]: Hennig, C. (2017). "Galaxy populations in massive galaxy clusters to z = 1.1: colour distribution, concentration, halo occupation number and red sequence fraction." 2017MNRAS.467.4015H.
