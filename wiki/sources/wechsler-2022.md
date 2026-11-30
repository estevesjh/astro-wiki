---
type: Source
title: "ADDGALS: Simulated Sky Catalogs for Wide Field Galaxy Surveys"
description: "Introduces the ADDGALS empirical algorithm for populating modest-resolution lightcone N-body simulations with galaxies having realistic luminosities, SEDs, and clustering down to ~100 h^-1 kpc."
tags: ["simulations", "galaxy-halo-connection", "mock-catalogs"]
aliases: ["2022ApJ...931..145W", "2105.12105"]
bibcode: "2022ApJ...931..145W"
arxiv: "2105.12105"
doi: "10.48550/arXiv.2105.12105"
year: 2022
first_author: "Wechsler, Risa H."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:11:37Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022ApJ...931..145W"
sources:
  - id: "raw"
    resource: "../../raw/2022ApJ...931..145W"
    title: "ADDGALS: Simulated Sky Catalogs for Wide Field Galaxy Surveys"
    author: "human:wechsler"
    last_modified: "2022-01-01T00:00:00Z"
---

# Wechsler (2022): ADDGALS: Simulated Sky Catalogs for Wide Field Galaxy Surveys

## Summary

The ADDGALS (Adding Density-Determined Galaxies to Lightcone Simulations) algorithm is an empirical method for constructing large-volume synthetic galaxy catalogs with realistic luminosities, spectral energy distributions (SEDs), and projected clustering from modest-resolution dark matter-only $N$-body lightcone simulations.[^raw] Unlike halo occupation distribution (HOD), semi-analytic model (SAM), or subhalo abundance matching (SHAM) methods—which either require high mass resolution to resolve subhalos or rely on resolved host halos alone—ADDGALS conditions galaxy placement on local Lagrangian dark matter density $R_\delta$, which can be measured reliably in lower-resolution simulations.[^raw]

The algorithm operates in two main stages: luminosity assignment and SED assignment.[^raw] First, a high-resolution training simulation (`T1`) populated via SHAM using an observed luminosity function is used to model central galaxy magnitudes as a function of halo mass and the conditional probability distribution $p(R_\delta | M_r, z)$ for all other galaxies, interpolated across magnitude and redshift with a Gaussian process.[^raw] These distributions are then sampled via Monte Carlo to populate large-volume lightcone simulations (`L1`, `L2`, `L3`), after which SEDs are assigned via conditional abundance matching to SDSS galaxies and observational effects are applied.[^raw]

ADDGALS catalogs reproduce SDSS main galaxy sample number densities, observed magnitude and color distributions, and luminosity- and color-dependent projected clustering down to $r \sim 100\,h^{-1}\mathrm{kpc}$, while enabling suites of wide-area synthetic skies (including a planned $10{,}313\,\mathrm{deg}^2$ public release) for weak lensing, photometric redshift, and galaxy cluster analyses in surveys such as DES and LSST.[^raw]

## Key Claims & Measurements

