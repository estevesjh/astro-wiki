---
type: Source
title: "Combining cluster number counts and galaxy clustering"
description: "Develops a unified full-sky halo-model framework for the joint covariance—including cross-covariance and super-sample covariance—of cluster number counts and the galaxy angular power spectrum, and evaluates their combined Fisher constraints on cosmological and HOD parameters."
tags: ["cluster-cosmology", "galaxy-clustering", "covariance-estimation"]
aliases: ["2016JCAP...08..005L", "1603.00918"]
bibcode: "2016JCAP...08..005L"
arxiv: "1603.00918"
doi: "10.1088/1475-7516/2016/08/005"
year: 2016
first_author: "Lacasa, Fabien"
journal: "JCAP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:03:27Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016JCAP...08..005L"
sources:
  - id: "raw"
    resource: "../../raw/2016JCAP...08..005L"
    title: "Combining cluster number counts and galaxy clustering"
    author: "human:lacasa"
    last_modified: "2016-01-01T00:00:00Z"
---

# Lacasa (2016): Combining cluster number counts and galaxy clustering

## Summary
This paper develops a unified full-sky halo-model framework to jointly model galaxy cluster number counts $N_{\rm cl}(i_M, i_z)$ and the galaxy angular power spectrum $C_\ell^{\rm gal}(i_z, j_z)$, focusing on their auto-covariances and cross-covariance.[^raw] Because both probes trace the same underlying non-linear density field and galaxies reside inside the same dark matter halos counted as clusters, the two observables are correlated—especially on small scales where non-Gaussian mode coupling and halo physics dominate.[^raw]

The formalism combines the Tinker et al. (2008) halo mass function, first- and second-order halo biases (plus non-local bias and galaxy shot noise in the halo-galaxy-galaxy bispectrum), the Navarro-Frenk-White (NFW) density profile, and a four-parameter halo occupation distribution (HOD) model.[^raw] A central contribution is a unified derivation of super-sample covariance (SSC) across cluster counts, galaxy clustering, and their cross-covariance, demonstrating that the SSC joint covariance matrix is positive semi-definite and obeys Cauchy-Schwarz correlation bounds.[^raw]

Finally, the paper constructs the joint covariance matrix with multipole interpolation and binning, and uses a Fisher matrix analysis (assuming a flat $w$CDM extension for dark energy alongside HOD parameters) to assess the cosmological and astrophysical constraining power of combining the two probes with and without cross-covariance.[^raw]

## Key Claims & Measurements
- **Fiducial cosmological model:** Adopts a flat $\Lambda$CDM cosmology with $\Omega_b h^2 = 0.022$, $\Omega_{\rm cdm} h^2 = 0.12$, $h = 0.67$, $n_s = 0.962$, and $\sigma_8 = 0.834$, using the Eisenstein & Hu (1997) parametrization for the linear matter power spectrum (and extending to flat $w$CDM for dark energy sensitivity).[^raw]
- **Fiducial HOD parametrization:** Uses a 4-parameter HOD with central-galaxy threshold $M_{\rm min} = 10^{12.2}\,M_\odot$, transition width $\sigma_{\log M} = 0.2$, satellite mass scale $M_{\rm sat} = 10^{13.2}\,M_\odot$, and satellite power-law slope $\alpha_{\rm sat} = 1.3$.[^raw]
- **Cluster counts covariance binning:** Evaluates cluster number counts across 3 mass bins of width $\Delta \log M = 0.5$ spanning $10^{14}\,M_\odot$ to $10^{15.5}\,M_\odot$ and 9 redshift bins of width $\Delta z = 0.1$ spanning $z = 0.1$ to $1.0$.[^raw]
- **2-halo cluster counts correlation structure:** The 2-halo covariance couples distinct mass and redshift bins; cross-covariance between neighbouring redshift bins is negative due to the behaviour of $\sigma_{\rm proj}^2(z_1, z_2)$, and off-diagonality increases at lower redshift where non-linear effects are stronger.[^raw]
- **Positive semi-definiteness of SSC:** Because $\sigma_{\rm proj}^2(z_1, z_2)$ is positively separable, the SSC joint covariance matrix is positive semi-definite and satisfies Cauchy-Schwarz inequalities ensuring all normalized off-diagonal correlation elements are $\le 1$.[^raw]
- **Near-degeneracy of $C_\ell^{\rm gal}$ in the SSC regime:** Multipoles of the galaxy angular power spectrum are nearly 100% correlated when SSC dominates, producing near-zero eigenvalues and large condition numbers that require numerical regularization (such as Principal Component Analysis, PCA).[^raw]
- **Effect of multipole binning:** Binning $C_\ell^{\rm gal}$ across $30 \le \ell \le 300$ with constant width $\Delta \ell = 30$ and weight $w_\ell = \ell$ increases the off-diagonality of the correlation matrix, because Gaussian diagonal variance decreases as $\mathrm{Var}(C_b) \sim \mathrm{Var}(C_{\ell_{\rm cent}})/\Delta\ell$ while non-Gaussian terms (including SSC) decrease much more slowly.[^raw]

