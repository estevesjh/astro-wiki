---
type: Source
title: "Dark energy survey year 1 results: Constraining baryonic physics in the Universe"
description: "Jointly constrains cosmology and baryonic feedback strength using DES Year 1 3x2pt observables extended to 2.5 arcmin cosmic shear scales via a simulation-informed PCA model."
tags: ["cosmology", "baryonic-feedback", "cosmic-shear"]
aliases: ["2021MNRAS.502.6010H", "2007.15026"]
bibcode: "2021MNRAS.502.6010H"
arxiv: "2007.15026"
doi: "10.48550/arXiv.2007.15026"
year: 2021
first_author: "Huang, Hung-Jin"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:10:37Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021MNRAS.502.6010H"
sources:
  - id: "raw"
    resource: "../../raw/2021MNRAS.502.6010H"
    title: "Dark energy survey year 1 results: Constraining baryonic physics in the Universe"
    author: "human:huang"
    last_modified: "2021-01-01T00:00:00Z"
---

# Huang (2021): Dark energy survey year 1 results: Constraining baryonic physics in the Universe

## Summary
This paper jointly constrains cosmological parameters and the strength of baryonic feedback using [DES Year 1](../entities/des-y1.md) 3$\times$2pt observables (cosmic shear, galaxy-galaxy lensing, and galaxy clustering) in combination with external [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) and [Planck Collaboration / CMB](../entities/planck.md) polarization (EE) data.[^raw] Whereas the fiducial [DES Year 1](../entities/des-y1.md) 3$\times$2pt analysis applied conservative small-scale cuts to keep baryonic contamination below $2\%$, this work extends the [Cosmic Shear](../concepts/cosmic-shear.md) correlation functions $\xi_\pm$ down to $2.5\arcmin$, expanding the data vector from 457 to 630 elements (400 cosmic shear, 176 galaxy-galaxy lensing, and 54 galaxy clustering data points).[^raw]

To model baryonic suppression and cooling effects on small scales, the authors apply a Principal Component Analysis (PCA) framework informed by 11 hydrodynamical simulation scenarios spanning **MassiveBlack-II (MB2)** (`entities/massiveblack-ii`, candidate), [Horizon-AGN](../entities/horizon-agn.md), [EAGLE simulations](../entities/eagle.md), [Illustris](../entities/illustris.md), [IllustrisTNG](../entities/illustristng.md), three [OWLS / cosmo-OWLS](../entities/owls.md) runs, and three [BAHAMAS](../entities/bahamas.md) runs.[^raw] At the statistical precision of [DES Year 1](../entities/des-y1.md), a single principal component amplitude $Q_1$ is sufficient to capture the variation of baryonic effects across the observables, with $Q_1$ tracking overall feedback strength and allowing a direct test of extreme AGN feedback models.[^raw]

## Key Claims & Measurements
- Including small-scale [Cosmic Shear](../concepts/cosmic-shear.md) down to $2.5\arcmin$ with the $Q_1$ prior upper bound set by [Illustris](../entities/illustris.md) feedback scenarios yields $S_8 = \sigma_8(\Omega_{\mathrm{m}}/0.3)^{0.5} = 0.788^{+0.018}_{-0.021}$, a $\sim 20\%$ improvement in constraining power over the original [DES Year 1](../entities/des-y1.md) 3$\times$2pt analysis.[^raw]
- Combining [DES Year 1](../entities/des-y1.md) with [Planck Collaboration / CMB](../entities/planck.md) EE and [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) under a non-informative $Q_1$ prior yields $S_8 = 0.781^{+0.014}_{-0.015}$.[^raw]
- The measured first principal component amplitude is $Q_1 = 1.14^{+2.20}_{-2.80}$ for [DES Year 1](../entities/des-y1.md) alone and $Q_1 = 1.42^{+1.63}_{-1.48}$ for [DES Year 1](../entities/des-y1.md) + [Planck Collaboration / CMB](../entities/planck.md) EE + BAO, indicating a preference for moderate-to-weak [Baryonic Feedback](../concepts/baryonic-feedback.md).[^raw]
- The joint constraint excludes the extreme cosmo-OWLS AGN scenario ($\Delta T_{\mathrm{heat}} = 10^{8.7}\text{ K}$) at more than $2\sigma$ ($\sim 2.8\sigma$), while the $1\sigma$ posterior region remains consistent with the fiducial [BAHAMAS](../entities/bahamas.md) ($\Delta T_{\mathrm{heat}} = 10^{7.8}\text{ K}$) scenario.[^raw]
- The extended 3$\times$2pt data vector comprises 630 elements (400 cosmic shear, 176 galaxy-galaxy lensing, and 54 galaxy clustering points) compared to 457 elements in the fiducial [DES Year 1](../entities/des-y1.md) analysis, using 20 log-spaced angular bins over $2.5' < \theta < 250'$.[^raw]
- In the simulated DMO likelihood analysis, $Q_1$ exhibits positive posterior correlations with $\sigma_8$ ($0.54$), $S_8$, and $n_{\mathrm{s}}$, and a negative correlation with $\Omega_{\mathrm{m}}$ ($-0.33$).[^raw]