- **Small-scale clustering fidelity:** ADDGALS accurately reproduces projected galaxy clustering statistics down to scales of $r \sim 100\,h^{-1}\mathrm{kpc}$ on simulations of significantly lower resolution than required by SHAM, HOD, or SAM approaches.[^raw]
- **Training and lightcone simulation suite:** The method is trained on `T1` ($L_{\rm box} = 400\,h^{-1}\mathrm{Mpc}$, $2048^3$ particles, 100 snapshots from $z = 12$ to $z = 0$, complete to $M_r - 5\log(h) \approx -19$) and applied to lightcone volumes of $(1.05\,h^{-1}\mathrm{Gpc})^3$ (`L1`), $(2.6\,h^{-1}\mathrm{Gpc})^3$ (`L2`), and $(4.0\,h^{-1}\mathrm{Gpc})^3$ (`L3`), with resolution tests against `C250` ($(250\,h^{-1}\mathrm{Mpc})^3$, $2560^3$ particles, $\epsilon = 0.8\,h^{-1}\mathrm{kpc}$).[^raw]
- **SDSS DR7 $r$-band luminosity function at $z = 0.05$:** A double-Schechter plus bright-end Gaussian fit yields $\phi_1 = 0.0156 \pm 0.03$, $\phi_2 = 0.00671 \pm 0.00029$, $\alpha_1 = -0.166 \pm 0.041$, $\alpha_2 = -1.523 \pm 0.01$, $M_* = -19.88 \pm 0.03 - 5\log(h)$, $\phi_3 = (3.08 \pm 3.24) \times 10^{-5}$, $M_{hi} = -21.72 \pm 0.52 - 5\log(h)$, and $\sigma_{hi} = 0.484 \pm 0.192$.[^raw]
- **Density distribution modeling:** $p(R_\delta | M_r < x_i, z_j)$ is fit across magnitude bins of $\Delta M_r = 0.1$ for $-23 < x_i < -18$ and 56 snapshots at $z_j < 2.5$, using a jackknife covariance matrix from 125 equal-volume sub-regions of `T1`.[^raw]
- **Cluster–galaxy cross-correlations:** Comparisons with SDSS cluster–galaxy cross-correlations reveal significant discrepancies likely linked to artificial subhalo disruption in the underlying simulations.[^raw]
- **Wide-field survey applications:** 18 synthetic catalogs generated with this methodology were used in DES Y1 and Y3 $3\times 2$-point end-to-end pipeline tests, and a $10{,}313\,\mathrm{deg}^2$ catalog with magnitudes for SDSS, DES, VISTA, WISE, and LSST is planned for public release.[^raw]

## Key Equations & Formalism

- **Modified double-Schechter plus Gaussian luminosity function:**
  $$\Phi(M) = 0.4 \ln(10) e^{-10^{-0.4(M-M_*)}} \left[\phi_1 10^{-0.4(M-M_*)(\alpha_1 + 1)} + \phi_2 10^{-0.4(M-M_*)(\alpha_2 + 1)}\right] + \frac{\phi_3}{\sqrt{2\pi \sigma_{hi}^2}} e^{-\frac{(M-M_{hi})^2}{2\sigma_{hi}^2}}$$
  where $\phi_1, \phi_2, \alpha_1, \alpha_2, M_*$ are the double-Schechter parameters and $\phi_3, M_{hi}, \sigma_{hi}$ parameterize the bright-end Gaussian component fit to SDSS DR7 VAGC data at $z = 0.05$.[^raw]

- **Redshift evolution of the luminosity function:**
  $$M_{*/hi}(z) = M_{*/hi,0} + Q\left(\frac{1}{1+z} - \frac{1}{1.1}\right), \qquad \phi_i(z) = \phi_{i,0} + P z$$
  where $P$ is taken from prior literature and $Q$ is fit to match DES Y1 galaxy counts as a function of magnitude.[^raw]

- **Likelihood and diagonalized parameter basis for $p(R_\delta | M_r < x_i, z_j)$:**
  $$\mathcal{L} = \mathcal{N}\!\left(\hat{p}(R_\delta | M_r < x_i, z_j) - p(R_\delta; \Theta(x, z)),\, \hat{\Sigma}_{i,j}\right), \qquad \Theta' = \bar{P}\Theta$$
  where $\hat{\Sigma}_{i,j}$ is the 125-region jackknife covariance matrix and $\bar{P}$ diagonalizes the mean parameter covariance matrix $\bar{T}$ prior to Gaussian process interpolation of $\Theta'$.[^raw]

- **Conversion from cumulative to differential density PDF:**
  $$p(R_\delta | M_r) = \frac{1}{Z}\left[N(M_r + \delta M_r)\, p(R_\delta | M_r + \delta M_r) - N(M_r)\, p(R_\delta | M_r)\right] = \frac{\mathcal{I}(R_\delta | M_r)}{Z}, \qquad Z = \int dR_\delta\, \mathcal{I}(R_\delta | M_r)$$
  where $N(M_r) = \int_{-\infty}^{M_r} dM_r'\, \phi(M_r')$ is the cumulative number density brighter than $M_r$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_r$ | Rest-frame $r$-band absolute magnitude | AB mag ($h = 1.0$) |