## Key Equations & Formalism
- **Joint data vector and covariance matrix:**
  $$X = \begin{pmatrix} N_{\rm cl} \\ C_\ell^{\rm gal} \end{pmatrix}, \qquad \mathrm{Cov}(\hat{X}, \hat{X}) = \begin{pmatrix} \mathrm{Cov}(\hat{N}_{\rm cl}, \hat{N}_{\rm cl}) & \mathrm{Cov}(\hat{C}_\ell^{\rm gal}, \hat{N}_{\rm cl}) \\ \mathrm{Cov}(\hat{N}_{\rm cl}, \hat{C}_\ell^{\rm gal}) & \mathrm{Cov}(\hat{C}_\ell^{\rm gal}, \hat{C}_\ell^{\rm gal}) \end{pmatrix}$$
  where $N_{\rm cl}$ is the full-sky cluster count per unit solid angle in a mass and redshift bin and $C_\ell^{\rm gal}$ is the galaxy angular power spectrum in a redshift bin.[^raw]
- **2-halo cluster counts covariance (SSC form):**
  $$\mathrm{Cov}_{\rm 2h}\left(\hat{N}_{\rm cl}(i_M, i_z), \hat{N}_{\rm cl}(j_M, j_z)\right) = \int \mathrm{d}V_{12} \, \frac{\partial n_h}{\partial \delta_b}(i_M, z_1) \, \frac{\partial n_h}{\partial \delta_b}(j_M, z_2) \, \sigma_{\rm proj}^2(z_1, z_2)$$
  where $\frac{\partial n_h}{\partial \delta_b}(i_M, z) \equiv \int_{M \in {\rm bin}(i_M)} \mathrm{d}M \, \frac{\mathrm{d}n_h}{\mathrm{d}M} \, b_1(M, z)$ and $\sigma_{\rm proj}^2(z_1, z_2) = \frac{1}{2\pi^2}\int k^2\,\mathrm{d}k \, j_0(k r_1) j_0(k r_2) P_{\rm lin}(k \mid z_{12})$.[^raw]
- **Galaxy angular power spectrum (Limber approximation and Halo Model):**
  $$\bar{C}_\ell^{\rm gal}(i_z, j_z) \simeq \frac{\delta_{i_z, j_z}}{\Delta N_{\rm gal}(i_z)^2} \int \mathrm{d}V \, \overline{n}_{\rm gal}(z)^2 \, P_{\rm gal}(k_\ell \mid z), \qquad P_{\rm gal}(k \mid z_{12}) = P_{\rm gal}^{\rm 2h} + P_{\rm gal}^{\rm 1h} + P_{\rm gal}^{\rm shot}$$
  where $k_\ell = (\ell + 1/2)/r(z)$, $\overline{n}_{\rm gal}(z)$ is the 3D mean galaxy density, and $\Delta N_{\rm gal}(i_z)$ is the mean number of galaxies per steradian in bin $i_z$.[^raw]
