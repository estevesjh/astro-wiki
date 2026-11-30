---
type: Source
title: "Full-sky Gravitational Lensing Simulation for Large-area Galaxy Surveys and Cosmic Microwave Background Experiments"
description: "Presents 108 full-sky multiple-lens-plane ray-tracing gravitational lensing simulations—including cosmic shear maps, dark matter halo catalogs, and lensed CMB maps with post-Born corrections—generated from nested cosmological N-body simulations."
tags: ["weak-lensing", "simulations", "cmb-lensing"]
aliases: ["2017ApJ...850...24T", "1706.01472"]
bibcode: "2017ApJ...850...24T"
arxiv: "1706.01472"
doi: "10.3847/1538-4357/aa943d"
year: 2017
first_author: "Takahashi, Ryuichi"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:57:46Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017ApJ...850...24T"
sources:
  - id: "raw"
    resource: "../../raw/2017ApJ...850...24T"
    title: "Full-sky Gravitational Lensing Simulation for Large-area Galaxy Surveys and Cosmic Microwave Background Experiments"
    author: "human:takahashi"
    last_modified: "2017-01-01T00:00:00Z"
---

# Takahashi (2017): Full-sky Gravitational Lensing Simulation for Large-area Galaxy Surveys and Cosmic Microwave Background Experiments

## Summary
Takahashi et al. (2017) present a suite of 108 full-sky gravitational lensing simulations constructed via multiple-lens-plane ray-tracing through high-resolution cosmological $N$-body simulations.[^raw] The simulations are built from 14 nested cubic boxes with side lengths $L = 450$ to $6300 \, h^{-1}\mathrm{Mpc}$ (in steps of $450 \, h^{-1}\mathrm{Mpc}$), with six independent $2048^3$-particle realizations per box size and 18 observer positions per box.[^raw] Spherical lens shells of thickness $\Delta r = 150 \, h^{-1}\mathrm{Mpc}$ are constructed around the observer up to $z = 7.1$, extended to the last scattering surface ($z = 1100$) using Gaussian surface-density fluctuations from the linear matter power spectrum.[^raw]

Using the `GRayTrix` ray-tracing code on `HEALPix` grids ($N_{\rm side} = 4096, 8192$, and a single $16384$ run), the suite provides full-sky convergence $\kappa$, shear $\gamma_{1,2}$, and rotation $\omega$ maps at $150 \, h^{-1}\mathrm{Mpc}$ comoving intervals from $z = 0.051$ to $z = 5.3$, alongside lensed cosmic microwave background (CMB) temperature and polarization maps at $z = 1100$ that incorporate post-Born corrections from multiple light deflections.[^raw] Dark matter halo catalogs resolved down to SDSS CMASS and luminous red galaxy (LRG) host halo masses are extracted from the same underlying density fields, enabling joint covariance and cross-correlation studies across cosmic shear, galaxy-galaxy lensing, cluster-galaxy lensing, and CMB lensing.[^raw]

