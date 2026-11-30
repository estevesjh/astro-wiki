---
type: Source
title: "CMB lensing from Planck PR4 maps"
description: "Reconstructs the CMB lensing potential from Planck PR4 (NPIPE) maps using joint temperature-polarization Wiener filtering and inhomogeneous convergence filtering, achieving the tightest CMB lensing power spectrum constraint to date."
tags: ["cosmology", "cmb-lensing", "planck-pr4"]
aliases: ["2022JCAP...09..039C", "2206.07773"]
bibcode: "2022JCAP...09..039C"
arxiv: "2206.07773"
doi: "10.1088/1475-7516/2022/09/039"
year: 2022
first_author: "Carron, Julien"
journal: "JCAP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:11:57Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022JCAP...09..039C"
sources:
  - id: "raw"
    resource: "../../raw/2022JCAP...09..039C"
    title: "CMB lensing from Planck PR4 maps"
    author: "human:carron"
    last_modified: "2022-01-01T00:00:00Z"
---

# Carron (2022): CMB lensing from Planck PR4 maps

## Summary
Carron, Mirmelstein, & Lewis (2022) present an updated full-sky Cosmic Microwave Background (CMB) lensing reconstruction using the [Planck Collaboration](../entities/planck.md) PR4 (NPIPE) data release, which incorporates ${\sim}8\%$ additional measurement time from satellite repointing manoeuvres and improved low-level map-making.[^raw] Because PR4 did not include **SMICA** (`entities/smica`, candidate) foreground-cleaned maps at the time of analysis, the authors construct their own foreground-cleaned temperature and polarization maps by rescaling the 2018 SMICA harmonic weights to the NPIPE frequency transfer functions and build matching inhomogeneous pixel-noise variance maps from NPIPE channel covariances.[^raw]

To extract more signal-to-noise than the Planck 2018 (PR3) analysis, the pipeline introduces a Generalized Minimum Variance (GMV) quadratic estimator that jointly Wiener-filters temperature and polarization ($T, E, B$) with inhomogeneous pixel noise, followed by a post-processing $\kappa$-filtering step that Wiener-filters the convergence map across 64 sky patches based on local reconstruction noise.[^raw] Combined with 600 end-to-end Monte Carlo simulations (twice as many as PR3) and a realization-dependent covariance matrix, these improvements yield a scale-dependent signal-to-noise gain of up to ${\sim}20\%$, tightening both lensing-only and lensing + BAO cosmological parameter constraints in $\Lambda$CDM.[^raw]