- **Super-sample cross-covariance between cluster counts and galaxy clustering:**
  $$\mathrm{Cov}_{\rm SSC}\left(N_{\rm cl}(i_M, i_z), C_\ell^{\rm gal}(j_z)\right) = \int \mathrm{d}V_{12} \, \frac{\overline{n}_{\rm gal}(z_2)^2}{\Delta N_{\rm gal}(j_z)^2} \, \frac{\partial n_h(i_M, z_1)}{\partial \delta_b} \, \frac{\partial P_{\rm gal}(k_\ell, z_2)}{\partial \delta_b} \, \sigma_{\rm proj}^2(z_1, z_2)$$
  with analogous expressions for the SSC auto-covariances $\mathrm{Cov}_{\rm SSC}(N_{\rm cl}, N_{\rm cl})$ and $\mathrm{Cov}_{\rm SSC}(C_\ell^{\rm gal}, C_\ell^{\rm gal})$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $N_{\rm cl}(i_M, i_z)$ | Cluster number counts per solid angle in mass bin $i_M$ and redshift bin $i_z$ | $\mathrm{sr}^{-1}$ |
| $C_\ell^{\rm gal}(i_z, j_z)$ | Galaxy angular power spectrum between redshift bins $i_z$ and $j_z$ | $\mathrm{sr}$ (dimensionless contrast) |
| $\mathrm{d}n_h / \mathrm{d}M$ | Halo mass function (comoving number density per unit mass) | $h^3\,\mathrm{Mpc}^{-3}\,M_\odot^{-1}$ |
| $u(r \mid M)$ | Normalized halo density profile ($\rho(r \mid M)/M$, NFW) | $\mathrm{Mpc}^{-3}$ |
| $b_1(M, z), b_2(M, z)$ | First- and second-order local halo bias parameters | dimensionless |
| $\langle N_{\rm cen} \rangle, \langle N_{\rm sat} \rangle$ | Mean central and satellite galaxy occupation numbers | dimensionless |
| $\mathrm{d}V$ | Comoving volume element per unit solid angle, $r^2(z)(\mathrm{d}r/\mathrm{d}z)\,\mathrm{d}z$ | $\mathrm{Mpc}^3\,\mathrm{sr}^{-1}$ |
| $\sigma_{\rm proj}^2(z_1, z_2)$ | Projected linear density variance kernel between redshifts $z_1$ and $z_2$ | dimensionless |
| $\delta_b$ | Long-wavelength background matter density perturbation | dimensionless |
| $\overline{n}_{\rm gal}(z)$ | Mean 3D galaxy number density at redshift $z$ | $\mathrm{Mpc}^{-3}$ |
| $\Delta N_{\rm gal}(i_z)$ | Mean number of galaxies per steradian in redshift bin $i_z$ | $\mathrm{sr}^{-1}$ |
| $k_\ell$ | Limber-approximated comoving wavenumber, $(\ell + 1/2)/r(z)$ | $\mathrm{Mpc}^{-1}$ |

## Data, Mocks & Tools Used
- Theoretical halo-model and Fisher-matrix study motivated by wide-field galaxy surveys such as [Dark Energy Survey (DES)](../entities/des.md) and [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md); no observational catalog or $N$-body simulation run is directly analyzed in the provided text.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Wide-field imaging survey motivating the joint analysis of cluster counts and galaxy clustering.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Cited for galaxy correlation function measurements constraining cosmological parameters and structure formation.[^raw]

## Concepts Covered
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Models binned cluster number counts $N_{\rm cl}(i_M, i_z)$ and their 1-halo (Poisson) and 2-halo (sample-variance) covariance.[^raw]
- [Halo model](../concepts/halo-model.md) — Core theoretical framework used to compute 1-halo, 2-halo, shot-noise, and bispectrum contributions to the joint covariance.[^raw]
- [Halo mass function](../concepts/halo-mass-function.md) — Uses the Tinker et al. (2008) mass function as the sole ingredient for mean cluster counts and a weight in galaxy clustering.[^raw]
- [Halo occupation distribution](../concepts/halo-occupation-distribution.md) — Uses a 4-parameter central + satellite HOD to populate dark matter halos with galaxies.[^raw]
- [Navarro-Frenk-White (NFW) density profile](../concepts/nfw-profile.md) — Adopted for the spatial distribution of satellite galaxies within dark matter halos.[^raw]
- [Covariance estimation](../concepts/covariance-estimation.md) — Derives auto-covariance, cross-covariance, super-sample covariance, multipole-binned covariance, and Fisher matrix forecasts.[^raw]
- [Dark energy equation of state](../concepts/dark-energy-equation-of-state.md) — Studies sensitivity of combined cluster counts and galaxy clustering to $w$ in a flat $w$CDM model.[^raw]
- [Cosmic shear](../concepts/cosmic-shear.md) — Discussed in relation to prior super-sample covariance mitigation studies combining cluster counts with weak lensing.[^raw]

