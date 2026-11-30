---
type: Source
title: "The mass-richness relation of optically selected clusters from weak gravitational lensing and abundance with Subaru HSC first-year data"
description: "Joint analysis of cluster abundance and stacked weak lensing profiles for 1747 Subaru HSC S16A CAMIRA clusters ($0.1 \le z_{\rm cl} \le 1.0$, $N \ge 15$) constraining the richness-mass relation $P(\ln N|M,z)$ under Planck and WMAP cosmologies."
tags: ["cluster-cosmology", "weak-lensing", "mass-richness-relation", "author-selection"]
author_selection: true
aliases: ["2019PASJ...71..107M", "1904.07524"]
bibcode: "2019PASJ...71..107M"
arxiv: "1904.07524"
doi: "10.48550/arXiv.1904.07524"
year: 2019
first_author: "Murata, Ryoma"
journal: "PASJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:18:03Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019PASJ...71..107M"
sources:
  - id: "raw"
    resource: "../../raw/2019PASJ...71..107M"
    title: "The mass-richness relation of optically selected clusters from weak gravitational lensing and abundance with Subaru HSC first-year data"
    author: "human:murata"
    last_modified: "2019-01-01T00:00:00Z"
---

# Murata (2019): The mass-richness relation of optically selected clusters from weak gravitational lensing and abundance with Subaru HSC first-year data

## Summary
This paper constrains the richness-mass relation $P(\ln N|M, z)$ of optically selected galaxy clusters from the Subaru Hyper Suprime-Cam Subaru Strategic Program (**HSC-SSP** (`entities/hsc-ssp`, candidate)) first-year (S16A) dataset over a wide redshift baseline, $0.1 \leq z_{\rm cl} \leq 1.0$.[^raw] The authors jointly model cluster abundance and stacked weak gravitational lensing profiles ($\Delta\Sigma$) around 1747 clusters with richness $15 \leq N \leq 200$ identified by the [CAMIRA](../entities/camira.md) cluster finder across $\Omega_{\rm tot} = 232.8~{\rm deg}^2$, using background galaxy shapes from the HSC first-year shear catalog covering $\Omega_{\rm lens} = 136.9~{\rm deg}^2$.[^raw]

Adapting the SDSS redMaPPer pipeline of Murata et al. (2018), the analysis models $P(\ln N|M, z)$ as a log-normal distribution without informative priors on the model parameters and uses [Dark Emulator](../entities/dark-emulator.md) for theoretical predictions of the halo mass function and halo-matter correlation, before applying Bayes' theorem to infer $P(\ln M|N)$ in each redshift bin.[^raw] Results are derived under both *Planck15* and *WMAP9* flat $\Lambda$CDM cosmologies, with an analytic covariance matrix (combining 15,000 random-rotation shape-noise realizations and a Gaussian sample-variance model) validated against 2268 realistic mock shear and halo catalogs.[^raw]

