---
type: Source
title: "The Active Optics System on the Vera C. Rubin Observatory: Optimal Control of Degeneracy among the Large Number of Degrees of Freedom"
description: "Develops a physically rescaled Truncated Singular Value Decomposition (TSVD) and PID control strategy for the 50-degree-of-freedom Active Optics System of the Vera C. Rubin Observatory to suppress noise-induced degeneracies."
tags: ["instrumentation", "active-optics", "rubin-lsst"]
aliases: ["2024ApJ...974..108M", "2406.04656"]
bibcode: "2024ApJ...974..108M"
arxiv: "2406.04656"
doi: "10.3847/1538-4357/ad6cdc"
year: 2024
first_author: "Megias Homar, Guillem"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:14:59Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024ApJ...974..108M"
sources:
  - id: "raw"
    resource: "../../raw/2024ApJ...974..108M"
    title: "The Active Optics System on the Vera C. Rubin Observatory: Optimal Control of Degeneracy among the Large Number of Degrees of Freedom"
    author: "human:megias-homar"
    last_modified: "2024-01-01T00:00:00Z"
---

# Megias Homar (2024): The Active Optics System on the Vera C. Rubin Observatory: Optimal Control of Degeneracy among the Large Number of Degrees of Freedom

## Summary
The Vera C. Rubin Observatory's Simonyi Survey Telescope is an 8.4m modified Paul-Baker three-mirror anastigmat with a $3.5^\circ$ field of view that requires telescope and camera optical aberrations to remain below $0.4\ \mathrm{arcsec}$ to deliver seeing-limited image quality during the 10-year LSST survey.[^raw] Its Active Optics System (AOS) senses wavefront errors at the four corners of the focal plane using $\pm 1.5\ \mathrm{mm}$ intra- and extra-focal CCD pairs ("donuts") and controls 50 degrees of freedom: 20 bending modes on the primary/tertiary mirror (M1M3), 20 bending modes on the secondary mirror (M2), and rigid-body hexapod motions for both M2 and the Camera.[^raw] While this large parameter space compensates for gravitational and thermal perturbations, imperfect wavefront measurements introduce a large subspace of noise-induced degeneracies where distinct combinations of mirror bending modes and rigid-body misalignments produce nearly indistinguishable wavefront errors.[^raw]

To eliminate excursions within this degenerate subspace, the authors introduce a physically informed rescaling of the sensitivity matrix based on actuator force ranges, mirror flexure, and wavefront influence, followed by Truncated Singular Value Decomposition (TSVD).[^raw] Using simulated wavefronts and a power spectrum analysis comparing true and estimated Zernike wavefronts, they identify mode 25 as the truncation threshold where noise overtakes signal and 99% of the cumulative singular value contribution is reached.[^raw] Operating in this reduced-order characteristic mode basis prioritizes M2 bending modes and hexapod motions over the stiffer M1M3 mirror.[^raw]

When paired with a Proportional-Integral-Derivative (PID) controller tuned via the Ziegler-Nichols method, the reduced-order state estimator converges to optimal image quality while suppressing degenerate mode excursions and maintaining a stable actuator force RMS.[^raw] In contrast, Rubin's baseline Optimal Integral Controller (OIC) achieves FWHM convergence but diverges in the noise-induced degenerate subspace because it penalizes incremental motions rather than the total optical state.[^raw]