## Key Claims & Measurements
- **Lensing amplitude:** Constrains the CMB-marginalized lensing power spectrum amplitude relative to the Planck 2018 best-fit to $1.004 \pm 0.024$ (68% limits), improving reconstruction signal-to-noise by up to ${\sim}20\%$ over PR3.[^raw]
- **Polarization-only constraint:** Planck PR4 polarized maps alone constrain the lensing power spectrum amplitude to $7\%$, with parameter errors reduced by a factor of $2$–$3$ relative to homogeneous filtering.[^raw]
- **Lensing-only $\Lambda$CDM constraint:** With BBN prior $\Omega_{\mathrm{b}} h^2 = 0.02233 \pm 0.00036$, $n_s = 0.96 \pm 0.02$, and $0.4 < h < 1$, PR4 CMB lensing alone gives $\sigma_8 \Omega_{\mathrm{m}}^{0.25} = 0.599 \pm 0.016$ (compared to $0.589 \pm 0.020$ in PR3; $0.596 \pm 0.017$ without $\kappa$-filtering; $0.618 \pm 0.076$ for polarization-only).[^raw]
- **Lensing + BAO constraints:** Combining PR4 lensing with 6dFGS, SDSS DR7, and eBOSS DR12+DR16 LRG BAO yields $\sigma_8 = 0.814 \pm 0.016$, $H_0 = 68.14^{+0.99}_{-1.10}\text{ km s}^{-1}\text{ Mpc}^{-1}$ ($68.1^{+1.0}_{-1.1}\text{ km s}^{-1}\text{ Mpc}^{-1}$ in abstract), $\Omega_{\mathrm{m}} = 0.313^{+0.014}_{-0.016}$, and $S_8 \equiv \sigma_8 (\Omega_{\mathrm{m}}/0.3)^{0.5} = 0.831 \pm 0.029$ (shifted upward from $0.815 \pm 0.036$ in PR3).[^raw]
- **Lensing + BAO + PR4 CMB:** Combining PR4 lensing, BAO, and the PR4 `CamSpec` high-$\ell$ + PR3 low-$\ell$ TT/EE likelihoods gives $\sigma_8 = 0.8072 \pm 0.0054$, $H_0 = 67.41 \pm 0.39\text{ km s}^{-1}\text{ Mpc}^{-1}$, and $\Omega_{\mathrm{m}} = 0.3130 \pm 0.0053$, tightening errors by ${\sim}15$–$25\%$ relative to Planck 2018.[^raw]
- **Neutrino mass upper bound:** Extending $\Lambda$CDM to varying total neutrino mass gives $\sum m_\nu < 0.133\text{ eV}$ (95% CL) for PR4 + BAO + PR4 CMB, and $\sum m_\nu < 2.23\text{ eV}$ (95% CL) for PR4 lensing + BAO alone.[^raw]
- **Pipeline error-budget breakdown:** Joint $T/E/B$ GMV filtering reduces MV bandpower errors by ${\sim}3\%$, $\kappa$-filtering improves errors by ${\sim}7\%$ near the lensing peak at $L \sim 30$, and inhomogeneous CMB Wiener filtering brings the total GMV improvement to ${\sim}10\%$.[^raw]

