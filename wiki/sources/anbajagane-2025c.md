---
type: Source
title: "The DECADE cosmic shear project III: validation of analysis pipeline using spatially inhomogeneous data"
description: "Presents and validates the cosmic shear modeling, analytical covariance, systematics sensitivity, and end-to-end robustness to spatial inhomogeneity across 46 data splits for the 107-million-galaxy DECADE dataset."
tags: ["weak-lensing", "cosmic-shear", "pipeline-validation"]
aliases: ["2025OJAp....846160A", "2502.17676"]
bibcode: "2025OJAp....846160A"
arxiv: "2502.17676"
doi: "10.33232/001c.146160"
year: 2025
first_author: "Anbajagane, D."
journal: "OJAp"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:17:08Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025OJAp....846160A"
sources:
  - id: "raw"
    resource: "../../raw/2025OJAp....846160A"
    title: "The DECADE cosmic shear project III: validation of analysis pipeline using spatially inhomogeneous data"
    author: "human:anbajagane"
    last_modified: "2025-01-01T00:00:00Z"
---

# Anbajagane (2025): The DECADE cosmic shear project III: validation of analysis pipeline using spatially inhomogeneous data

## Summary

This paper presents and validates the cosmological inference pipeline for the Dark Energy Camera All Data Everywhere (DECADE) cosmic shear analysis, using a catalog of 107 million source galaxies spanning $5,\!412 \deg^2$ in the northern Galactic cap compiled from archival Dark Energy Camera (DECam) observing programs collected up to December 2022.[^raw] Because the dataset is an amalgamation of disparate public observing campaigns rather than a dedicated uniform survey, its observing conditions—such as $i$-band magnitude limit—exhibit stronger spatial inhomogeneity than conventional weak lensing surveys like DES Y3, though source-selection cuts ($m_i < 23.5$) keep the galaxy overdensity $\delta_g$ variations comparable between the two surveys.[^raw]

Building on the DES Y3 modeling framework and recent DES+KiDS updates, the fiducial pipeline models the tomographic two-point shear correlation functions $\xi_{\pm}^{ij}(\theta)$ using \textsc{HMCode} for the nonlinear matter power spectrum, the TATT intrinsic alignment model, one-parameter redshift shift uncertainties per tomographic bin, and small-scale cuts to mitigate unmodeled baryonic effects.[^raw] Analytical Gaussian and non-Gaussian covariances are computed with \textsc{CosmoCov}, and simulation-based checks confirm that DECADE-level spatial inhomogeneity in the galaxy distribution does not appreciably bias the shape-noise covariance predictions.[^raw]

To stress-test the pipeline against spatial inhomogeneities and systematic selections, the authors rerun the complete end-to-end analysis—self-consistently recomputing photometric redshift calibrations, shear calibrations, survey transfer functions, data vectors, covariances, and cosmological posteriors—on 46 subsets of the catalog defined by 23 splits in observing conditions and galaxy properties.[^raw] Across all 46 subsets, the resulting cosmological constraints remain statistically consistent with the fiducial result (mostly within $1\sigma$ and always within $2\sigma$), demonstrating that standard weak lensing cosmology pipelines can be resilient to inhomogeneous archival imaging data.[^raw]

## Key Claims & Measurements