## Key Claims & Measurements
- The Rubin Observatory Simonyi Survey Telescope has an $8.4\ \mathrm{m}$ diameter, a $3.5^\circ$ field of view, and an aberration tolerance of $0.4\ \mathrm{arcsec}$ across the focal plane.[^raw]
- The AOS controls 50 degrees of freedom: 20 M1M3 bending modes ($B_{1,1}$–$B_{1,19}$ plus mode 27, driven by 156 force actuators with $\pm 67\ \mathrm{N}$ single-actuator force range), 20 M2 bending modes ($B_{2,1}$–$B_{2,17}$ plus modes 25, 26, and 27, driven by 72 axial and 4 tangential actuators with $\pm 22.5\ \mathrm{N}$ single-actuator force range), and rigid-body hexapod motions for M2 and the Camera.[^raw]
- M2 exhibits substantially higher flexure than M1M3 (ULE glass, $0.1\ \mathrm{m}$ thickness, $3.5\ \mathrm{m}$ diameter, aspect ratio 35, working strength $1000\ \mathrm{psi}$ vs. M1M3 borosilicate glass, $1\ \mathrm{m}$ thickness, $8.4\ \mathrm{m}$ diameter, aspect ratio 8.4, working strength $100\ \mathrm{psi}$), yielding much larger available bending-mode ranges (e.g., $\pm 4.287\ \mu\mathrm{m}$ for $B_{2,1}$ vs. $\pm 0.454\ \mu\mathrm{m}$ for $B_{1,1}$).[^raw]
- Hexapod actuator ranges and resolutions are $\pm 6.7\ \mathrm{mm}$ ($5\ \mu\mathrm{m}$ res.) in X/Y, $\pm 5.9\ \mathrm{mm}$ ($1\ \mu\mathrm{m}$ res.) in Z, $\pm 0.12\ \mathrm{deg}$ ($3.3 \times 10^{-5}\ \mathrm{deg}$ res.) in tip/tilt, and $\pm 0.05\ \mathrm{deg}$ ($30 \times 10^{-5}\ \mathrm{deg}$ res.) in Z-rotation for M2; and $\pm 7.6\ \mathrm{mm}$ ($5\ \mu\mathrm{m}$ res.) in X/Y, $\pm 8.7\ \mathrm{mm}$ ($1\ \mu\mathrm{m}$ res.) in Z, $\pm 0.24\ \mathrm{deg}$ ($8.19 \times 10^{-5}\ \mathrm{deg}$ res.) in tip/tilt, and $\pm 0.1\ \mathrm{deg}$ ($60 \times 10^{-5}\ \mathrm{deg}$ res.) in Z-rotation for the Camera.[^raw]
- Power spectrum analysis of simulated Zernike wavefront estimates shows noise onset near characteristic mode $\tilde{u}_{25}$, with the first noise peak at $\tilde{u}_{30}$ (a quasi-degenerate counter-pistoning of M2 and the Camera), and 99% of the cumulative singular value sum reached at $\tilde{\sigma}_{25}$.[^raw]
- Truncating the rescaled sensitivity matrix at mode 25 reconstructs M2 bending modes, pistoning, and tip/tilt motions while excluding decentering and mapping M1M3 bending perturbations onto M2 and rigid-body motions.[^raw]
- A PID controller tuned with Ziegler-Nichols ultimate gain $K_u = 0.7$ on the reduced-order basis achieves faster convergence and suppresses degenerate-subspace excursions and actuator RMS growth compared to the OIC baseline, at a cost of only $0.005\ \mathrm{arcsec}$ in final FWHM.[^raw]

## Key Equations & Formalism
*(Note: The explicit matrix equations and derivations of the sensitivity-matrix SVD, physical rescaling weights, and effective response matrix were located in the middle sections of the paper not included in the provided source excerpt.)*

- The 50-degree-of-freedom optical state is mapped from Zernike wavefront deviations via a rescaled sensitivity matrix decomposed into characteristic modes $\tilde{u}_i$ with singular values $\tilde{\sigma}_i$, truncated at $i = 25$ ($\tilde{\sigma}_{25}$ capturing 99% of the cumulative singular value sum) to remove the noise-induced degenerate subspace.[^raw]
- The closed-loop PID controller uses gains $K_p$, $K_i$, and $K_d$ derived via the Ziegler-Nichols method from an ultimate gain $K_u = 0.7$, operating on the reduced-order state estimate rather than incremental motions.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $B_{1,i}$ | M1M3 mirror bending modes ($i = 1,\dots,20$) | $\mu\mathrm{m}$ (surface deviation) |
| $B_{2,i}$ | M2 mirror bending modes ($i = 1,\dots,20$) | $\mu\mathrm{m}$ (surface deviation) |
| $u_i$ | Unscaled singular vectors of the sensitivity matrix | dimensionless |
| $\tilde{u}_i$ | Physically rescaled characteristic modes of the sensitivity matrix | dimensionless |
| $\tilde{\sigma}_i$ | Singular values of the rescaled sensitivity matrix | dimensionless |
| $K_p, K_i, K_d$ | Proportional, integral, and derivative PID controller gains | dimensionless |
| $K_u$ | Ultimate gain in Ziegler-Nichols PID tuning ($K_u = 0.7$) | dimensionless |
| $\mathrm{FWHM}$ | Full Width at Half Maximum image quality across corner wavefront sensors | $\mathrm{arcsec}$ |

## Data, Mocks & Tools Used
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Target facility (Simonyi Survey Telescope) and LSST baseline survey elevation sequences.[^raw]
- [GalSim](../entities/galsim.md) — Image simulation software used to model wavefront sensing and noise.[^raw]
- **Batoid** (`entities/batoid`, candidate) — Optical ray-tracing and telescope modeling software.[^raw]
- **Matplotlib** (`entities/matplotlib`, candidate) — Plotting library used for analysis figures.[^raw]
- **NumPy** (`entities/numpy`, candidate) — Numerical array and linear algebra library.[^raw]

