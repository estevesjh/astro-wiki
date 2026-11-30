---
type: Source
title: "How Much Information Can Be Extracted from Galaxy Clustering at the Field Level?"
description: "Demonstrates that field-level Bayesian inference with a third-order Lagrangian EFT forward model extracts 1.9 to 5.2 times tighter constraints on $\\sigma_8$ from nonlinear dark matter halo clustering than simulation-based inference of the power spectrum and bispectrum."
tags: ["large-scale-structure", "field-level-inference", "eft-of-lss"]
aliases: ["2024PhRvL.133v1006N", "2403.03220"]
bibcode: "2024PhRvL.133v1006N"
arxiv: "2403.03220"
doi: "10.1103/PhysRevLett.133.221006"
year: 2024
first_author: "Nguyen, Nhat-Minh"
journal: "Phys. Rev. L"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:21:17Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024PhRvL.133v1006N"
sources:
  - id: "raw"
    resource: "../../raw/2024PhRvL.133v1006N"
    title: "How Much Information Can Be Extracted from Galaxy Clustering at the Field Level?"
    author: "human:nguyen"
    last_modified: "2024-01-01T00:00:00Z"
---

# Nguyen (2024): How Much Information Can Be Extracted from Galaxy Clustering at the Field Level?

## Summary

This Letter quantifies how much cosmological information on the linear matter fluctuation amplitude $\sigma_8$ can be extracted from the nonlinear clustering of biased tracers at the field level compared to low-order summary statistics.[^raw] Using rest-frame dark matter halos in two $N$-body simulations of comoving volume $8\,(h^{-1}\mathrm{Gpc})^3$ (`SNG` at $z=0.50$ and `Uchuu` at $z=1.03$), the authors perform an apples-to-apples comparison between field-level Bayesian inference (FBI) and simulation-based inference of the power spectrum plus bispectrum (SBI $P+B$), using the exact same Fourier modes and the same third-order Lagrangian Effective Field Theory of Large-Scale Structure (EFTofLSS) forward model, **LEFTfield**.[^raw]

Because linear galaxy clustering suffers from a perfect degeneracy between linear galaxy bias $b_\delta$ and $\sigma_8$, breaking this degeneracy in the tracer rest frame relies entirely on nonlinear clustering—specifically the advection contributions involving the Lagrangian displacement field, which is identical for matter and galaxies by Einstein's equivalence principle.[^raw] Unlike earlier field-level validations conditioned on known true initial conditions or unbiased dark matter particles, this analysis jointly infers and marginalizes over the unknown 3D initial density modes $\hat{s}$ using Hamiltonian Monte Carlo (HMC) and slice sampling, while analytically marginalizing over galaxy bias parameters $\{b_O\}$ and assuming Gaussian stochastic noise.[^raw]

Both FBI and SBI $P+B$ recover the ground-truth amplitude $\alpha = \sigma_8 / \sigma_{8,\mathrm{true}} = 1$ within $68\%$ confidence limits across both halo samples and scale cuts ($k_{\max} = 0.10$ and $0.12\,h\,\mathrm{Mpc}^{-1}$), demonstrating robustness against model misspecification.[^raw] On `SNG`, FBI improves the $\sigma_8$ constraint by a factor of $3.5$ at $k_{\max} = 0.10\,h\,\mathrm{Mpc}^{-1}$ and $5.2$ at $k_{\max} = 0.12\,h\,\mathrm{Mpc}^{-1}$ relative to SBI $P+B$, proving that substantial cosmological information resides beyond the power spectrum and bispectrum even on quasilinear scales.[^raw]

## Key Claims & Measurements

- **Primary `SNG` halo sample ($z = 0.50$, $\sigma_{8,\mathrm{true}} = 0.850$, $\log_{10} M_{200m} = 12.5\text{--}14.0\,h^{-1}M_\odot$, $\bar{n} = 1.3 \times 10^{-3}\,(h^{-1}\mathrm{Mpc})^{-3}$):**
  - At $k_{\max} = 0.10\,h\,\mathrm{Mpc}^{-1}$, FBI constrains $\alpha = 0.976 \pm 0.056$ ($5.9\%$ precision on $\alpha$; $5.7\%$ on $\sigma_8$ as quoted in the abstract) compared to SBI $P+B$ $\alpha = 1.014 \pm 0.200$ ($20.0\%$), a factor of $3.5$ improvement.[^raw]
  - At $k_{\max} = 0.12\,h\,\mathrm{Mpc}^{-1}$, FBI constrains $\alpha = 1.013 \pm 0.033$ ($3.6\%$ precision on $\alpha$; $3.3\%$ on $\sigma_8$ as quoted in the abstract) compared to SBI $P+B$ $\alpha = 0.872 \pm 0.170$ ($17.0\%$), a factor of $5.2$ improvement.[^raw]
  - FBI and SBI $P+B$ posteriors are mutually consistent within $0.2\sigma$ at $k_{\max} = 0.10\,h\,\mathrm{Mpc}^{-1}$ and $0.8\sigma$ at $k_{\max} = 0.12\,h\,\mathrm{Mpc}^{-1}$.[^raw]
