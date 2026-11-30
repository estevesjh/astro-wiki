---
type: Source
title: "Field-level Neural Network Emulator for Cosmological N-body Simulations"
description: "Presents a differentiable, cosmology-conditioned convolutional neural network (styled neural network) emulator that maps linear Zel'dovich approximation displacement and velocity fields of 512^3 particles to nonlinear N-body phase-space fields at z = 0."
tags: ["large-scale-structure", "n-body-emulation", "machine-learning"]
aliases: ["2023ApJ...952..145J", "2206.04594"]
bibcode: "2023ApJ...952..145J"
arxiv: "2206.04594"
doi: "10.48550/arXiv.2206.04594"
year: 2023
first_author: "Jamieson, Drew"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:13:14Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023ApJ...952..145J"
sources:
  - id: "raw"
    resource: "../../raw/2023ApJ...952..145J"
    title: "Field-level Neural Network Emulator for Cosmological N-body Simulations"
    author: "human:jamieson"
    last_modified: "2023-01-01T00:00:00Z"
---

# Jamieson (2023): Field-level Neural Network Emulator for Cosmological N-body Simulations

## Summary
Extracting maximal cosmological information from upcoming galaxy surveys requires field-level forward modeling and simulation-based inference rather than relying solely on compressed summary statistics such as power spectra or bispectra.[^raw] While full $N$-body simulations provide accurate predictions in the deeply nonlinear regime, their computational cost makes them impractical for sampling simultaneously over initial conditions and cosmological parameters.[^raw] In this work, Jamieson et al. develop a fully differentiable, field-level phase-space emulator using convolutional neural networks (CNNs) that nonlinearizes linear Zel'dovich approximation (ZA) displacement and velocity fields at $z = 0$ for $512^3$ particles in a $1~\mathrm{Gpc}\,h^{-1}$ box.[^raw]

The emulator consists of two separate 4-level U-Net/V-Net CNNs—one for Lagrangian displacements $\mathbf{\Psi}(\mathbf{q})$ and one for velocities $\mathbf{v}(\mathbf{q})$—with global residual connections that preserve the exact ZA predictions on large scales while learning nonperturbative small-scale mode couplings.[^raw] Following StyleGAN2, the matter density parameter $\Omega_{\mathrm{m}}$ is injected at each convolutional layer via weight modulation and demodulation as a "style" parameter, yielding the styled neural network (SNN) model.[^raw] Because other flat $\Lambda\mathrm{CDM}$ parameters enter only through the linear initial conditions, the SNN generalizes across varying cosmologies and can accommodate extensions such as primordial non-Gaussianity that alter only the linear field.[^raw]

Trained on 1,757 simulations from the Quijote latin hypercube suite (with 122 validation and 121 test cosmologies), the SNN outperforms both a cosmology-unaware fiducial neural network (FNN) and 10-step COLA (`L-PICOLA`) runs across Eulerian density, Lagrangian displacement, and Eulerian momentum power spectra out to $k \sim 1~h\,\mathrm{Mpc}^{-1}$.[^raw] Implemented in the `map2map` PyTorch framework with periodic padding for exact translational equivariance and rotational data augmentation, the emulator enables rapid mock generation and differentiable field-level inference.[^raw]

## Key Claims & Measurements
- **Training and evaluation dataset:** The emulator is trained, validated, and tested on 2,000 Quijote latin hypercube $N$-body simulations (1,757 training, 122 validation, 121 testing) run with Gadget-3 using $512^3$ particles in a $1~\mathrm{Gpc}\,h^{-1}$ box at $z = 0$, varying five cosmological parameters ($\Omega_{\mathrm{m}}, \Omega_{\mathrm{b}}, \sigma_8, n_s, h$) and initial random seeds; the total dataset size is $12~\mathrm{TB}$.[^raw]
- **Eulerian density power spectrum accuracy:** Evaluated on a $1024^3$ cloud-in-cell (CIC) mesh, the SNN is considerably more accurate than 10-step COLA out to $k \sim 1~h\,\mathrm{Mpc}^{-1}$, achieving percent-level transfer function accuracy across all test cosmologies and stochasticities $1 - r(k)^2 < 2\%$ at $k = 1~h\,\mathrm{Mpc}^{-1}$ even in the worst-case cosmologies (high $\sigma_8$, low $\Omega_{\mathrm{m}}$).[^raw]
- **Lagrangian displacement power spectrum accuracy:** The SNN achieves displacement stochasticities below $3\%$ at $k = 1~h\,\mathrm{Mpc}^{-1}$ and negligible transfer function errors ($< 0.1\%$) down to $k = 1~h\,\mathrm{Mpc}^{-1}$.[^raw]
- **Cosmology conditioning vs. fixed-cosmology baseline:** Unlike the FNN, which exhibits strong cosmology-dependent errors and a baryon acoustic oscillation (BAO) error bump around $k \sim 0.04~h\,\mathrm{Mpc}^{-1}$ due to training at a single $\Omega_{\mathrm{b}}/\Omega_{\mathrm{m}}$ ratio, the SNN interpolates accurately across cosmological models via its $\Omega_{\mathrm{m}}$ style modulation.[^raw]
- **Architecture and training configuration:** Each network uses a 4-level U-Net/V-Net with 64 channels (128 after skip concatenations), leaky ReLU activations (negative slope $0.01$), $128^3$ input crops with 48-voxel periodic padding per side, and training across 16 Nvidia V100 GPUs (batch size 16, Adam optimizer with initial learning rate $0.0004$, $\beta_1 = 0.9$, $\beta_2 = 0.999$).[^raw]
- **Loss weighting for Eulerian and RSD fidelity:** Combining Lagrangian and Eulerian losses ($\log L_\delta + \lambda \log L_{\mathbf{\Psi}}$ with $\lambda = 3$) accelerates displacement training, while including a mass-weighted velocity dispersion loss ($n=2$ in $L_{\mathbf{v}^n(\mathbf{x})}$) is crucial for accurately predicting redshift-space distortions (RSD), particularly the Fingers of God effect.[^raw]

