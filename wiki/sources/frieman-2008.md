---
type: Source
title: "Dark energy and the accelerating universe."
description: "Comprehensive review of the observational evidence for cosmic acceleration, theoretical explanations including vacuum energy, dynamical dark energy, and modified gravity, and future cosmological probes."
tags: ["cosmology", "dark-energy", "cosmic-acceleration"]
aliases: ["2008ARA&A..46..385F", "0803.0982"]
bibcode: "2008ARA&A..46..385F"
arxiv: "0803.0982"
doi: "10.1146/annurev.astro.46.060407.145243"
year: 2008
first_author: "Frieman, J. A."
journal: "ARA&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:52:32Z }
resource: "https://ui.adsabs.harvard.edu/abs/2008ARA&A..46..385F"
sources:
  - id: "raw"
    resource: "../../raw/2008ARA&A..46..385F"
    title: "Dark energy and the accelerating universe."
    author: "human:frieman"
    last_modified: "2008-01-01T00:00:00Z"
---

# Frieman (2008): Dark energy and the accelerating universe.

## Summary
This review synthesizes the observational discovery, theoretical foundations, and future experimental prospects for cosmic acceleration ten years after Type Ia supernova observations first revealed that the expansion of the Universe is speeding up.[^raw] Within the standard Friedmann-Robertson-Walker (FRW) cosmological framework, the Universe is spatially flat and composed of approximately 4% baryons, 20% dark matter, and 76% dark energy.[^raw] The authors frame cosmic acceleration as pointing either to a new energy component with large negative pressure ($w < -1/3$) or to a breakdown of General Relativity on cosmological scales.[^raw]

The review establishes the basic FRW equations governing expansion history, cosmological distances, and the linear growth of structure, highlighting how dark energy suppresses structure growth via Hubble damping once it dominates at $z \lesssim 0.5$.[^raw] It summarizes combined observational constraints from supernovae, galaxy clusters, large-scale structure, and the cosmic microwave background (CMB), and contrasts vacuum energy ($\Lambda$, plagued by the cosmological constant problem) with dynamical scalar fields and modified gravity.[^raw] Finally, it outlines the Fisher matrix and Dark Energy Task Force (DETF) Figure of Merit (FoM) formalisms used to forecast how future surveys using supernovae, weak lensing, baryon acoustic oscillations (BAO), and galaxy clusters will test whether dark energy differs from a cosmological constant and whether General Relativity remains self-consistent.[^raw]

## Key Claims & Measurements
- **Cosmic energy budget:** In the consensus cosmological model, the Universe is spatially flat and composed of 4% baryons, 20% dark matter, and 76% dark energy ($\Omega_{\rm DE} = 0.76 \pm 0.02$).[^raw]
- **Constant equation of state:** Combining current data under a flat model with constant $w$ yields $w \approx -1 \pm 0.1\,\text{(stat)} \pm 0.1\,\text{(sys)}$, indicating that cosmic acceleration began at $z \sim 0.4$ (cosmic age $t \sim 10\,\text{Gyr}$); this result is robust to dropping any single probe or relaxing spatial flatness.[^raw]
- **Time-varying equation of state:** Parameterizing $w(z) = w_0 + w_a(1 - a)$ weakens current constraints to $\Omega_{\rm DE} \approx 0.7 \pm 0.15$, $w_0 \approx -1 \pm 0.2$, and $w_a \approx 0 \pm 1$, providing no current evidence for evolution in $w$.[^raw]
- **Cosmological eras:** The Universe transitioned from radiation domination ($z \gtrsim 3000$, $a \propto t^{1/2}$) to matter domination ($3000 \gtrsim z \gtrsim 0.5$, $a \propto t^{2/3}$) and then to dark energy domination ($z \lesssim 0.5$); last scattering occurs at $z_{\rm LS} \simeq 1100$ ($t(z_{\rm LS}) \simeq 380{,}000\,\text{yr}$).[^raw]
- **Cosmological constant discrepancy:** Quantum field theory estimates for the vacuum energy density are at least 60 orders of magnitude larger than the observed dark energy density (and in some cases infinite).[^raw]
- **Scalar field mass scale:** Dynamical scalar field models of dark energy require an ultralight particle with mass $m \lesssim H_0 \sim 10^{-33}\,\text{eV}$, whose coupling to matter is constrained by astrophysical and cosmological observations to be at most of gravitational strength.[^raw]
- **Future survey forecasts:** Planned ground- and space-based experiments (such as JDEM and LSST, costing over one billion dollars) are projected to constrain the pivot equation-of-state parameter $w_p$ at the percent level and its variation $w_a$ at the 10% level.[^raw]