- **External `Uchuu` halo sample ($z = 1.03$, $\sigma_{8,\mathrm{true}} = 0.816$, $\log_{10} M_{200m} = 12.0\text{--}13.5\,h^{-1}M_\odot$, $\bar{n} = 3.6 \times 10^{-3}\,(h^{-1}\mathrm{Mpc})^{-3}$):**
  - At $k_{\max} = 0.10\,h\,\mathrm{Mpc}^{-1}$, FBI yields $\alpha = 0.941 \pm 0.090$ versus SBI $P+B$ $\alpha = 1.018 \pm 0.168$, a factor of $1.9$ improvement ($2.3$ against the variant SBI $P+B$ setup matching standard analyses with non-Gaussian noise).[^raw]
  - At $k_{\max} = 0.12\,h\,\mathrm{Mpc}^{-1}$, FBI yields $\alpha = 0.993 \pm 0.053$ versus SBI $P+B$ $\alpha = 0.900 \pm 0.136$, a factor of $2.5$ improvement ($3.5$ against the variant SBI $P+B$ setup).[^raw]
  - FBI and SBI $P+B$ posteriors agree within $0.4\sigma$ ($k_{\max}=0.10\,h\,\mathrm{Mpc}^{-1}$) and $0.6\sigma$ ($k_{\max}=0.12\,h\,\mathrm{Mpc}^{-1}$).[^raw]
- **Redshift trend:** The smaller gain in `Uchuu` ($z=1.03$) relative to `SNG` ($z=0.50$) is attributed to the smaller linear growth factor at higher redshift, which reduces the relative amplitude of displacement contributions to higher $n$-point functions.[^raw]
- **Information beyond $P+B$:** Because the forward model includes third-order galaxy bias, field-level inference captures information from higher $n$-point functions (such as the trispectrum) beyond the second-order correspondence between field-level inference and $P+B$.[^raw]

## Key Equations & Formalism

- **Variance of linear matter fluctuations ($\sigma_8$):**
  $$\sigma_8^2 \equiv \langle (\delta^{\mathrm{lin}}_R(\mathbf{x}))^2 \rangle = \int_0^\infty \frac{dk\,k^2}{2\pi^2} P_{\mathrm{lin}}(k, z=0) W_R^2(k)$$
  where $P_{\mathrm{lin}}(k, z=0)$ is the linear matter power spectrum at $z=0$ and $W_R(k)$ is a spherical top-hat window function of radius $R = 8\,h^{-1}\mathrm{Mpc}$.[^raw]

- **EFT galaxy density bias expansion and stochastic noise:**
  $$\delta_g(\mathbf{k}, z) = \sum_O b_O(z) O(\mathbf{k}, z) + \epsilon(\mathbf{k}, z), \qquad \sigma_\epsilon(k) = \sigma_{\epsilon,0}\left[1 + \sigma_{\epsilon, k^2} k^2\right]$$
  where $O(\mathbf{k}, z)$ are local gravitational bias operators up to third order with bias coefficients $b_O(z)$, and $\epsilon(\mathbf{k}, z)$ is the Gaussian stochasticity field with leading white-noise amplitude $\sigma_{\epsilon,0}$ and subleading non-local correction $\sigma_{\epsilon, k^2} k^2$.[^raw]

- **Parametrization of linear initial conditions in `LEFTfield`:**
  $$\delta_{\mathrm{lin}}(\mathbf{k}, z) = \alpha \left[\frac{N_{\mathrm{grid}}^3}{L^3} P_{\mathrm{lin}}(k, z)\right]^{1/2} \hat{s}(\mathbf{k})$$
  where $\hat{s} \sim \mathcal{N}(0, 1)$ is the white-noise initial condition field on a grid of size $N_{\mathrm{grid}}^3$, $L = 2000\,h^{-1}\mathrm{Mpc}$ is the box side length, and $\alpha = \sigma_8 / \sigma_{8,\mathrm{true}}$ is the rescaling parameter ($\alpha = 1$ indicates unbiased recovery).[^raw]