## Key Equations & Formalism
- **Hydrodynamical Matter Power Spectrum Rescaling:** Baryon-contaminated power spectra at cosmology $\mathbf{p}_{\mathrm{co}}$ are constructed by multiplying the theoretical DMO spectrum by the interpolated hydro-to-DMO ratio from simulation snapshots ($z = 0$ to $3.5$):
  $$P_{\delta}^{\mathrm{hydro}}(k, z \mid \mathbf{p}_{\mathrm{co}}) = \frac{P_{\delta}^{\mathrm{hydro, sim}}(k, z \mid \mathbf{p}_{\mathrm{co,sim}})}{P_{\delta}^{\mathrm{DMO, sim}}(k, z \mid \mathbf{p}_{\mathrm{co,sim}})} P_{\delta}^{\mathrm{theory}}(k, z \mid \mathbf{p}_{\mathrm{co}})$$
  where $P_{\delta}^{\mathrm{hydro, sim}} / P_{\delta}^{\mathrm{DMO, sim}}$ is measured directly for $k < 30\ h\,\mathrm{Mpc}^{-1}$ and extrapolated at $k > 30\ h\,\mathrm{Mpc}^{-1}$ with a quadratic spline fit over $k \in [10, 30]\ h\,\mathrm{Mpc}^{-1}$.[^raw]
- **Cosmological Amplitude Parameter ($S_8$):**
  $$S_8 = \sigma_8 \left(\frac{\Omega_{\mathrm{m}}}{0.3}\right)^{0.5}$$
  where $\sigma_8$ is the linear matter fluctuation amplitude on $8\ h^{-1}\,\mathrm{Mpc}$ scales and $\Omega_{\mathrm{m}}$ is the total matter density parameter.[^raw]
- **Parameter Posterior Covariance and Correlation Matrix:**
  $$\mathbf{C}_{\mathrm{par}}^{ij} = \frac{1}{N-1} \sum_{k=1}^{N} \left(\boldsymbol{\theta}^{ik} - \langle\boldsymbol{\theta}^{i}\rangle\right)\left(\boldsymbol{\theta}^{jk} - \langle\boldsymbol{\theta}^{j}\rangle\right), \qquad \mathbf{Corr}_{\mathrm{par}}^{ij} = \frac{\mathbf{C}_{\mathrm{par}}^{ij}}{\sqrt{\mathbf{C}_{\mathrm{par}}^{ii}\mathbf{C}_{\mathrm{par}}^{jj}}}$$
  where $\langle\boldsymbol{\theta}^{i}\rangle$ is the mean of the $i$-th parameter and $k \in [1, N]$ runs over the highest-likelihood $90\%$ of MCMC chain samples.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $P_{\delta}(k, z)$ | 3D matter power spectrum | $(h^{-1}\,\mathrm{Mpc})^3$ |