## Key Equations & Formalism
- **Friedmann equations** (governing the cosmic scale factor $a(t)$ in General Relativity for an FRW metric with curvature $k$, total energy density $\rho$, total pressure $p$, and cosmological constant $\Lambda = 8\pi G\rho_{\rm VAC} = -8\pi G p_{\rm VAC}$):
  $$H^2 = \left(\frac{\dot{a}}{a}\right)^2 = \frac{8\pi G\rho}{3} - \frac{k}{a^2} + \frac{\Lambda}{3}, \qquad \frac{\ddot{a}}{a} = -\frac{4\pi G}{3}(\rho + 3p) + \frac{\Lambda}{3}$$
  where $H \equiv \dot{a}/a$ is the Hubble parameter; cosmic acceleration ($\ddot{a} > 0$) requires $p < -\rho/3$, i.e., $w < -1/3$.[^raw]
- **Deceleration parameter** (measuring the second derivative of expansion in terms of component density fractions $\Omega_i(z)$ and equation-of-state parameters $w_i(z)$):
  $$q(z) \equiv -\frac{\ddot{a}}{a H^2} = \frac{1}{2}\sum_i \Omega_i(z)\left[1 + 3w_i(z)\right]$$
  where $w_i \equiv p_i/\rho_i$.[^raw]
- **Comoving distance** (for a spatially flat Universe, $k=0$, with constant dark energy equation of state $w$):
  $$r(z) = \frac{1}{H_0}\int_0^z \frac{dz'}{\sqrt{\Omega_{\rm M}(1+z')^3 + (1-\Omega_{\rm M})(1+z')^{3(1+w)} + \Omega_{\rm R}(1+z')^4}}$$
  where $\Omega_{\rm M}$ is the present non-relativistic matter density fraction and $\Omega_{\rm R} \simeq 0.8 \times 10^{-4}$ is the present radiation density fraction.[^raw]
- **Linear growth of matter perturbations** (for sub-horizon Fourier modes $\delta_k$ in General Relativity):
  $$\ddot{\delta}_k + 2H\dot{\delta}_k - 4\pi G \rho_{\rm M} \delta_k = 0$$
  where dark energy suppresses perturbation growth through the Hubble damping term $2H\dot{\delta}_k$ once dark energy dominates at $1 + z = (\Omega_{\rm M}/\Omega_{\rm DE})^{1/3w}$.[^raw]
- **DETF Figure of Merit and Fisher information matrix** (used to compare the constraining power of dark energy experiments):
  $${\rm FoM} \propto \left[\sigma(w_0)\sigma(w_a)\right]^{-1} \propto \left(\det F^{w_0 w_a}\right)^{1/2}, \qquad F_{ij} \equiv \left\langle -\frac{\partial^2 \ln \mathcal{L}}{\partial p_i \partial p_j}\right\rangle = \boldsymbol{\mu}_{,i}^T \mathbf{C}^{-1} \boldsymbol{\mu}_{,j} + \frac{1}{2}{\rm Tr}\left[\mathbf{C}^{-1}\mathbf{C}_{,i}\mathbf{C}^{-1}\mathbf{C}_{,j}\right]$$
  where $F^{w_0 w_a}$ is the Fisher matrix projected onto the $(w_0, w_a)$ plane, $\mathcal{L}$ is the Gaussian log-likelihood, $\boldsymbol{\mu}$ is the mean observable vector, and $\mathbf{C}$ is the covariance matrix.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $a(t)$ | Cosmic scale factor | dimensionless ($a = 1$ today) |
| $z$ | Cosmological redshift ($1 + z = 1/a$) | dimensionless |
| $H(z), H_0$ | Hubble parameter and present value ($100\,h\,\text{km}\,\text{s}^{-1}\,\text{Mpc}^{-1}$) | $\text{km}\,\text{s}^{-1}\,\text{Mpc}^{-1}$ ($c=1$ units in equations) |
| $q(z), q_0$ | Deceleration parameter ($-\ddot{a}/(a H^2)$) and present value | dimensionless |
| $\Lambda$ | Einstein's cosmological constant ($\Lambda = 8\pi G\rho_{\rm VAC}$) | $\text{length}^{-2}$ ($c=1$ units) |
| $\rho_{\rm crit}$ | Present critical energy density ($3H_0^2/(8\pi G)$) | $\text{g}\,\text{cm}^{-3}$ or $\text{GeV}^4$ |
| $\Omega_{\rm M}, \Omega_{\rm DE}, \Omega_{\rm R}$ | Present density fractions of matter, dark energy, and radiation | dimensionless ($\rho_i/\rho_{\rm crit}$) |
| $w, w_0, w_a, w_p$ | Dark energy equation-of-state parameter ($p/\rho$), CPL parameters, and pivot value | dimensionless ($w(z) = w_0 + w_a(1-a)$) |
| $r(z), d_L(z), d_A(z)$ | Comoving, luminosity, and angular-diameter distances | $\text{Mpc}$ or $h^{-1}\,\text{Mpc}$ |
| $\delta_k$ | Fourier mode of fractional matter density perturbation | dimensionless |
| $F_{ij}$ | Fisher information matrix for parameter vector $p_i$ | $\text{parameter}^{-2}$ |
| $\mathbf{C}$ | Covariance matrix of cosmological observables | $\text{observable}^2$ |