## Limitations & Caveats
- Assumes an idealized full-sky survey ($\Omega_S = 4\pi$).[^raw]
- Assumes 100% purity and completeness for cluster detection as well as exact cluster mass and redshift measurements; mass-observable scatter, catalogue purity/completeness, and photometric redshift errors are deferred to future work.[^raw]
- Truncates the local halo bias expansion at second order, neglecting higher-order bias terms.[^raw]
- Neglects galaxy sample selection effects in the HOD prescription.[^raw]
- Normalizes the projected galaxy density contrast by the theoretical average $\overline{n}_{\rm gal}$ rather than the empirical survey average to avoid ratio-of-estimators bias.[^raw]
- Deep in the SSC-dominated regime, the galaxy power spectrum covariance can have near-zero eigenvalues and ill-conditioned matrices requiring numerical regularization such as PCA.[^raw]

## Key Figures
- `Clgal_mf-Tink200_wf-0.png` — Galaxy angular power spectrum $C_\ell^{\rm gal}$ computed with the Tinker et al. (2008) mass function.[^raw]
- `CovCl-cosmocase_mf-Tink200_wf-0.png` — Correlation matrix of the galaxy power spectrum in 9 redshift bins at 8 multipoles between $\ell_{\rm min}=30$ and $\ell_{\rm max}=300$.[^raw]
- `CovCl-lfull-cosmocase_mf-Tink200_wf-0.png` — Interpolated galaxy power spectrum correlation matrix across all multipoles in $30 \le \ell \le 300$.[^raw]
- `CovCl-lbin-cosmocase_mf-Tink200_wf-0.png` — Binned galaxy power spectrum correlation matrix with constant multipole width $\Delta \ell = 30$.[^raw]
- `Cl-covmat-binned-cosmocase_mf-Tink200_wf-0.png` — Binned galaxy angular power spectrum covariance matrix for the cosmological parameter case.[^raw]
- `CrossCov-highzlowM_mf-Tink200_wf-0.png` — Cross-covariance between cluster counts and $C_\ell^{\rm gal}$ in the high-redshift, low-mass regime.[^raw]
- `CrossCov-lowzhighM_mf-Tink200_wf-0.png` — Cross-covariance between cluster counts and $C_\ell^{\rm gal}$ in the low-redshift, high-mass regime.[^raw]
- `CrossCov-lowzlowM_mf-Tink200_wf-0.png` — Cross-covariance between cluster counts and $C_\ell^{\rm gal}$ in the low-redshift, low-mass regime.[^raw]
- `Joint-covmat-binned-cosmocase_mf-Tink200_wf-0.png` — Binned joint covariance matrix for cluster counts and $C_\ell^{\rm gal}$ (cosmology case).[^raw]
- `Joint-covmat-binned-HODcase_mf-Tink200_wf-0.png` — Binned joint covariance matrix for cluster counts and $C_\ell^{\rm gal}$ (HOD case).[^raw]
- `Joint-covmat-binned-ongterms-cosmocase_mf-Tink200_wf-0.png` — Binned joint covariance matrix highlighting non-Gaussian terms (cosmology case).[^raw]
- `Fisher-cosmo-binned-cosmocase_mf-Tink200_wf-0.png` — Fisher forecast constraints on cosmological parameters in the cosmology-scale setup.[^raw]
- `Fisher-cosmo-binned-HODcase_mf-Tink200_wf-0.png` — Fisher forecast constraints on cosmological parameters in the HOD-scale setup.[^raw]
- `Fisher-HOD-binned-cosmocase_mf-Tink200_wf-0.png` — Fisher forecast constraints on HOD parameters in the cosmology-scale setup.[^raw]
- `Fisher-HOD-binned-HODcase_mf-Tink200_wf-0.png` — Fisher forecast constraints on HOD parameters in the HOD-scale setup.[^raw]

[^raw]: Lacasa, Fabien (2016). "Combining cluster number counts and galaxy clustering." 2016JCAP...08..005L.