| $k$ | Comoving wavenumber | $h\,\mathrm{Mpc}^{-1}$ |
| $\xi_{\pm}(\theta)$ | Cosmic shear two-point correlation functions | dimensionless |
| $\gamma_{\mathrm{t}}(\theta)$ | Tangential shear (galaxy-galaxy lensing) | dimensionless |
| $\theta$ | Angular separation on the sky | arcmin ($2.5' < \theta < 250'$) |
| $Q_1$ | First principal component amplitude of baryonic effects | dimensionless |
| $S_8$ | Clustering amplitude $\sigma_8(\Omega_{\mathrm{m}}/0.3)^{0.5}$ | dimensionless |
| $\Omega_{\mathrm{m}}, \Omega_{\mathrm{b}}$ | Present-day total matter and baryon density parameters | dimensionless |
| $f_{\mathrm{b}}$ | Cosmic baryon fraction $\Omega_{\mathrm{b}} / \Omega_{\mathrm{m}}$ | dimensionless |
| $\Delta T_{\mathrm{heat}}$ | Subgrid AGN heating temperature in cosmo-OWLS / BAHAMAS | K |
| $b_{\mathrm{g}}^{i}$ | Linear galaxy bias in lens tomographic bin $i$ | dimensionless |
| $\mathbf{C}_{\mathrm{par}}^{ij}$ | Parameter posterior covariance matrix | parameter-dependent |

## Data, Mocks & Tools Used
- [DES Year 1](../entities/des-y1.md) (`2pt_NG_mcal_1110.fits`) — 3$\times$2pt data vector and covariance matrix using [METACALIBRATION](../entities/metacalibration.md) sources (4 bins, $0.2 < z < 1.3$) and [redMaGiC](../entities/redmagic.md) lenses (5 bins, $0.15 < z < 0.9$).[^raw]
- [CosmoLike](../entities/cosmolike.md) — theoretical modeling pipeline for 3$\times$2pt data vectors and simulated likelihood analyses.[^raw]
- [TreeCorr](../entities/treecorr.md) — correlation function measurement code used to bin $\xi_\pm$, $\gamma_{\mathrm{t}}$, and clustering over $2.5' < \theta < 250'$.[^raw]
- [Illustris](../entities/illustris.md), [IllustrisTNG](../entities/illustristng.md) (IllustrisTNG100), [EAGLE simulations](../entities/eagle.md), [Horizon-AGN](../entities/horizon-agn.md), **MassiveBlack-II (MB2)** (`entities/massiveblack-ii`, candidate), [OWLS / cosmo-OWLS](../entities/owls.md), and [BAHAMAS](../entities/bahamas.md) — 11 hydrodynamical simulation scenarios used to construct the PCA baryon basis and mock contaminated data vectors.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — external CMB polarization (EE) likelihood combined with DES Y1 and BAO.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — wide-field imaging survey providing the Y1 data and future [DES Year 3](../entities/des-y3.md) and [DES Year 6](../entities/des-y6.md) datasets.
- [DES Year 1](../entities/des-y1.md) — primary 3$\times$2pt dataset analyzed in this work.
- [Kilo-Degree Survey (KiDS)](../entities/kids.md), [Hyper Suprime-Cam (HSC)](../entities/hsc.md), [CFHTLenS](../entities/cfhtlens.md), and **Deep Lens Survey (DLS)** (`entities/dls`, candidate) — Stage III weak lensing surveys compared in the discussion.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), [Euclid Mission](../entities/euclid.md), [Nancy Grace Roman Space Telescope](../entities/roman.md), and **SPHEREx** (`entities/spherex`, candidate) — Stage IV surveys motivating small-scale baryon modeling.
- [Planck Collaboration / CMB](../entities/planck.md) and [WMAP](../entities/wmap.md) — CMB datasets and reference cosmologies ($\Lambda$CDM baryon fractions).
- [HMcode](../entities/hmcode.md) — halo-model baryon mitigation code contrasted with the PCA approach.

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — primary physical systematic constrained via the $Q_1$ PCA amplitude down to $2.5\arcmin$.
- [Cosmic Shear](../concepts/cosmic-shear.md) — small-scale $\xi_\pm$ measurements ($2.5' < \theta < 250'$) providing the main sensitivity to baryonic power suppression.
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — external geometric probe combined with DES Y1 and Planck EE.
- [Halo Model](../concepts/halo-model.md) — alternative physical framework (concentration, halo bloating, core formation) reviewed for modeling baryons.
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — NLA vs. TATT modeling choices noted as degenerate with cosmological and baryonic parameters.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — tomographic source and lens redshift calibration underlying the 3$\times$2pt data vector.
- [S_8 Tension](../concepts/s8-tension.md) — $S_8$ constraints improved by $\sim 20\%$ when including small-scale cosmic shear with baryon marginalization.