## Key Equations & Formalism
- **Joint CMB Wiener filtering (GMV input):**
  $$\begin{pmatrix} T^{\mathrm{WF}} \\ E^{\mathrm{WF}} \\ B^{\mathrm{WF}} \end{pmatrix} \equiv C^{\mathrm{fid}} \mathcal{T}^\dagger \left[\mathcal{T} C^{\mathrm{fid}} \mathcal{T}^\dagger + N\right]^{-1} \begin{pmatrix} T^{\mathrm{dat}} \\ Q^{\mathrm{dat}} \\ U^{\mathrm{dat}} \end{pmatrix}$$
  where $\mathcal{T}$ is the fiducial transfer function (including the $5'$ beam and pixel window), $C^{\mathrm{fid}}$ is the fiducial lensed CMB covariance matrix (FFP10 cosmology), and $N$ is the inhomogeneous pixel-space Stokes noise matrix.[^raw]
- **Mean-field-subtracted convergence quadratic estimator:**
  $$\frac{1}{2} L(L + 1) \hat{g}_{LM}^{\kappa} \equiv \left(\hat{g}_{LM}^{\phi} - \langle \hat{g}_{LM}^{\phi} \rangle_{\mathrm{MC}}\right)$$
  where $\hat{g}_{LM}^{\phi}$ is the unnormalized lensing potential quadratic estimator constructed from filtered multipoles $100 \le \ell \le 2048$.[^raw]
- **Patch-based $\kappa$-filtering estimator:**
  $$\hat{\kappa}^{\mathrm{WF}} \equiv C^{\kappa\kappa}_{\mathrm{fid}} \left[C^{\kappa\kappa}_{\mathrm{fid}} + N^\kappa_{0,\mathrm{eff}}\right]^{-1} \left(\mathcal{R}_{\mathrm{eff}}^{\kappa}\right)^{-1} \hat{g}^{\kappa}$$
  where $N^\kappa_{0,\mathrm{eff}}$ and $\mathcal{R}_{\mathrm{eff}}^{\kappa}$ are the effective reconstruction noise and response evaluated across 64 homogeneous noise patches (averaged over $8 \le L \le 100$).[^raw]
- **Cross-spectrum and effective sky fraction:**
  $$C_L^{\hat{\kappa}\hat{\kappa}} \equiv \frac{1}{(2L+1) f_{A,L}} \sum_{M=-L}^{L} \hat{\kappa}^{\mathrm{WF}}_{1,LM} \hat{\kappa}^{\mathrm{WF},*}_{2,LM}, \qquad f_{A,L} \equiv \sum_{\mathrm{patches}\, p} f_p \left(w_L^p\right)^2$$
  where $\hat{\kappa}_1, \hat{\kappa}_2$ use non-overlapping MC subsets for mean-field subtraction, $f_p$ is patch sky area, and $w_L^p = \frac{C_{L,\mathrm{fid}}^{\kappa\kappa}}{C_{L,\mathrm{fid}}^{\kappa\kappa} + N_{0,\mathrm{eff}}^{\kappa,p}} \frac{\mathcal{R}_L^{\kappa,p}}{\mathcal{R}_{\mathrm{eff}}^{\kappa,p}}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $T, Q, U$ | Observed Stokes temperature and linear polarization maps | $\mu\mathrm{K}$ |
| $E, B$ | CMB $E$-mode and $B$-mode polarization harmonics | $\mu\mathrm{K}$ |
| $\ell, m$ | CMB temperature/polarization spherical harmonic multipoles | dimensionless; $100 \le \ell \le 2048$ in QEs |
| $L, M$ | Lensing reconstruction spherical harmonic multipoles | dimensionless |
| $\phi_{LM}, \kappa_{LM}$ | Lensing potential and convergence, $\kappa_{LM} = \frac{1}{2}L(L+1)\phi_{LM}$ | dimensionless |
| $\mathcal{T}$ | Fiducial beam and pixel-window transfer function | dimensionless |
| $C^{\mathrm{fid}}$ | Fiducial lensed CMB power spectra matrix (FFP10) | $\mu\mathrm{K}^2$ |
| $N$ | Real-space inhomogeneous Stokes pixel noise covariance | $\mu\mathrm{K}^2$ |
| $\hat{g}^{\phi}_{LM}, \hat{g}^{\kappa}_{LM}$ | Unnormalized quadratic estimators for $\phi$ and $\kappa$ | dimensionless |
| $N_{0,\mathrm{eff}}^\kappa, \mathcal{R}_{\mathrm{eff}}^\kappa$ | Patch-averaged lensing reconstruction noise and response | dimensionless; averaged over $8 \le L \le 100$ |
| $f_{A,L}$ | Scale-dependent effective sky fraction after $\kappa$-filtering | dimensionless |
| $\sigma_8 \Omega_{\mathrm{m}}^{0.25}$ | Best-constrained CMB lensing parameter combination | dimensionless |
| $S_8$ | Weak-lensing amplitude parameter, $\sigma_8 (\Omega_{\mathrm{m}}/0.3)^{0.5}$ | dimensionless |
| $\sum m_\nu$ | Sum of active neutrino masses | $\mathrm{eV}$ |

## Data, Mocks & Tools Used
- [Planck Collaboration](../entities/planck.md) — PR4 (NPIPE) full-mission and A/B split frequency maps plus 600 end-to-end FFP10 + Commander foreground simulations.[^raw]
- **SMICA** (`entities/smica`, candidate) — Rescaled 2018 harmonic weights applied to NPIPE frequency maps for foreground cleaning in temperature and polarization.[^raw]
- **SEVEM** (`entities/sevem`, candidate) — Alternative PR4 component-separation pipeline compared against SMICA in polarization.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS DR7 BAO measurements combined with PR4 lensing.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — eBOSS DR12+DR16 LRG angular and radial BAO measurements.[^raw]
- **6dF Galaxy Survey** (`entities/6dfgs`, candidate) — Low-redshift BAO measurements included in lensing + BAO chains.[^raw]
- [HEALPix / healpy](../entities/healpix.md) — Pixelization and spherical harmonic transforms for CMB and lensing maps.[^raw]
- [Cobaya](../entities/cobaya.md) — Likelihood distribution format for the released PR4 lensing likelihoods.[^raw]

## Entities Mentioned
- [Planck Collaboration](../entities/planck.md) — Primary CMB satellite dataset (PR3 and PR4/NPIPE releases).[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Source of DR7 BAO likelihood.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — Source of DR12+DR16 LRG BAO likelihoods.[^raw]
- [Simons Observatory](../entities/simons-observatory.md) — Future CMB experiment cited for larger expected GMV gains (${\sim}10\%$).[^raw]
- **6dF Galaxy Survey** (`entities/6dfgs`, candidate) — BAO dataset used in parameter combinations.[^raw]
- **SMICA** (`entities/smica`, candidate) — Harmonic-space component-separation method.[^raw]
- **SEVEM** (`entities/sevem`, candidate) — Template-based component-separation method.[^raw]
- [HEALPix / healpy](../entities/healpix.md) — Spherical sky pixelization framework.[^raw]
- [Cobaya](../entities/cobaya.md) — Cosmological parameter sampling and likelihood framework.[^raw]

## Concepts Covered
- [CMB Lensing](../concepts/cmb-lensing.md) — Core observable: full-sky gravitational lensing potential reconstruction and power spectrum measurement.[^raw]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Low-redshift geometric probe used to break the $\sigma_8$–$H_0$–$\Omega_{\mathrm{m}}$ lensing degeneracy.[^raw]
- [$S_8$ / $\sigma_8$ Tension](../concepts/s8-tension.md) — Evaluates $S_8 = 0.831 \pm 0.029$ from PR4 lensing + BAO.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Realization-dependent covariance matrix accounting for sky noise inhomogeneity.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Posterior parameter estimation from lensing, BAO, and CMB likelihoods.[^raw]

## Limitations & Caveats
- A few-percent power mismatch remains between data and simulations in temperature at $\ell \sim 2000$ due to residual foregrounds, requiring an empirical Gaussian noise addition that mainly affects the lowest even lensing multipoles where the mean-field is strongest.[^raw]
- Non-linearities in NPIPE data processing prevent complete independence of CMB, noise, and foreground components across simulations, though the common component after cleaning is very small.[^raw]
- The $1\sigma$ downward shift in the lensing spectrum peak relative to PR3 is plausibly unexpected at the $3\sigma$ level under statistical errors alone, while the broad low-power region of lensing curl at $264 \le L \le 901$ ($2.9\sigma$ in PR3) persists and is largely excluded by the conservative likelihood multipole range.[^raw]
- Rescaling 2018 SMICA weights instead of re-optimizing them on NPIPE may slightly reduce foreground suppression, though CIB bias remains negligible (${\sim}0.1\%$).[^raw]

## Key Figures
- `fgs.pdf` — Foreground model at $143\text{ GHz}$, SMICA-weighted residuals (showing slight point-source leakage and zodiacal dust bands), and difference relative to the PR4 simulation average.[^raw]
- `N0map.pdf` — Large-scale effective lensing convergence reconstruction noise variance map $N^\kappa_{0,\mathrm{eff}}$ averaged over $8 \le L \le 100$.[^raw]
- `sigma8om_with_BAO_and_PR4CMB.pdf` — $\sigma_8$–$H_0$–$\Omega_{\mathrm{m}}$ degeneracy tube and $\sigma_8$–$\Omega_{\mathrm{m}}$ contours comparing PR4 (with and without $\kappa$-filtering), PR3, BAO, and PR4 CMB combinations.[^raw]
- `TTvariations.pdf` — Temperature lensing reconstruction consistency variations (including point-source mask checks).[^raw]
- `verylowLs.pdf` — Behaviour of the lensing reconstruction at very low multipoles where the mean-field is strongest.[^raw]
- `4d_plot_npipe_kfilt_updated.pdf` — Extracted figure file in raw directory.[^raw]
- `ISWlensing.pdf` — Extracted figure file in raw directory.[^raw]
- `N0s.pdf` — Extracted figure file in raw directory.[^raw]
- `cppcomp22018.pdf` — Extracted figure file in raw directory.[^raw]
- `xttcomp.pdf` — Extracted figure file in raw directory.[^raw]

[^raw]: Carron, Julien (2022). "CMB lensing from Planck PR4 maps." 2022JCAP...09..039C.