## Key Claims & Measurements
- **Simulation ensemble size:** 108 full-sky realizations ($6$ $N$-body boxes $\times$ $18$ observer positions) are generated for $N_{\rm side} = 4096$ ($0.86$ arcmin pixels) and $N_{\rm side} = 8192$ ($0.43$ arcmin pixels), plus 1 realization up to $z = 5.3$ at $N_{\rm side} = 16384$ ($0.21$ arcmin pixels).[^raw]
- **Cosmological model:** Standard $\Lambda$CDM consistent with WMAP 9-year results, with $\Omega_{\rm cdm} = 0.233$, $\Omega_{\rm b} = 0.046$, $\Omega_{\rm m} = 0.279$, $\Omega_\Lambda = 0.721$, $h = 0.7$, $\sigma_8 = 0.82$, and $n_{\rm s} = 0.97$.[^raw]
- **$N$-body resolution:** $2048^3$ dark-matter-only particles per box, with particle masses ranging from $8.2 \times 10^8 \, h^{-1}M_\odot$ ($L = 450 \, h^{-1}\mathrm{Mpc}$) to $2.3 \times 10^{12} \, h^{-1}M_\odot$ ($L = 6300 \, h^{-1}\mathrm{Mpc}$), minimum halo masses of $50\times$ the particle mass ($4.1 \times 10^{10}$ to $1.1 \times 10^{14} \, h^{-1}M_\odot$), and softening lengths set to $4\%$ of the mean particle separation ($8$ to $108 \, h^{-1}\mathrm{kpc}$).[^raw]
- **Matter power spectrum accuracy:** Averaged across the 6 realizations, the 3D matter power spectra agree with the revised Halofit prediction within $5\%$ ($10\%$) for $k < 5 \, (6) \, h\mathrm{Mpc}^{-1}$ at $z < 1$, $k < 0.8 \, (1) \, h\mathrm{Mpc}^{-1}$ at $z < 3$, and $k < 0.5 \, (0.7) \, h\mathrm{Mpc}^{-1}$ at $z < 7$.[^raw]
- **Angular power spectrum accuracy:** The simulated angular power spectra of cosmic shear and CMB temperature/polarization anisotropies agree with theoretical predictions within $5\%$ up to $\ell = 3000$ (corresponding to angular scales $\theta > 0.5$ arcmin).[^raw]
- **HSC mock yield & covariance precision:** Taking $20$ non-overlapping $\sim 1400 \, \mathrm{deg}^2$ Subaru HSC survey regions from each full-sky map yields $\sim 2000$ mock HSC catalogs across the 108 realizations, enabling covariance matrix estimation with $\sim (2000/2)^{-1/2} \simeq 3\%$ statistical precision.[^raw]
- **Regional independence:** Dividing the full sky into $48$ equal-area regions ($\Omega_{\rm W} = 4\pi/48$) yields effectively mutually independent subsamples for cosmic shear and halo-galaxy lensing covariance estimation.[^raw]

## Key Equations & Formalism
- **Lensing Jacobian matrix** evolved along the light-ray path in multiple-lens-plane ray-tracing:
  $$A = \begin{pmatrix} 1-\kappa-\gamma_1 & -\gamma_2-\omega \\ -\gamma_2+\omega & 1-\kappa+\gamma_1 \end{pmatrix}$$
  where $\kappa$ is the convergence, $\gamma_1$ and $\gamma_2$ are the shear components, and $\omega$ is the rotation (arising from post-Born lens-lens coupling).[^raw]
- **Gaussian variance of the shear correlation functions** $\xi_\pm^\gamma(\theta)$ on a survey area $\Omega_{\rm W}$:
  $$\left[ \Delta \xi_{\pm ({\rm Gauss})}^\gamma(\theta) \right]^2 = \frac{2}{\Omega_{\rm W}} \sum_{\ell=2}^{\infty} \left[ \left( C_\ell^{\gamma ({\rm E})} \right)^2 + \left( C_\ell^{\gamma ({\rm B})} \right)^2 \right] \left[ {}_2Y_{\ell \mp 2}(\theta,0) \right]^2$$
  where $C_\ell^{\gamma ({\rm E})}$ and $C_\ell^{\gamma ({\rm B})}$ are the E- and B-mode shear angular power spectra and ${}_2Y_{\ell \mp 2}$ are spin-2 spherical harmonics.[^raw]
- **Non-Gaussian variance scaling** of the shear correlation functions:
  $$\left[ \Delta \xi_\pm^\gamma(\theta) \right]^2 = F_\pm(\theta) \left[ \Delta \xi_{\pm ({\rm Gauss})}^\gamma(\theta) \right]^2$$
  where $F_\pm(\theta)$ captures non-Gaussian mode-coupling enhancement on small scales and approaches unity at large angular separations $\theta$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $L$ | Side length of the innermost cubic $N$-body box ($450 \, h^{-1}\mathrm{Mpc}$) | $h^{-1}\mathrm{Mpc}$ (comoving) |