- **Catalog footprint and statistical power:** The DECADE shape catalog contains 107 million galaxies over $5,\!412 \deg^2$ with an effective number density $n_{\rm eff} = 4.6\,\,\text{arcmin}^{-2}$ ($\approx 20\%$ lower than DES Y3's $n_{\rm eff} = 5.6\,\,\text{arcmin}^{-2}$), which is compensated by its $\approx 25\%$ larger area ($5412 \deg^2$ vs. $4143 \deg^2$) to yield statistical precision similar to DES Y3, albeit with a slightly lower mean redshift ($\Delta \langle z \rangle \approx 0.02$) in the highest tomographic bins.[^raw]
- **Expected constraining power:** The fiducial DECADE analysis achieves constraining power comparable to the DES Y3 "Fiducial" cosmic shear analysis and $30\%$ worse than the DES Y3 "Optimal" analysis, because the fiducial setup removes small-scale data points rather than marginalizing over baryonic effects.[^raw]
- **Covariance validation under inhomogeneity:** Simulation tests of the analytical \textsc{CosmoCov} shape-noise model show that spatial inhomogeneity in the source-galaxy distribution at the level present in DECADE does not appreciably impact covariance predictions.[^raw]
- **End-to-end split consistency:** Across 46 subsets (23 split definitions based on observing conditions such as seeing, airmass, and interstellar extinction, or galaxy properties such as color and brightness), end-to-end cosmological constraints are mostly within $1\sigma$ and always within $2\sigma$ of the fiducial constraints.[^raw]

## Key Equations & Formalism

- **Tomographic cosmic shear two-point correlation functions:**
  $$\xi_{\pm}^{ij}(\theta) = \sum_{\ell} \frac{2\ell+1}{2\pi\ell^{2}(\ell+1)^{2}}\left[G_{\ell,2}^{+}(\cos\theta)\pm G_{\ell,2}^{-}(\cos\theta)\right]\left[C_{EE}^{ij}(\ell)\pm C_{BB}^{ij}(\ell)\right]$$
  where $\theta$ is the angular separation, $\ell$ is the harmonic multipole, $G_{\ell,2}^{\pm}$ are computed from Legendre polynomials $P_\ell$ averaged over angular bins, $i,j$ index tomographic redshift bins, and $C_{EE}^{ij}(\ell)$, $C_{BB}^{ij}(\ell)$ are the $E$- and $B$-mode angular power spectra.[^raw]
- **Lensing $E$-mode power spectrum (extended Limber approximation, spatially flat universe):**
  $$C^{ij}_{EE}(\ell) = \int_{0}^{\chi_{\rm H}} d\chi \frac{q^{i}(\chi)q^{j}(\chi)}{\chi^2} P_{\rm NL}\left( \frac{\ell + 1/2}{\chi}, \chi \right)$$
  where $\chi$ is the radial comoving distance, $\chi_{\rm H}$ is the horizon distance, $P_{\rm NL}$ is the nonlinear matter power spectrum, and $q^{i}(\chi)$ is the lensing efficiency kernel.[^raw]
- **Weak lensing efficiency kernel:**
  $$q^{i}(\chi) = \frac{3}{2} \Omega_{\rm m} \left( \frac{H_{0}}{c}\right)^{2} \frac{\chi}{a(\chi)} \int_{\chi}^{\chi_{\rm H}}d\chi' \, n_{i}(\chi') \frac{\chi' - \chi}{\chi'}$$
  where $\Omega_{\rm m}$ is the present-day matter density, $H_0$ is the Hubble parameter today, $a(\chi)$ is the scale factor, $c$ is the speed of light, and $n_i(\chi)$ is the source redshift distribution of tomographic bin $i$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\xi_{\pm}^{ij}(\theta)$ | Tomographic shear two-point correlation functions | dimensionless |
| $\theta$ | Angular separation between galaxy pairs | arcmin / deg |
| $\ell$ | Harmonic multipole | dimensionless |
| $C_{EE}^{ij}(\ell)$ | $E$-mode lensing angular power spectrum | dimensionless |
| $C_{BB}^{ij}(\ell)$ | $B$-mode lensing angular power spectrum | dimensionless |
| $\chi$ | Radial comoving distance | $\mathrm{Mpc}$ (or $h^{-1}\mathrm{Mpc}$) |
| $\chi_{\rm H}$ | Comoving distance to the horizon | $\mathrm{Mpc}$ (or $h^{-1}\mathrm{Mpc}$) |
| $q^{i}(\chi)$ | Lensing efficiency kernel for tomographic bin $i$ | $\mathrm{Mpc}^{-1}$ |
| $P_{\rm NL}(k, \chi)$ | Nonlinear matter power spectrum | $\mathrm{Mpc}^3$ |
| $n_i(\chi)$ | Source redshift distribution in tomographic bin $i$ | $\mathrm{Mpc}^{-1}$ (normalized) |
| $n_{\rm eff}$ | Effective weighted source-galaxy number density | $\mathrm{arcmin}^{-2}$ |
| $\delta_g$ | Overdensity in source galaxy number counts | dimensionless |
| $m_i$ | Apparent $i$-band magnitude of source galaxies | mag (AB) |

## Data, Mocks & Tools Used