- **Explicit field-level log-likelihood:**
  $$\mathcal{L}_{\mathrm{FBI}}^{\mathrm{expl}}\left(\delta_g^{\mathrm{obs}} \Big| \hat{s}, \alpha, \{b_O\}, \{\sigma_\epsilon\}\right) = -\frac{1}{2} \sum_{\mathbf{k} > 0}^{|\mathbf{k}| < k_{\max}} \left[ \ln 2\pi \sigma_\epsilon^2(k) + \frac{1}{\sigma_\epsilon^2(k)} \left| \delta_g^{\mathrm{obs}}(\mathbf{k}) - \sum_O b_O O[\alpha, \hat{s}]\!(\mathbf{k}) \right|^2 \right]$$
  where the sum applies a spherical sharp-$k$ filter excluding $\mathbf{k} = 0$ and modes $|\mathbf{k}| \ge k_{\max}$ (with $k_{\max} = \Lambda / 1.2$).[^raw]

- **Target posteriors for FBI and SBI $P+B$:**
  $$\mathcal{P}_{\mathrm{FBI}}\left(\alpha, \{b_O\}, \{\sigma_\epsilon\} \Big| \delta_g^{\mathrm{obs}}\right) \propto \int \mathcal{D}\hat{s}\,\mathcal{P}(\hat{s})\,\mathcal{L}_{\mathrm{FBI}}^{\mathrm{expl}}\left(\delta_g^{\mathrm{obs}} \Big| \hat{s}, \alpha, \{b_O\}, \{\sigma_\epsilon\}\right)\,\mathcal{P}(\alpha, \{b_O\}, \{\sigma_\epsilon\})$$
  $$\mathcal{P}_{P+B}\left(\alpha, \{b_O\}, \{\sigma_\epsilon\} \Big| P[\delta_g^{\mathrm{obs}}], B[\delta_g^{\mathrm{obs}}]\right) \propto \mathcal{L}_{P+B}^{\mathrm{impl}}\left(P[\delta_g^{\mathrm{obs}}], B[\delta_g^{\mathrm{obs}}] \Big| \alpha, \{b_O\}, \{\sigma_\epsilon\}\right)\,\mathcal{P}(\alpha, \{b_O\}, \{\sigma_\epsilon\})$$
  comparing explicit marginalization over the initial modes $\hat{s}$ in FBI against the implicit likelihood $\mathcal{L}_{P+B}^{\mathrm{impl}}$ learned by neural posterior estimation in SBI $P+B$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\sigma_8$ | RMS linear matter fluctuation amplitude at $z=0$ in $8\,h^{-1}\mathrm{Mpc}$ spheres | dimensionless |
| $\alpha$ | Rescaling parameter $\sigma_8 / \sigma_{8,\mathrm{true}}$ ($\alpha=1$ is unbiased) | dimensionless |
| $\delta_g(\mathbf{k}, z)$ | Galaxy/halo overdensity field in Fourier space | dimensionless |
| $\delta_{\mathrm{lin}}(\mathbf{k}, z)$ | Linear matter overdensity field | dimensionless |
| $\hat{s}(\mathbf{k})$ | Standardized Gaussian initial condition modes, $\hat{s} \sim \mathcal{N}(0, 1)$ | dimensionless |
| $O(\mathbf{k}, z)$ | EFT galaxy bias operators (expanded to third order) | dimensionless |
| $b_O(z)$ | Galaxy bias coefficients (including linear bias $b_\delta$) | dimensionless |
| $\epsilon(\mathbf{k}, z)$ | Stochastic galaxy noise field | dimensionless |
| $\sigma_\epsilon(k)$ | RMS of stochastic noise, $\sigma_{\epsilon,0}[1 + \sigma_{\epsilon,k^2} k^2]$ | dimensionless |
| $\Lambda$ | Initial-conditions EFT sharp-$k$ cutoff scale | $h\,\mathrm{Mpc}^{-1}$ |
| $k_{\max}$ | Analysis spherical sharp-$k$ cutoff scale ($k_{\max} = \Lambda / 1.2$) | $h\,\mathrm{Mpc}^{-1}$ |
| $L$ | Comoving simulation box side length ($L = 2000\,h^{-1}\mathrm{Mpc}$) | $h^{-1}\mathrm{Mpc}$ |
| $k_f$ | Fundamental frequency of the simulation box, $2\pi L^{-1}$ | $h\,\mathrm{Mpc}^{-1}$ |
| $P(k), B(k_1, k_2, k_3)$ | Galaxy power spectrum and bispectrum | $(h^{-1}\mathrm{Mpc})^3, (h^{-1}\mathrm{Mpc})^6$ |