## Data, Mocks & Tools Used
- [Dark Energy Task Force (DETF)](../entities/detf.md) — Adopted its $(w_0, w_a)$ inverse-area Figure of Merit (FoM) to compare the constraining power of Stage IV dark energy surveys.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Highlighted (alongside JDEM) as a flagship next-generation Stage IV ground-based project capable of achieving percent-level precision on $w_p$ and 10% precision on $w_a$.[^raw]
- **Joint Dark Energy Mission (JDEM)** (`entities/jdem`, candidate) — Discussed as a proposed Stage IV space-based dark energy mission.[^raw]

## Entities Mentioned
- [Dark Energy Task Force (DETF)](../entities/detf.md) — Defined the standard $(w_0, w_a)$ Figure of Merit benchmark for comparing dark energy experiments.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Discussed as a planned $> \$1\text{B}$ ground-based dark energy survey.[^raw]
- **Joint Dark Energy Mission (JDEM)** (`entities/jdem`, candidate) — Discussed as a planned $> \$1\text{B}$ space-based dark energy mission.[^raw]

## Concepts Covered
- [Dark Energy](../concepts/dark-energy.md) — Central subject of the review, encompassing vacuum energy, dynamical scalar fields, and alternative explanations for cosmic acceleration.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Parameterized via constant $w$ and time-varying $w(z) = w_0 + w_a(1-a)$, with current constraints and future forecast targets.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Reviewed as a standard-ruler geometric probe of dark energy, subject to galaxy biasing, non-linearity, and redshift-space distortions.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak gravitational lensing reviewed as a probe of both cosmic geometry and structure growth, limited by shape measurement, photo-$z$, and matter power spectrum systematics.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Galaxy cluster counts and comoving volume elements reviewed as dark energy probes, limited by mass-observable scaling uncertainties.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Fisher matrix formalism and covariance matrix $\mathbf{C}$ presented in the Appendix for forecasting parameter uncertainties and degeneracies.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Identified as a key source of systematic error for weak lensing dark energy measurements.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Noted as a systematic error affecting BAO measurements.[^raw]
- [Galaxy Bias](../concepts/galaxy-bias.md) — Noted as a systematic error affecting BAO measurements.[^raw]

## Limitations & Caveats
- **Absence of compelling theory:** There is currently no compelling fundamental theory of dark energy, nor any self-consistent modified-gravity theory that simultaneously explains cosmic acceleration and satisfies all existing gravitational tests.[^raw]
- **Cosmological constant problem:** Quantum field theory predicts a vacuum energy density at least 60 orders of magnitude larger than observed (or infinite), leaving the smallness of $\Lambda$ unexplained.[^raw]
- **Probe-specific systematics:** All dark energy probes are limited by systematic uncertainties—luminosity evolution and dust extinction (Type Ia supernovae); shape measurement, photometric redshift errors, and non-linear matter power spectrum modeling (weak lensing); galaxy biasing, non-linearity, and redshift-space distortions (BAO); and uncertain mass-observable relations (galaxy clusters).[^raw]
- **Weak clustering prospects:** While detecting dark energy clustering would rule out vacuum energy, dynamical dark energy is expected to cluster only weakly on the largest scales, making clustering a difficult observational probe.[^raw]
- **Fisher matrix approximation:** The Fisher matrix formalism assumes a Gaussian likelihood near its peak and underestimates true parameter errors and degeneracies when uncertainties are large and constraint contours become non-elliptical ("banana-shaped"), requiring Monte Carlo methods instead.[^raw]
- **Truncated source text:** The middle sections of the raw LaTeX source (covering historical context, detailed current observational probes, theoretical models, and future survey specifics) were truncated in the input context, limiting extraction of intermediate figures and section-level details.[^raw]

## Key Figures
- `Vphi.eps` — Scalar field potential figure present in the raw LaTeX source directory (referenced as an available figure; detailed caption not present in the truncated text).[^raw]

[^raw]: Frieman, J. A. (2008). "Dark energy and the accelerating universe.." 2008ARA&A..46..385F.