## Limitations & Caveats
- The rescaling in $P_{\delta}^{\mathrm{hydro}}$ assumes baryonic suppression ratios are independent of cosmological parameters, neglecting the secondary dependence on cosmic baryon fraction $f_{\mathrm{b}} = \Omega_{\mathrm{b}}/\Omega_{\mathrm{m}}$ (estimated at $\lesssim 2$–$5\%$ for $k \le 3\ h\,\mathrm{Mpc}^{-1}$).[^raw]
- Third-order shear corrections such as reduced shear and magnification bias (estimated at $\sim 2\%$ in $\xi_+$ and $\sim 5\%$ in $\xi_-$ at $2.5\arcmin$) are not modeled and will become non-negligible for Stage III/IV datasets such as DES Y5-like or DES Y3/Y6 precision.[^raw]
- Intrinsic alignment model choices (e.g., NLA vs. TATT) can shift $S_8$ by $\sim 0.5\sigma$ and correlate with baryon constraints in more constraining datasets.[^raw]
- Galaxy-galaxy lensing and galaxy clustering remain restricted to the conservative DES Y1 comoving scale cuts $(R_{\mathrm{ggl}}, R_{\mathrm{clustering}}) = (12, 8)\ h^{-1}\,\mathrm{Mpc}$ to avoid nonlinear galaxy bias systematics.[^raw]
- DES Y1 constraining power does not yet allow definitive ruling out of baryonic feedback as a contributor to the "lensing-is-low" discrepancy.[^raw]

## Key Figures
- `PkR.pdf` — Baryonic-to-DMO 3D matter power spectrum ratios across 11 hydrodynamical simulations at $z = 0.0, 0.3, 0.8$, delineating direct measurements ($k < 30\ h\,\mathrm{Mpc}^{-1}$) and quadratic spline extrapolations ($k > 30\ h\,\mathrm{Mpc}^{-1}$).[^raw]
- `DES_Q1_2sigma.pdf` — Posterior constraints on the first baryonic principal component $Q_1$ compared against the 11 hydrodynamical simulation scenarios, illustrating the $> 2\sigma$ exclusion of cosmo-OWLS AGN ($T = 10^{8.7}\text{ K}$).[^raw]
- `Mpar_1sigma_sym.pdf` — Fractional model vector responses $(\mathbf{M} - \mathbf{M}_{\mathrm{fid}})/\mathbf{M}_{\mathrm{fid}}$ for $\pm 1\sigma$ variations in cosmological and $Q_1$ parameters across selected 3$\times$2pt tomographic bins, highlighting the extended $2.5\arcmin$ cosmic shear scales.[^raw]
- `DES_Q1_S8_5.pdf`, `DES_xi_dataV_v2.pdf`, `PCs.pdf`, `Q1Q2_Scatter.pdf`, `Q1dist_sims_v2.pdf`, `S8_1D_2.pdf`, `S8_error.pdf`, `cosmology_DESY1_neutrino.pdf`, `cosmology_DESY1_v2.pdf`, `cosmology_DESxPlanck3.pdf`, `cosmology_hydrosims_v2.pdf`, `cosmology_parameter_cp2.pdf` — Additional figure files present in the raw archive.[^raw]

[^raw]: Huang, Hung-Jin (2021). "Dark energy survey year 1 results: Constraining baryonic physics in the Universe." 2021MNRAS.502.6010H.