## Data, Mocks & Tools Used

- **SNG simulation** (`entities/sng`, candidate) — Primary $N$-body gravity-only simulation ($L = 2000\,h^{-1}\mathrm{Mpc}$, $N_{\mathrm{particle}} = 1536^3$, $M_{\mathrm{particle}} = 1.8 \times 10^{11}\,h^{-1}M_\odot$, $\sigma_{8,\mathrm{true}} = 0.850$) providing main halos at $z=0.50$.[^raw]
- **Uchuu simulation** (`entities/uchuu`, candidate) — External high-resolution $N$-body simulation ($L = 2000\,h^{-1}\mathrm{Mpc}$, $N_{\mathrm{particle}} = 12800^3$, $M_{\mathrm{particle}} = 3.27 \times 10^8\,h^{-1}M_\odot$, $\sigma_{8,\mathrm{true}} = 0.816$) providing main halos at $z=1.03$.[^raw]
- [ROCKSTAR](../entities/rockstar.md) — Halo finder used to identify main halos in both `SNG` and `Uchuu`.[^raw]
- **LEFTfield** (`entities/leftfield`, candidate) — Differentiable Lagrangian EFT forward model upgraded with third-order galaxy bias, NUFFT grid assignment, and $k_{\max} = \Lambda / 1.2$.[^raw]
- **sbi** (`entities/sbi`, candidate) — Python package used for neural posterior estimation (NPE) with masked autoregressive flows in the SBI $P+B$ pipeline.[^raw]
- [GetDist](../entities/getdist.md) — Post-processing tool used for posterior analysis and plotting.[^raw]

## Entities Mentioned

- [Planck](../entities/planck.md) — CMB $\sigma_8$ / $S_8$ benchmark cited in the context of the $S_8$ tension.
- [ACT](../entities/act.md) — CMB experiment cited for $\sigma_8$ / $S_8$ constraints.
- [SPT-3G](../entities/spt-3g.md) — CMB experiment cited for $\sigma_8$ / $S_8$ constraints.
- [DES](../entities/des.md) — Galaxy weak-lensing survey cited for low-redshift $S_8$ measurements.
- [KiDS](../entities/kids.md) — Galaxy weak-lensing survey cited for low-redshift $S_8$ measurements.
- [DESI](../entities/desi.md) — Upcoming spectroscopic galaxy survey poised to benefit from field-level inference.
- [Euclid](../entities/euclid.md) — Upcoming galaxy survey poised to benefit from field-level inference.
- [Prime Focus Spectrograph (PFS)](../entities/pfs.md) — Upcoming spectroscopic survey poised to benefit from field-level inference.
- [ROCKSTAR](../entities/rockstar.md) — Halo finder for `SNG` and `Uchuu` catalogs.
- **LEFTfield** (`entities/leftfield`, candidate) — Lagrangian EFT forward model shared by FBI and SBI $P+B$.
- **Uchuu** (`entities/uchuu`, candidate) — Publicly available $N$-body simulation used for generalization tests.
- [GetDist](../entities/getdist.md) — Posterior analysis and visualization package.

## Concepts Covered

- [Galaxy Bias](../concepts/galaxy-bias.md) — Third-order EFTofLSS bias expansion breaking the $b_\delta\text{--}\sigma_8$ degeneracy via equivalence-principle advection.
- [Bayesian Inference](../concepts/bayesian-inference.md) — Explicit field-level likelihood sampling (HMC + slice sampling) and implicit-likelihood neural posterior estimation.
- [S8 Tension](../concepts/s8-tension.md) — Motivation for independent late-universe $\sigma_8$ constraints from galaxy clustering to dissect early- vs. late-universe and large- vs. small-scale tensions.
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Discussed in relation to $f\sigma_8$ degeneracies and future extensions of `LEFTfield` to redshift space.
- [Dark Energy](../concepts/dark-energy.md) — Probed by separating $\sigma_8$ from $f\sigma_8$ to isolate the linear growth rate $f$.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak-lensing probe whose $S_8$ constraints are contrasted with CMB measurements.
- **Field-Level Inference** (`concepts/field-level-inference`, candidate) — Direct posterior inference over $[\sigma_8, \hat{s}]$ from the 3D tracer density field.
- **Effective Field Theory of Large-Scale Structure (EFTofLSS)** (`concepts/eft-of-lss`, candidate) — Perturbative forward-modeling framework with sharp-$k$ cutoff $\Lambda$ and third-order bias operators.
- **Simulation-Based Inference (SBI)** (`concepts/simulation-based-inference`, candidate) — Implicit-likelihood NPE applied to $P+B$ summary statistics.