| $R_\delta$ | Local Lagrangian dark matter density scale | $h^{-1}\mathrm{Mpc}$ (mass scale $1.8 \times 10^{13}\,h^{-1}M_\odot$) |
| $M_{\rm vir}$ | Host dark matter halo virial mass | $h^{-1}M_\odot$ |
| $\Phi(M)$ | Galaxy luminosity function | $h^3\mathrm{Mpc}^{-3}\,\mathrm{mag}^{-1}$ |
| $N(M_r)$ | Cumulative galaxy number density brighter than $M_r$ | $h^3\mathrm{Mpc}^{-3}$ |
| $p(R_\delta \mid M_r, z)$ | Conditional PDF of local density given magnitude and redshift | dimensionless |
| $\Theta(x, z)$ | Parameter vector of the $p(R_\delta \mid M_r < x, z)$ model | dimensionless |
| $\hat{\Sigma}_{i,j}$ | Jackknife covariance matrix of $\hat{p}(R_\delta \mid M_r < x_i, z_j)$ | dimensionless |
| $L_{\rm box}$ | Simulation box side length | $h^{-1}\mathrm{Mpc}$ or $h^{-1}\mathrm{Gpc}$ |
| $\epsilon$ | $N$-body gravitational force softening length | $h^{-1}\mathrm{kpc}$ |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR7 VAGC main galaxy sample used to measure the $r$-band luminosity function, two-point clustering, and color/SED distributions for conditional abundance matching.[^raw]
- [DES Year 1](../entities/des-y1.md) & [DES Year 3](../entities/des-y3.md) — Y1 galaxy counts constrain luminosity function evolution $Q$; 18 ADDGALS synthetic catalogs support Y1/Y3 $3\times 2$-point cosmology pipeline tests.[^raw]
- **L-Gadget2** (`entities/l-gadget2`, candidate) — Memory-optimized `Gadget-2` code modified to output on-the-fly particle lightcones for `T1`, `L1`, `L2`, `L3`, and `C250`.[^raw]
- [2LPTic](../entities/2lptic.md) & [CAMB](../entities/camb.md) — Second-order Lagrangian perturbation theory initial conditions generated from `CAMB` linear matter power spectra.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary low-redshift observational calibration and validation dataset.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Wide-field photometric survey motivating and validating ADDGALS mocks.[^raw]
- [DES Year 1](../entities/des-y1.md) — Used to constrain luminosity function redshift evolution and test $3\times 2$-point pipelines.[^raw]
- [DES Year 3](../entities/des-y3.md) — Used for end-to-end $3\times 2$-point and photometric redshift validation.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Target survey for photometric redshift tests and the planned $10{,}313\,\mathrm{deg}^2$ public catalog.[^raw]
- [WFIRST](../entities/wfirst.md) — Future survey whose science prospects were tested with ADDGALS mocks.[^raw]
- [WISE](../entities/wise.md) — Included in the target filter set for the planned public release catalog.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder extensively tested and co-analyzed using ADDGALS catalogs.[^raw]
- [maxBCG](../entities/maxbcg.md) — Optical cluster finder tested using earlier ADDGALS catalogs.[^raw]
- [CAMB](../entities/camb.md) — Computes linear matter power spectra for simulation initial conditions.[^raw]

## Concepts Covered

- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Benchmarked against ADDGALS (`L1` vs. `T1` SHAM) in magnitude-limited bins.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Steep low-mass slope drives Eddington-like scattering of galaxies into $\sim 10^{13}\,h^{-1}M_\odot$ halos.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Simulated in lightcone mocks for DES Y1/Y3 weak-lensing pipeline validation.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Modeled via realistic SED assignment for DES and LSST algorithm testing.[^raw]
- [Halo Assembly Bias](../concepts/assembly-bias.md) — Discussed as a motivation for secondary density-field properties when generalizing ADDGALS beyond SHAM.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Noted as an effect informed by hydrodynamical simulations not directly included in dark-matter-only ADDGALS runs.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Supported through cluster finder systematics and cluster–galaxy cross-correlation tests.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Motivated as a primary use case for large suites of inexpensive lightcone mocks.[^raw]

## Limitations & Caveats