## Key Equations & Formalism
- **Lagrangian-to-Eulerian particle mapping and momentum:**
  $$\mathbf{x}(\mathbf{q}) = \mathbf{q} + \mathbf{\Psi}(\mathbf{q}), \qquad \mathbf{v}(\mathbf{q}) \equiv \dot{\mathbf{x}}(\mathbf{q}) = \dot{\mathbf{\Psi}}(\mathbf{q}), \qquad \mathbf{p}(\mathbf{q}) = M_p\,\mathbf{v}(\mathbf{q})$$
  where $\mathbf{q}$ is the uniform initial grid position, $\mathbf{\Psi}(\mathbf{q})$ is the nonlinear displacement, $M_p$ is the particle mass, and dots denote time derivatives.[^raw]
- **Linear Zel'dovich approximation (ZA) inputs:**
  $$\mathbf{\Psi}_{\mathrm{ZA}}(\mathbf{q}, z) = \frac{D(z)}{D(z_0)} \mathbf{\Psi}_{\mathrm{ZA}}(\mathbf{q}, z_0), \qquad \mathbf{v}_{\mathrm{ZA}}(\mathbf{q}, z) = a H(z) f(z) \mathbf{\Psi}_{\mathrm{ZA}}$$
  where $D(z)$ is the linear growth function, $a = 1/(1+z)$ is the scale factor, $H(z) = \mathrm{d}\log a/\mathrm{d}t$ is the Hubble parameter, and $f = \mathrm{d}\log D/\mathrm{d}\log a$ is the linear growth rate.[^raw]