## Key Claims & Measurements
- **Sample & survey footprint:** 1747 CAMIRA clusters ($15 \leq N \leq 200$, $0.1 \leq z_{\rm cl} \leq 1.0$) over $\Omega_{\rm tot} = 232.8~{\rm deg}^2$ (selected from 1921 clusters at $0.1 \leq z_{\rm cl} \leq 1.1$, $N \geq 15$); the HSC first-year shear catalog covers $\Omega_{\rm lens} = 136.9~{\rm deg}^2$ across six fields (XMM, GAMA09H, GAMA15H, HECTOMAP, VVDS, WIDE12H) with $i_{\rm cmodel} < 24.5$, median $i$-band PSF FWHM $\sim 0.58''$, raw (effective) source density $24.6$ ($21.8$) ${\rm arcmin}^{-2}$, and overall shear calibration systematic uncertainty $0.01$.[^raw]
- **High-redshift lensing signal-to-noise:** Stacked weak lensing around high-redshift clusters ($0.7 \leq z_{\rm cl} \leq 1.0$) is detected at a signal-to-noise ratio of $19$ over comoving radii $0.5 \lesssim R \lesssim 15~h^{-1}{\rm Mpc}$.[^raw]
- **Redshift-dependent richness-mass evolution:** Acceptable $p$-values for the joint lensing and abundance fit require redshift-dependent terms proportional to $\ln(1+z)$ and $[\ln(1+z)]^2$ in both the mean and scatter of $P(\ln N|M,z)$, attributed to the redshift variation of photometric redshift errors.[^raw]
- **Cosmology dependence of mean mass vs. scatter:** Constraints on the mean mass-richness relation $\langle M|N \rangle$ agree between the *Planck* and *WMAP* models, whereas the inferred scatter $\sigma_{\ln M|N}$ is systematically larger under *Planck* than under *WMAP*; furthermore, *Planck* scatter increases toward lower richness, whereas *WMAP* scatter is consistent with a constant value across richness.[^raw]
- **CAMIRA redshift & masking precision:** CAMIRA cluster photometric redshifts achieve bias $|\Delta z_{\rm cl}/(1+z_{\rm cl})| < 0.005$ and scatter $< 0.01$ (with $4\sigma$ clipping) against spectroscopic BCGs, while the masking rejection weight reaches at most $w_{\rm rand}(z_{\rm cl}=0.1) = 1.02$.[^raw]
- **Covariance validation:** Diagonal components of the analytic covariance model agree with 2268 realistic mock realizations (*WMAP* cosmology, $M \geq 10^{12}~h^{-1}M_\odot$, $0.43'$ shear resolution) to better than $\sim 10\%$ for both abundance and lensing profiles; including mock-estimated lensing–abundance cross-covariance shifts $\chi^2_{\rm min}$ by $\sim 0.1$, and random-subtraction covariance ${\bf C}^{\rm R}/{\bf C} \sim 0.01$ is negligible.[^raw]
- **Initial-stage simpler-covariance parameter fits (Appendix A):** Using `MLZ` photo-$z$s and *Pcut* ($\Delta z = 0.1$), the simpler covariance model yields $\{A, B, B_z, C_z, \sigma_0, q, q_z, p_z\} = \{3.16, 0.92, -0.13, 4.17, 0.29, -0.12, -0.02, 0.52\}$ (*Planck*) and $\{3.37, 0.84, -0.14, 4.47, 0.17, -0.02, 0.19, 0.50\}$ (*WMAP*), with weighted mean source redshifts $z_{s,1}=1.09$, $z_{s,2}=1.30$, and $z_{s,3}=1.57$ (*Planck*).[^raw]

## Key Equations & Formalism
- **Halo mass definition (comoving $M_{\rm 200m}$):**
  $$M \equiv M_{\rm 200m} = \frac{4\pi}{3} (R_{\rm 200m})^3 \bar{\rho}_{\rm m0} \times 200$$
  where $R_{\rm 200m}$ is the comoving spherical radius enclosing a mean density $200$ times the present-day mean matter density $\bar{\rho}_{\rm m0}$ (with natural units $c=1$).[^raw]
- **Masking weight and effective survey area:**
  $$w_{\mathrm{rand}}(z_{\rm cl}) = \frac{n_{\rm sample}(z_{\rm cl})}{n_{\rm keep}(z_{\rm cl})}, \qquad \Omega_{\rm eff}(z_{\rm cl}) = \frac{\Omega_{\rm tot}}{w_{\rm rand}(z_{\rm cl})}$$
  where $n_{\rm sample}$ and $n_{\rm keep}$ are the numbers of injected random clusters and those surviving the CAMIRA masking cut, and $\Omega_{\rm tot} = 232.8~{\rm deg}^2$.[^raw]
- **Stacked lensing covariance decomposition and Gaussian sample variance:**
  $${\bf C} = {\bf C}^{\rm SN} + {\bf C}^{\rm SV}$$
  $${\bf C}^{\rm SV}[\Delta\Sigma_{\alpha,\beta}(R_m), \Delta\Sigma_{\alpha',\beta'}(R_n)] = \frac{1}{\Omega_{\rm lens}\langle\chi_{l,\beta}\rangle\langle\chi_{l,\beta'}\rangle} \int \frac{k\,{\rm d}k}{2\pi} \left[C_{\kappa\kappa,\alpha\alpha'\beta}^{mn}(k) C_{\rm hh,\alpha\alpha'\beta}^{\rm obs}(k) \delta^K_{\beta\beta'} + C_{\Delta\Sigma,\alpha\beta}(k) C_{\Delta\Sigma,\alpha'\beta'}(k)\right] \widehat{J}_2(k R_m)\widehat{J}_2(k R_n)$$
  where ${\bf C}^{\rm SN}$ is estimated from 15,000 random rotations of background galaxy shapes, $C_{\kappa\kappa}$ is the convergence power spectrum weighted by $\langle\Sigma_{\rm cr}\rangle_{ls}$, $C_{\rm hh}^{\rm obs}$ is the observed halo power spectrum including Poisson shot noise, and $\widehat{J}_2(k R_n)$ is the bin-averaged second-order Bessel function.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $N$ | CAMIRA optical cluster richness ($M_* \gtrsim 10^{10.2}~M_\odot$ within $R \lesssim 1~h^{-1}{\rm Mpc}$ physical) | dimensionless |
| $M \equiv M_{\rm 200m}$ | Spherical overdensity halo mass ($200\bar{\rho}_{\rm m0}$) | $h^{-1}M_\odot$ |
| $R_{\rm 200m}$ | Comoving halo boundary radius | $h^{-1}{\rm Mpc}$ |
| $z_{\rm cl}$ | Cluster photometric redshift | dimensionless |
| $P(\ln N\|M, z)$ | Richness-mass probability distribution | dimensionless |
| $\langle M\|N \rangle$ | Mean halo mass at fixed richness | $h^{-1}M_\odot$ |
| $\sigma_{\ln M\|N}$ | Logarithmic scatter in halo mass at fixed richness | dimensionless |
| $\Delta\Sigma(R)$ | Stacked excess surface mass density profile | $h M_\odot\,{\rm pc}^{-2}$ (comoving) |
| $\Sigma_{\rm cr}$ | Critical surface mass density | $h M_\odot\,{\rm pc}^{-2}$ |
| $\Omega_{\rm tot}$, $\Omega_{\rm lens}$ | CAMIRA cluster ($232.8~{\rm deg}^2$) and shear ($136.9~{\rm deg}^2$) survey areas | ${\rm deg}^2$ |
| $w_{\rm rand}(z_{\rm cl})$ | Masking rejection weighting function | dimensionless |
| ${\bf C}^{\rm SN}$, ${\bf C}^{\rm SV}$ | Shape noise and Gaussian sample variance covariance matrices | $(h M_\odot\,{\rm pc}^{-2})^2$ |

## Data, Mocks & Tools Used
- **Hyper Suprime-Cam Subaru Strategic Program (HSC-SSP)** (`entities/hsc-ssp`, candidate) — S16A internal release CAMIRA cluster catalog, first-year weak lensing shear catalog, and `MLZ` (plus `Mizuki`, `DEmP`, `NNPZ`, `Ephor AB`, `FRANKEN-Z`) photometric redshift catalogs.[^raw]
- [CAMIRA](../entities/camira.md) — Red-sequence cluster-finding algorithm used to construct the 1747-cluster sample and BCG centers.[^raw]
- [Dark Emulator](../entities/dark-emulator.md) — $N$-body-based emulator used to compute the halo mass function and halo-matter correlation for abundance and lensing modeling.[^raw]
- [GalSim](../entities/galsim.md) — Image simulation package used with [Hubble Space Telescope (HST)](../entities/hst.md) COSMOS galaxies to calibrate shear biases and uncertainties.[^raw]
- [Colossus](../entities/colossus.md) — Toolkit used to compute the Tinker et al. (2010) halo bias function.[^raw]
- Shirasaki et al. (2019) mock shear and halo catalogs — 2268 realistic realizations in the *WMAP* cosmology used to validate the analytic covariance matrix.[^raw]

## Entities Mentioned
- **Hyper Suprime-Cam Subaru Strategic Program (HSC-SSP)** (`entities/hsc-ssp`, candidate) — Primary imaging survey providing cluster, shear, and photo-$z$ catalogs.[^raw]
- [CAMIRA](../entities/camira.md) — Optical cluster finder defining cluster richness $N$, $z_{\rm cl}$, and BCG centers.[^raw]
- [Dark Emulator](../entities/dark-emulator.md) — Theoretical emulator for cluster abundance and lensing predictions.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — *Planck15* cosmological parameter set used as the fiducial cosmology.[^raw]
- [WMAP](../entities/wmap.md) — *WMAP9* cosmological parameter set used for comparison and mock covariance validation.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Prior survey where the re-Gaussianization shear method and Murata et al. (2018) pipeline were tested.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Contrasted with CAMIRA for using a richness-dependent aperture radius.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) and [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Ongoing and upcoming wide-field optical surveys discussed in context.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — COSMOS galaxy sample used in `GalSim` shear calibration simulations.[^raw]

## Concepts Covered
- [Mass-richness relation](../concepts/mass-richness-relation.md) — Core target $P(\ln N|M, z)$ and inverted $P(\ln M|N)$ constrained jointly from lensing and abundance.[^raw]
- [Optical richness estimator (lambda)](../concepts/cluster-richness.md) — CAMIRA richness $N$ within fixed physical $R \lesssim 1~h^{-1}{\rm Mpc}$ without richness-dependent scale radius.[^raw]
- [Stacked cluster weak lensing excess surface mass density (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — Measured across richness and redshift bins up to $z_{\rm cl} = 1.0$ and modeled with `Dark Emulator`.[^raw]
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Sensitivity of inferred scatter $\sigma_{\ln M|N}$ to *Planck* vs. *WMAP* cosmological parameters.[^raw]
- [Halo mass function](../concepts/halo-mass-function.md) and [Halo model](../concepts/halo-model.md) — Underlying abundance and halo-matter correlation ingredients in the joint likelihood and Gaussian covariance.[^raw]
- [S_8 / sigma_8 cosmological tension](../concepts/s8-tension.md) — Highlighted indirectly through the systematic difference in $\sigma_{\ln M|N}$ between *Planck* and *WMAP* cosmologies.[^raw]

## Limitations & Caveats
- **Photo-$z$ error redshift dependence:** Acceptable goodness-of-fit $p$-values require adding $\ln(1+z)$ and $[\ln(1+z)]^2$ terms to the mean and scatter of $P(\ln N|M,z)$, likely absorbing redshift-dependent photometric redshift errors.[^raw]
- **Fixed richness-mass parameters in analytic covariance:** To reduce computation time, richness-mass parameters in the analytic sample covariance are fixed to an initial simpler-covariance MCMC fit rather than varied at every MCMC step.[^raw]
- **Neglected window function and cross-covariance:** The analytic covariance neglects the survey window function and the lensing–abundance cross-covariance (verified via mocks to shift $\chi^2_{\rm min}$ by only $\sim 0.1$).[^raw]
- **Mock shear resolution limit:** Mock catalogs used for covariance validation are limited to $0.43'$ shear resolution, restricting the comparison to radial scales above each redshift bin's effective resolution limit.[^raw]

## Key Figures
- `fig1.pdf`, `fig2.pdf`, `fig3.pdf`, `fig4.pdf`, `fig5a.pdf`, `fig5b.pdf`, `fig5c.pdf`, `fig5d.pdf`, `fig10.pdf`, `fig11.pdf`, `fig12a.pdf`, `fig12b.pdf` — Figures from the main text and Appendix A (captions reside in the truncated middle sections of the raw TeX source).[^raw]
- `fig13a.pdf` — Comparison of diagonal lensing covariance components between 2268 mock catalogs and the analytic model (*WMAP* cosmology) across redshift and richness bins above the mock resolution limit.[^raw]
- `fig13b.pdf` — Comparison of diagonal cluster abundance covariances in each redshift bin between the mock catalogs and the analytic model (*WMAP* cosmology).[^raw]
- `fig14.pdf` — Marginalized 1D posterior distributions and 2D 68%/95% credible contours for the richness-mass model parameters from the fiducial MCMC analysis under *Planck* and *WMAP* cosmologies.[^raw]

[^raw]: Murata, Ryoma (2019). "The mass-richness relation of optically selected clusters from weak gravitational lensing and abundance with Subaru HSC first-year data." 2019PASJ...71..107M.