- **Subhalo disruption in training simulation:** Even at `T1` resolution ($2048^3$ in $400\,h^{-1}\mathrm{Mpc}$), subhalos near the cores of massive hosts are stripped below halo-finder tracking limits, causing small-scale clustering incompleteness for the faintest galaxies ($M_r \gtrsim -19$) and discrepancies with SDSS cluster–galaxy cross-correlations.[^raw]
- **Density smoothing scale broadening:** Below the $R_\delta$ smoothing mass scale of $1.8 \times 10^{13}\,h^{-1}M_\odot$, $p(R_\delta | M_r)$ broadens and cannot cleanly disambiguate halo masses, causing Eddington-like scattering that slightly over-predicts galaxy abundances around $10^{13}\,h^{-1}M_\odot$ relative to SHAM.[^raw]
- **Bright-end central functional form:** The broken power-law $M_{r,\mathrm{cen}}(M_{\rm vir})$ model differs slightly at $M_r < -22$ from the SHAM catalog's double-Schechter plus Gaussian luminosity function, leading to minor differences in bright-end central vs. satellite fractions.[^raw]
- **Lack of secondary halo properties:** Training on SHAM via $p(R_\delta | M_r, z)$ alone omits secondary density-field dependencies that would be needed to capture assembly bias or hydrodynamical/SAM galaxy-formation effects.[^raw]

## Key Figures

- `addgals_flowchart_fullpage.pdf` — Flowchart of the five-step ADDGALS algorithm from SHAM training and density/central modeling to lightcone population, SED assignment, and observational effects.[^raw]
- `addgals_sham_lcen_onez_comparison.pdf` — Top-left panel comparing central $r$-band absolute magnitude $p(M_{r,\mathrm{cen}} | M_{\rm halo})$ at $z = 0$ between ADDGALS `L1` and `T1` SHAM.[^raw]
- `addgals_l1_sham_ldep_hod_comparison.pdf` — Top-right panel comparing total, central, and satellite HODs for four magnitude-limited samples between ADDGALS `L1` and `T1` SHAM.[^raw]
- `addgals_l1_sham_clf_comparison.pdf` — Bottom-left panel comparing conditional luminosity functions (CLFs) across four halo mass bins between ADDGALS `L1` and `T1` SHAM.[^raw]
- `addgals_l1_sham_fsat_comp.pdf` — Bottom-right panel comparing satellite fractions as a function of $r$-band absolute magnitude across four halo mass bins.[^raw]
- `addgals_l1_sham_ldep_wprp_comparison_allmodels.pdf` — Extracted luminosity-dependent projected correlation function $w_p(r_p)$ comparison across models.[^raw]
- `addgals_l1_sham_rprof_comparison_gp_twombin_restest_threepanel.pdf` — Extracted radial profile and resolution comparison between ADDGALS and SHAM.[^raw]
- `addgals_mmin_res_test_wprp_6e12.pdf` — Extracted resolution test of $w_p(r_p)$ with minimum mass threshold.[^raw]
- `addgals_sham_bias_comparison.pdf` — Extracted galaxy bias comparison between ADDGALS and SHAM.[^raw]
- `addgals_sdss_2d_color_dist.pdf` — Extracted 2D color distribution comparison against SDSS.[^raw]
- `addgals_sdss_kcorr_1d_color_dist.pdf` — Extracted $k$-corrected 1D color distribution comparison against SDSS.[^raw]
- `addgals_sdss_nm_comparison.pdf` — Extracted galaxy number-magnitude distribution comparison against SDSS.[^raw]
- `addgals_sdss_rpwprp_colordep_twopanel_smallpoints.pdf` — Extracted color-dependent projected clustering $w_p(r_p)$ comparison against SDSS.[^raw]
- `addgals_sdss_vagc_nz.pdf` — Extracted redshift distribution $n(z)$ comparison against the SDSS VAGC.[^raw]
- `addgals_v_sdss_sigma_g_color_splits.pdf` — Extracted galaxy-galaxy lensing / $\Sigma_g$ comparison split by color against SDSS.[^raw]

[^raw]: Wechsler, Risa H. (2022). "ADDGALS: Simulated Sky Catalogs for Wide Field Galaxy Surveys." 2022ApJ...931..145W.