## Limitations & Caveats

- **Rest-frame halos only (no RSD):** The analysis uses $N$-body dark matter halos in their comoving rest frame and does not yet include redshift-space distortions from peculiar velocities (though `LEFTfield` RSD implementations are noted as future work).[^raw]
- **Conservative scale cuts ($k_{\max} \le 0.12\,h\,\mathrm{Mpc}^{-1}$):** Scales are restricted to quasilinear modes to ensure posterior convergence and control computational cost, which scales as $\sim \Lambda^3 \ln \Lambda$.[^raw]
- **Gaussian stochasticity assumption:** The fiducial FBI and SBI $P+B$ forward models assume Gaussian noise $\epsilon$ with variance $\sigma_\epsilon^2(k)$, omitting non-Gaussian (skewed) noise and density-dependent noise variance (tested separately in a variant SBI $P+B$ setup).[^raw]
- **Simulated halos rather than observed galaxies:** Real survey systematics (survey geometry, masks, fiber collisions, selection biases) and baryonic galaxy formation effects are not included in the $N$-body halo catalogs.[^raw]

## Key Figures

- `FBI_SBI-PplusB_diagram.pdf` — Schematic comparing the explicit-likelihood FBI pipeline and the implicit-likelihood SBI $P+B$ pipeline, both sharing the `LEFTfield` forward model.[^raw]
- `alpha_1D-constraint_FBI_vs_P+B_SNGz05_2kmax.pdf` — 1D marginalized posteriors on $\alpha = \sigma_8 / \sigma_{8,\mathrm{true}}$ for the `SNG` halo sample at $k_{\max} = [0.10, 0.12]\,h\,\mathrm{Mpc}^{-1}$, showing $3.5\times$ and $5.2\times$ tighter constraints from FBI over SBI $P+B$.[^raw]
- `alpha_1D-constraint_FBI_vs_P+B_Uchuuz10_2kmax.pdf` — 1D marginalized posteriors on $\alpha$ for the `Uchuu` halo sample at $k_{\max} = [0.10, 0.12]\,h\,\mathrm{Mpc}^{-1}$, showing $1.9\times$ and $2.5\times$ tighter constraints from FBI over SBI $P+B$.[^raw]
- `FBI_corner_z05_kmax010.pdf` — Corner plot of FBI posterior constraints at $z=0.5$ and $k_{\max} = 0.10\,h\,\mathrm{Mpc}^{-1}$.[^raw]
- `alpha_1D-constraint_FBI_vs_P+B-nG_SNGz05_2kmax.pdf` — 1D $\alpha$ constraints comparing FBI against the variant SBI $P+B$ model with non-Gaussian stochasticity on `SNG`.[^raw]
- `alpha_1D-constraint_FBI_vs_P+B-nG_Uchuuz10_2kmax.pdf` — 1D $\alpha$ constraints comparing FBI against the variant SBI $P+B$ model with non-Gaussian stochasticity on `Uchuu`.[^raw]
- `alpha-sigmaEps_2D-constraint_Eulerian_vs_Lagrangian_kmax010.pdf` — 2D $(\alpha, \sigma_\epsilon)$ constraints comparing Eulerian and Lagrangian bias models at $k_{\max} = 0.10\,h\,\mathrm{Mpc}^{-1}$.[^raw]
- `alpha_sigmaEps_2D-constraint_FBI_posterior_convergence.pdf` — Convergence test of 2D $(\alpha, \sigma_\epsilon)$ FBI posteriors.[^raw]
- `SBI_2LPTthird_beps_Uchuu_z10_L012_posterior_Fisher_sample.pdf` — Posterior vs. Fisher comparison for the SBI analysis on `Uchuu` at $z=1.03$, $k_{\max}=0.12\,h\,\mathrm{Mpc}^{-1}$.[^raw]
- `SBI_SBC_Uchuu_SNG_2LPTthird.png` — Simulation-based calibration (SBC) validation for SBI on `Uchuu` and `SNG`.[^raw]
- `SBI_SNG_Uchuu_TEG_convergence_Fisher.pdf` — SBI convergence and Fisher comparison across `SNG` and `Uchuu`.[^raw]
- `alpha_trace_TPI+RPIs.pdf` — MCMC trace plot for $\alpha$ across chains.[^raw]
- `shat-dist_Tk_residual-variance_trace.pdf` — Diagnostic trace of initial-condition mode distribution, transfer function, and residual variance.[^raw]

[^raw]: Nguyen, Nhat-Minh (2024). "How Much Information Can Be Extracted from Galaxy Clustering at the Field Level?." 2024PhRvL.133v1006N.