| $\Delta r$ | Comoving radial thickness of each spherical lens shell ($150 \, h^{-1}\mathrm{Mpc}$) | $h^{-1}\mathrm{Mpc}$ (comoving) |
| $N_{\rm side}$ | `HEALPix` angular resolution parameter ($4096, 8192, 16384$) | dimensionless |
| $A$ | $2 \times 2$ gravitational lensing Jacobian matrix | dimensionless |
| $\kappa$ | Weak-lensing convergence | dimensionless |
| $\gamma_{1,2}$ | Weak-lensing shear components | dimensionless |
| $\omega$ | Post-Born lensing rotation | dimensionless |
| $z_{\rm s}$ | Source plane redshift | dimensionless |
| $\xi_\pm^\gamma(\theta)$ | Two-point shear correlation functions at angular separation $\theta$ | dimensionless |
| $C_\ell^{\gamma ({\rm E})}, C_\ell^{\gamma ({\rm B})}$ | E-mode and B-mode shear angular power spectra at multipole $\ell$ | dimensionless |
| $\Omega_{\rm W}$ | Survey solid angle ($4\pi/48$ for subdivided full-sky regions) | $\mathrm{sr}$ |
| $F_\pm(\theta)$ | Non-Gaussian variance enhancement factor for $\xi_\pm^\gamma(\theta)$ | dimensionless |

## Data, Mocks & Tools Used
- [2LPT](../entities/2lptic.md) — Generated initial conditions for the $2048^3$-particle cosmological $N$-body simulations.[^raw]
- [CAMB](../entities/camb.md) — Computed the initial linear matter power spectrum for initial condition generation.[^raw]
- [Gadget2](../entities/gadget2.md) — Evolved the dark-matter-only $N$-body simulations across all 14 box sizes.[^raw]
- [Halofit](../entities/halofit.md) — Provided revised theoretical nonlinear matter power spectra for $N$-body validation.[^raw]
- **GRayTrix** (`entities/graytrix`, candidate) — Performed multiple-lens-plane spherical ray-tracing to compute $\kappa$, $\gamma_{1,2}$, $\omega$, and lensed CMB deflection maps.[^raw]
- [HEALPix](../entities/healpix.md) — Provided equal-area spherical pixelization ($N_{\rm side} = 4096, 8192, 16384$) and spherical harmonic transforms (`map2alm`, `alm2map_der`).[^raw]
- **CALCLENS** (`entities/calclens`, candidate) — Referenced in acknowledgments for making its ray-tracing source program available.[^raw]