- **Cross-correlation coefficient and transfer function error:**
  $$r(k) = \frac{\langle \delta_{\mathrm{m,pred}}(\mathbf{k}) \delta_{\mathrm{m,true}}(\mathbf{k}') \rangle}{\sqrt{\langle \delta_{\mathrm{m,pred}}(\mathbf{k}) \delta_{\mathrm{m,pred}}(\mathbf{k}') \rangle \langle \delta_{\mathrm{m,true}}(\mathbf{k}) \delta_{\mathrm{m,true}}(\mathbf{k}') \rangle}}, \qquad \frac{T_{\mathrm{pred}}(k)}{T_{\mathrm{true}}(k)} - 1 = \sqrt{\frac{P_{\mathrm{mm,pred}}(k)}{P_{\mathrm{mm,true}}(k)}} - 1$$
  where stochasticity is defined as $1 - r(k)^2$ and $P_{\mathrm{mm}}(k)$ is the matter density power spectrum.[^raw]
- **Eulerian velocity and velocity-dispersion loss terms:**
  $$L_{\mathbf{v}^n(\mathbf{x})} = \int m \left\| \Delta \bigotimes_{i=1}^n \mathbf{v} \right\|_2^2 \, \mathrm{d}\mathbf{x}$$
  where $m$ is the particle mass, $\otimes$ denotes the tensor product, $\Delta$ takes the residual between predicted and $N$-body results, $n=1$ corresponds to the Eulerian momentum field loss, and $n=2$ corresponds to the mass-weighted velocity dispersion loss.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mathbf{q}$ | Initial Lagrangian grid position | $\mathrm{Mpc}\,h^{-1}$ |
| $\mathbf{x}(\mathbf{q})$ | Final Eulerian particle position | $\mathrm{Mpc}\,h^{-1}$ |
| $\mathbf{\Psi}(\mathbf{q})$ | Particle displacement field | $\mathrm{Mpc}\,h^{-1}$ |
| $\mathbf{v}(\mathbf{q})$ | Particle velocity field | $\mathrm{km}\,\mathrm{s}^{-1}$ (or comoving velocity convention) |
| $\mathbf{p}(\mathbf{q}), \mathbf{p}(\mathbf{x})$ | Lagrangian / Eulerian momentum field | $M_p \times$ velocity units |
| $\delta_{\mathrm{m}}(\mathbf{x})$ | Matter overdensity $n(\mathbf{x})/\bar{n} - 1$ | dimensionless |
| $P_{\mathrm{mm}}(k)$ | Matter density power spectrum | $(\mathrm{Mpc}\,h^{-1})^3$ |
| $P_{\mathbf{\Psi\Psi}}(k)$ | Lagrangian displacement power spectrum | $(\mathrm{Mpc}\,h^{-1})^5$ (per mode convention) |
| $r(k)$ | Fourier-space cross-correlation coefficient | dimensionless |
| $1 - r(k)^2$ | Field-level stochasticity | dimensionless |
| $\Omega_{\mathrm{m}}$ | Total matter density parameter (CNN style input) | dimensionless |
| $\sigma_8$ | Amplitude of linear matter fluctuations at $8~\mathrm{Mpc}\,h^{-1}$ | dimensionless |

## Data, Mocks & Tools Used
- **Quijote** (`entities/quijote`, candidate) — 2,000 latin hypercube $N$-body simulations ($512^3$ particles, $1~\mathrm{Gpc}\,h^{-1}$ box) used for training, validation, and testing, plus fiducial-cosmology runs for the FNN baseline.[^raw]
- [Gadget-3](../entities/gadget-3.md) — TreePM $N$-body code used to generate the Quijote target simulations.[^raw]
- **COLA / L-PICOLA** (`entities/cola`, candidate) — Fast 10-step approximate $N$-body solver benchmarked against the SNN emulator.[^raw]
- **map2map** (`entities/map2map`, candidate) — PyTorch-based neural network framework used to train and test the field-to-field emulators with periodic boundary padding, rotational augmentation, and high-throughput I/O.[^raw]
- **PyTorch** (`entities/pytorch`, candidate) — Deep learning library underlying `map2map`.[^raw]
- **FFTW3** (`entities/fftw3`, candidate) — Fast Fourier transform library used to compute density, displacement, and momentum power spectra on $1024^3$ CIC grids.[^raw]

## Entities Mentioned
- **Quijote** (`entities/quijote`, candidate) — $N$-body simulation suite providing training, validation, test, and fiducial datasets.[^raw]
- [Gadget-3](../entities/gadget-3.md) — $N$-body simulation code.[^raw]
- **COLA / L-PICOLA** (`entities/cola`, candidate) — Fast approximate $N$-body method used as a benchmark.[^raw]
- **map2map** (`entities/map2map`, candidate) — Field-to-field neural network training framework.[^raw]
- **PyTorch** (`entities/pytorch`, candidate) — Machine learning framework.[^raw]
- **FFTW3** (`entities/fftw3`, candidate) — Fourier transform library.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming wide-field survey motivating field-level inference.[^raw]
- [Euclid Mission](../entities/euclid.md) — Upcoming space-based cosmology survey motivating field-level modeling.[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Spectroscopic large-scale structure survey referenced in context.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Photometric large-scale structure survey referenced in context.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Spectroscopic survey referenced for standard summary-statistic analyses.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — Spectroscopic galaxy surveys referenced for standard summary-statistic analyses.[^raw]
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — Upcoming space survey referenced in context.[^raw]

## Concepts Covered
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Evaluated via the velocity emulator, where the $n=2$ velocity-dispersion loss is essential for reproducing the Fingers of God effect.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Highlighted at $k \sim 0.04~h\,\mathrm{Mpc}^{-1}$, where the cosmology-unaware FNN fails to preserve BAO shape when $\Omega_{\mathrm{b}}/\Omega_{\mathrm{m}}$ varies.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Halo abundances and profiles are evaluated as downstream validation metrics beyond N-point statistics.[^raw]
- [Bayesian Inference / Simulation-Based Inference](../concepts/bayesian-inference.md) — Differentiable field-level forward modeling motivates the emulator design for joint sampling of initial conditions and cosmological parameters.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Fast mock generation from the emulator is proposed for estimating covariance matrices of higher-order summary statistics.[^raw]

## Limitations & Caveats
- **Virialized halo dynamics:** Fast, chaotic particle orbits inside virialized dark matter halos limit particle-level predictability, elevating small-scale stochasticity in high-$\sigma_8$ cosmologies.[^raw]
- **Finite CNN receptive field:** The 4-level CNN has a finite field of view, leading to degraded accuracy in extreme low-$\Omega_{\mathrm{m}}$, high-$\sigma_8$ cosmologies where large-scale linear displacement divergences make nonlinear displacements more nonlocal.[^raw]
- **Fixed physical resolution and redshift:** Training on $512^3$ particles in a $1~\mathrm{Gpc}\,h^{-1}$ box at $z = 0$ fixes the target particle mass/grid resolution and redshift (though box size can be scaled at fixed resolution, and redshift dependence can be added by retraining on earlier snapshots).[^raw]
- **Dark-matter-only and flat $\Lambda\mathrm{CDM}$ scope:** The current emulator neglects baryonic physics and conditions late-time gravitational clustering solely on $\Omega_{\mathrm{m}}$; extensions such as massive neutrinos, spatial curvature, or dynamical dark energy require retraining with appropriate simulations.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Jamieson, Drew (2023). "Field-level Neural Network Emulator for Cosmological N-body Simulations." 2023ApJ...952..145J.