- **DECADE** (`entities/decade`, candidate) — Primary 107-million-galaxy weak lensing shape catalog over $5,\!412 \deg^2$ in the northern Galactic cap constructed from archival DECam data.[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — Instrument providing the community imaging data used to build the DECADE catalog.[^raw]
- [DES Year 3](../entities/des-y3.md) — Benchmark cosmic shear dataset and modeling/validation pipeline used for comparison.[^raw]
- [DELVE](../entities/delve.md) — Survey effort supporting the DECam archival processing infrastructure.[^raw]
- [Metacalibration](../entities/metacalibration.md) — Shear estimation algorithm used to construct the DECADE shape catalog.[^raw]
- **CosmoCov** (`entities/cosmocov`, candidate) — Tool used to generate the analytical Gaussian and non-Gaussian covariance matrices.[^raw]
- [HMCode](../entities/hmcode.md) — Nonlinear matter power spectrum prescription used in the fiducial model.[^raw]
- **SOMPZ** (`entities/sompz`, candidate) — Self-organizing maps photometric redshift calibration method used to define tomographic redshift distributions.[^raw]

## Entities Mentioned

- **DECADE** (`entities/decade`, candidate) — Northern Galactic cap archival DECam weak lensing dataset validated in this work.[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — Wide-field camera whose public archival exposures form the DECADE footprint.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Reference survey for methodology and data-management lineage.[^raw]
- [DES Year 3](../entities/des-y3.md) — Reference cosmic shear analysis (`Krause2021`, `Secco2021`, `Amon2021`) for modeling, scale cuts, and homogeneity comparisons.[^raw]
- [KiDS](../entities/kids.md) — Weak lensing survey referenced for cosmic shear constraints and joint DES+KiDS modeling updates.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Weak lensing survey referenced for cosmic shear constraints and archival data acknowledgements.[^raw]
- [DELVE](../entities/delve.md) — Collaborating DECam survey acknowledged for infrastructure and support.[^raw]
- [Gaia](../entities/gaia.md) — Astrometric reference catalog used in data processing.[^raw]
- [Metacalibration](../entities/metacalibration.md) — Shear measurement method applied to DECADE galaxies.[^raw]

## Concepts Covered

- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary cosmological probe modeled via $\xi_\pm^{ij}(\theta)$ across four tomographic bins.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Modeled in the fiducial pipeline using the TATT model.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Mitigated by applying small-scale cuts rather than marginalizing over baryonic parameters.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Calibrated via SOMPZ and clustering redshifts, with a one-parameter mean shift per tomographic bin in the likelihood.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Tested for residual contamination from correlated PSF modeling errors.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Analytical Gaussian and non-Gaussian covariance modeling with \textsc{CosmoCov} and simulation validation of shape noise under spatial inhomogeneity.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Cosmological parameter inference on simulated data vectors and 46 catalog subsets.[^raw]

## Limitations & Caveats

- Because the fiducial pipeline removes small-scale data points instead of marginalizing over baryonic feedback, its expected constraining power is $30\%$ weaker than an "Optimal"-style scale-cut setup.[^raw]
- Large-scale variations in source-galaxy overdensity $\delta_g$ remain toward the eastern and western edges of the DECADE footprint due to proximity to the Galactic plane.[^raw]
- The DECADE source sample has a slightly lower mean redshift ($\Delta\langle z \rangle \approx 0.02$) than DES Y3, particularly in the highest tomographic bins, and a $\approx 20\%$ lower effective number density ($n_{\rm eff} = 4.6\,\,\text{arcmin}^{-2}$).[^raw]

## Key Figures

- `Survey_homogeneity.pdf` — Comparison of $i$-band magnitude limit maps ($S/N = 10$ within a $2\arcsec$ aperture), source-galaxy overdensity $\delta_g$, and randomized-position number-density maps at `NSIDE=1024` between DECADE and DES Y3.[^raw]
- `Bmode_Tomo.pdf` — Tomographic $B$-mode diagnostic figure included in the raw paper.[^raw]
- `CovTest_shapenoise.pdf` — Shape-noise covariance test figure included in the raw paper.[^raw]
- `Fiducial_Sim.pdf` — Simulated fiducial data-vector figure included in the raw paper.[^raw]
- `Maglim_dist.pdf` — Magnitude limit distribution figure included in the raw paper.[^raw]
- `PSF_Contam.pdf` — PSF contamination diagnostic figure included in the raw paper.[^raw]
- `Sim_Validation_Chains.pdf` — Simulated validation posterior chains figure included in the raw paper.[^raw]
- `SurveySplits.pdf` — Survey-split cosmology consistency figure included in the raw paper.[^raw]
- `SurveySplitsMaps.pdf` — Sky maps of survey splits included in the raw paper.[^raw]
- `SurveySplitsProperties.pdf` — Galaxy and observing-property distributions across survey splits included in the raw paper.[^raw]
- `SurveySplitsRedshifts.pdf` — Redshift distributions across survey splits included in the raw paper.[^raw]
- `TAU_DEVN.pdf` — Inline symbol graphic included in the raw paper's author block.[^raw]

[^raw]: Anbajagane, D. (2025). "The DECADE cosmic shear project III: validation of analysis pipeline using spatially inhomogeneous data." 2025OJAp....846160A.