## Entities Mentioned
- [HSC](../entities/hsc.md) — Primary target weak-lensing survey ($\sim 1400 \, \mathrm{deg}^2$), yielding $\sim 2000$ non-overlapping mock survey realizations.[^raw]
- [SDSS](../entities/sdss.md) — Referenced for CMASS ($0.4 < z < 0.8$) and LRG ($z < 0.5$) halo mass ranges and cluster/galaxy-galaxy lensing covariance studies.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster catalog used in companion cluster-galaxy lensing covariance studies with these mocks.[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — Referenced as a $150 \, \mathrm{deg}^2$ weak-lensing survey benchmark.[^raw]
- [DES](../entities/des.md) — Referenced as an ongoing $5000 \, \mathrm{deg}^2$ southern-sky weak-lensing survey.[^raw]
- [KiDS](../entities/kids.md) — Referenced as an ongoing $1500 \, \mathrm{deg}^2$ southern-sky weak-lensing survey.[^raw]
- [Rubin/LSST](../entities/rubin-lsst.md) — Referenced as a future half-sky weak-lensing survey.[^raw]
- [Euclid](../entities/euclid.md) — Referenced as a future space-based weak-lensing survey.[^raw]
- [WFIRST](../entities/wfirst.md) — Referenced as a future space-based weak-lensing survey.[^raw]
- [WMAP](../entities/wmap.md) — Provided the 9-year $\Lambda$CDM cosmological parameters adopted in the simulations and first CMB lensing cross-correlation detection.[^raw]
- [Planck](../entities/planck.md) — Referenced for CMB lensing detection.[^raw]
- [ACT](../entities/act.md) — Referenced for CMB lensing detection.[^raw]
- [Simons Observatory](../entities/simons-observatory.md) — Referenced as a next-generation CMB experiment sensitive to nonlinear evolution and post-Born lensing.[^raw]
- [SPT-3G](../entities/spt-3g.md) — Referenced as a next-generation CMB experiment.[^raw]
- [CMB-S4](../entities/cmb-s4.md) — Referenced as a future CMB experiment targeting neutrino mass and post-Born lensing.[^raw]

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — Modeled via full-sky convergence/shear maps, angular power spectra, and non-Gaussian shear correlation covariances.[^raw]
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — Modeled via halo-galaxy convergence and tangential shear profiles using resolved dark matter halos.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — Modeled at $z_{\rm s} = 1100$ including post-Born corrections from multiple-lens-plane ray-tracing.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Primary scientific motivation: estimating non-Gaussian covariances and cross-covariances across surveys and probes.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Discussed as an omitted physical effect (AGN/supernova feedback suppressing intermediate-$k$ power and high-mass halo abundance).[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Motivated as a key science driver of cosmic shear and galaxy-galaxy lensing through distance-redshift and growth sensitivity.[^raw]

## Limitations & Caveats
- **Lens-shell radial discontinuity:** Taking three $150 \, h^{-1}\mathrm{Mpc}$ lens planes from each box makes the radial structure continuous over an effective thickness of $450 \, h^{-1}\mathrm{Mpc}$ rather than $150 \, h^{-1}\mathrm{Mpc}$, reducing shear power spectra/correlation functions by at most $5\%-10\%$ at $\theta = 10-10^3$ arcmin ($\ell = 10-100$) and increasing the CMB deflection-angle power spectrum by up to $70\%$ at $\ell = 2-10$.[^raw]
- **High-redshift directional shot noise:** Because particles start on a regular Cartesian grid and move little at high $z$, projecting them onto spherical shells creates noisy grid-aligned arcs along $\theta = \pi/2$ and $\phi = 0, \pi/2, \pi, 3\pi/2$, significantly affecting the convergence power spectrum (though not the deflection angle) at $z_{\rm s} = 1100$.[^raw]
- **Low-$z$ empty-beam & B-mode anomalies:** Convergence at $z_{\rm s} < 0.3$ can fall below the empty-beam minimum, and finite angular resolution induces slightly elevated shear B-modes (both negligible for most practical applications).[^raw]
- **Dark-matter-only physics:** The simulations neglect baryonic cooling, AGN/supernova feedback, and massive neutrino free-streaming.[^raw]
- **Sample size for large-area higher-order statistics:** While 108 realizations is the largest full-sky suite at publication, covariances for wide-area cross-correlations or three-/four-point statistics remain noisy without hybrid methods such as jackknife averaging.[^raw]

## Key Figures
- `fig2.eps` — Angular scales of the mean particle separation and softening length (upper panel) and particle number density per pixel at $N_{\rm side} = 8192$ (lower panel) as a function of lens-plane redshift $z = 0-3$.[^raw]
- `fig10.eps`, `fig11.eps`, `fig12.eps`, `fig13.eps`, `fig14.eps`, `fig15.eps`, `fig16.eps`, `fig17a.eps`, `fig17b.eps`, `fig18.eps`, `fig19a.eps`, `fig19b.eps`, `fig20.eps`, `fig21.eps` — Additional extracted figure files present in the raw directory (corresponding to the truncated middle sections of the manuscript).[^raw]

[^raw]: Takahashi, Ryuichi (2017). "Full-sky Gravitational Lensing Simulation for Large-area Galaxy Surveys and Cosmic Microwave Background Experiments." 2017ApJ...850...24T.