## Entities Mentioned
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Primary telescope and survey whose 50-DOF AOS is modeled and controlled.[^raw]
- **LSST Camera (LSSTCam)** (`entities/lsstcam`, candidate) — Camera whose hexapod rigid-body motions and four corner wavefront sensors form part of the AOS.[^raw]
- [DECam](../entities/decam.md) — Blanco Telescope Dark Energy Camera cited as a two-mirror AOS precedent and for initial-iteration loop behavior.[^raw]
- **New Technology Telescope (NTT)** (`entities/ntt`, candidate) — Early ESO telescope implementing active optics.[^raw]
- **Very Large Telescope (VLT)** (`entities/vlt`, candidate) — Early active optics telescope precedent.[^raw]
- [Magellan Telescopes](../entities/magellan.md) — Two-mirror telescopes using active optics alignment.[^raw]
- **VISTA** (`entities/vista`, candidate) — Wide-field telescope cited for secondary-tilt/primary-astigmatism degeneracy and bending-mode exclusion.[^raw]
- **Giant Magellan Telescope (GMT)** (`entities/gmt`, candidate) — Forthcoming telescope planning to exclude degenerate bending modes; potential beneficiary of this framework.[^raw]
- **Extremely Large Telescope (ELT)** (`entities/elt`, candidate) — Forthcoming large telescope noted as a future application of the methodology.[^raw]

## Concepts Covered
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Optical aberrations, corner wavefront sensing, and FWHM image quality control.[^raw]
- **Active Optics System (AOS)** (`concepts/active-optics-system`, candidate) — Open-loop LUT plus closed-loop wavefront-driven correction of mirror figures and rigid-body alignments.[^raw]
- **Wavefront Sensing** (`concepts/wavefront-sensing`, candidate) — Estimating pupil wavefront errors from $\pm 1.5\ \mathrm{mm}$ intra/extra-focal donut images via the Transport of Intensity Equation (TIE).[^raw]
- **Zernike Polynomials** (`concepts/zernike-polynomials`, candidate) — Basis used to express wavefront deviations across the focal plane.[^raw]
- **Truncated Singular Value Decomposition (TSVD)** (`concepts/truncated-svd`, candidate) — Reduced-order inversion of the rescaled sensitivity matrix to suppress noise-induced degeneracies.[^raw]

## Limitations & Caveats
- The PID controller in the reduced-order basis converges to a final FWHM that is $0.005\ \mathrm{arcsec}$ worse than the OIC baseline due to the added parameter-space constraints, though this difference is minimal within FWHM resolution.[^raw]
- A minor correlated oscillation persists between bending modes $B_{1,4}$ and $B_{2,4}$ under PID control, which may require further refinement of the degenerate basis if it proves significant.[^raw]
- True wavefront error cannot be measured directly on-sky, so identifying the noise truncation threshold relies on simulated wavefront comparisons via the TIE approach.[^raw]
- Closed-loop simulations tested only a limited sequence of LSST elevations; longer simulations are needed to evaluate actuator range-limit risks and potential safeguards such as Model Predictive Control (MPC).[^raw]
- On-sky validation during Rubin Observatory commissioning remains future work.[^raw]

## Key Figures
- `M1M3_bendingmodes_cbar.png` — The 20 M1M3 bending modes used in the Rubin AOS (first 19 in sequence plus mode 27), showing discontinuities at the primary/tertiary boundary.[^raw]
- `M2_bendingmodes_cbar.png` — The 20 M2 bending modes used in the Rubin AOS (first 17 in sequence plus modes 25, 26, and 27).[^raw]
- `sensitivity_matrix.png` — Sensitivity matrix at corner R00 of the Rubin focal plane, split between hexapod motions and mirror bending modes.[^raw]
- `original_svd.png` — Singular value decomposition of the unscaled sensitivity matrix.[^raw]
- `weighted_svd.png` — Singular value decomposition of the physically rescaled sensitivity matrix, illustrating characteristic modes including $\tilde{u}_{30}$ (quasi-degenerate M2/Camera pistoning).[^raw]
- `power_spectrum.png` — Power spectrum and cumulative singular value sum establishing the noise truncation threshold at mode 25 ($\tilde{\sigma}_{25}$, 99% cumulative contribution).[^raw]
- `vvt.png` — Effective response matrices comparing true vs. estimated degrees of freedom for unscaled and scaled sensitivity matrices after truncation at mode 25.[^raw]
- `controller.png` — Multi-iteration comparison of OIC and PID controllers across FWHM image quality, degree-of-freedom excursions, and M1M3/M2 actuator force RMS.[^raw]

[^raw]: Megias Homar, Guillem (2024). "The Active Optics System on the Vera C. Rubin Observatory: Optimal Control of Degeneracy among the Large Number of Degrees of Freedom." 2024ApJ...974..108M.
