---
type: Source
title: "Accelerating Universes with Scaling Dark Matter"
description: "Analyzes the critical points, background age constraints, and luminosity-distance degeneracies of Friedmann-Robertson-Walker universes with constant or time-varying dark-energy equation of state w_X < -1/3, demonstrating that resolving a varying w_X(z) requires percent-level d_L(z) measurements at 1 < z < 2 and independent constraints on Omega_{m,0}."
tags: ["cosmology", "dark-energy", "equation-of-state"]
aliases: ["2001IJMPD..10..213C", "gr-qc/0009008"]
bibcode: "2001IJMPD..10..213C"
arxiv: "gr-qc/0009008"
doi: "10.48550/arXiv.gr-qc/0009008"
year: 2001
first_author: "Chevallier, Michel"
journal: "IJMPD"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:50:01Z }
resource: "https://ui.adsabs.harvard.edu/abs/2001IJMPD..10..213C"
sources:
  - id: "raw"
    resource: "../../raw/2001IJMPD..10..213C"
    title: "Accelerating Universes with Scaling Dark Matter"
    author: "human:chevallier"
    last_modified: "2001-01-01T00:00:00Z"
---

# Chevallier (2001): Accelerating Universes with Scaling Dark Matter

## Summary
This paper investigates homogeneous and isotropic Friedmann-Robertson-Walker (FRW) cosmologies containing dustlike matter ($p = 0$) and a dominant $X$-component with negative pressure ($-1 \le w_X < -1/3$) capable of driving present-day cosmic acceleration.[^raw] Casting the dimensionless Friedmann equations into a one-dimensional Hamiltonian system with $x \equiv a/a_0$, the authors classify all critical points ($\dot{x}_{\mathrm{cr}} = \dot{p}_{\mathrm{cr}} = 0$) for constant $w_X$ across open, flat, and closed geometries, identifying regimes that admit past or future quasi-static ("loitering") stages and demonstrating that flat expanding universes with $\Omega_{m,0} < 1$ and constant $-1 \le w_X < -1/3$ expand eternally.[^raw]

To evaluate observational discriminants among models with different $w_X$, the authors examine the present age of the universe $t_0$, the age-redshift relation $t(z)$ against high-redshift objects, and the luminosity distance $d_L(z)$.[^raw] Introducing a phenomenological time-varying equation of state $w_X(x) = -1 + \alpha + \beta(1 - x)$ [i.e., $w_X(z) = -1 + \alpha + \beta z/(1+z)$], they show that strong parameter degeneracies in $d_L(z)$ up to $z \sim 1$ prevent clean separation between constant and varying $w_X$, establishing that percent-level measurements in the range $1 < z < 2$ combined with independent constraints on $\Omega_{m,0}$ ($\Delta\Omega_{m,0} \ll 0.1$ assuming flatness) are required to detect time evolution in $w_X$.[^raw]

## Key Claims & Measurements
- **Best-fit flat $\Lambda$ baseline and acceleration threshold:** Type Ia Supernovae data assuming flatness yield a best-fit cosmological-constant model of $(\Omega_{\Lambda,0}, \Omega_{m,0}) = (0.72, 0.28)$, while a true vacuum-energy $\Lambda$ term is $\sim 123$ orders of magnitude smaller than its natural Planck-scale value $M_{\mathrm{pl}}^4$.[^raw] For $(\Omega_{m,0}, \Omega_{X,0}) = (0.3, 0.7)$, present-day cosmic acceleration requires $w_X < -0.47$ (roughly $w_X < -0.5$ given $\Omega_{m,0} \sim 0.3$ and near-flatness from CMB acoustic-peak measurements).[^raw]
- **Onset of acceleration:** For $(\Omega_{m,0}, \Omega_{X,0}) = (0.3, 0.7)$, accelerated expansion begins at $z_a = 0.671$ for a cosmological constant ($w_X = -1$) and at $z_a = 0.414$ for $w_X = -0.6$, illustrating the cosmic coincidence problem.[^raw]
- **Critical points and loitering stages:** For $0 < \Omega_{m,0} < 1$ ($\beta < 0$), there is one critical point with $x_{\mathrm{cr}} < 1$ (quasi-static stage possible only in the past); for $\Omega_{m,0} > 1$ ($0 < \beta < 1$), two critical points exist with $x_{\mathrm{cr}} < 1$ and $x_{\mathrm{cr}} > 1$.[^raw] As an explicit example with $w_X = -2/3$ and $\Omega_{m,0} = 2$, loitering occurs in the past at $z \approx 0.70$ for $\Omega_{X,0} = 5.8284\dots$ and in the future at $x \approx 3.41$ for $\Omega_{X,0} = 0.17157\dots$.[^raw]
- **Age of the universe ($t_0$ and $t(z)$):** A flat model with $(\Omega_{\Lambda,0}, \Omega_{m,0}) = (0.72, 0.28)$ and $0.6 \le h \le 0.7$ has age $13.7 \le t_0 \le 16\,\mathrm{Gyr}$, nearly 50% older than a flat matter-dominated universe.[^raw] High-redshift age bounds from radio galaxy 53W091 ($t \ge 3.5\,\mathrm{Gyr}$ at $z = 1.55$) and a quasar ($t \ge 1.3\,\mathrm{Gyr}$ at $z = 3.62$) are satisfied by all displayed $w_X < -1/3$ models for $0.6 \le h \le 0.7$ (with $\Omega_{m,0} = 0.4, w_X = -0.6$ borderline at $h = 0.7$), whereas a flat purely matter-dominated universe fails for $h = 0.65 \pm 0.05$.[^raw]
- **Resolving variable vs. constant $w_X(z)$ with $d_L(z)$:** Varying $(\Omega_{m,0}, w_X)$ produces degeneracies in $d_L(z)$ up to $z \sim 1$, and even a strongly varying $w_X$ ($\alpha = 0, \beta = 0.5$) is nearly indistinguishable from $w_X = -1$ at $z \lesssim 1$.[^raw] Percent-level $d_L(z)$ measurements at $1 < z < 2$ (as targeted by SNAP up to $z = 1.7$) plus independent knowledge of $\Omega_{m,0}$ with $\Delta\Omega_{m,0} \ll 0.1$ might distinguish $\beta = 0.5$ from constant $w_X$, whereas $\beta \sim 0.1$ remains a technological challenge.[^raw]

## Key Equations & Formalism
- **Dimensionless Friedmann equations and acceleration condition:**
  $$\dot{x}^2 = \Omega_{m,0} x^{-1} + \Omega_{X,0} x^{-(1+3w_X)} + \Omega_{k,0}, \qquad \ddot{x} = -\frac{1}{2}\frac{\Omega_{m,0}}{x^2} - \frac{1}{2}\Omega_{X,0}(1 + 3w_X) x^{-2-3w_X}$$
  where $x \equiv a/a_0 = (1+z)^{-1}$ and derivatives are with respect to $T \equiv |H_0| t$, yielding the present-acceleration condition $w_X < -\frac{1}{3}(1 + \Omega_{m,0}/\Omega_{X,0})$ (or $w_X < -\frac{1}{3}\Omega_{X,0}^{-1}$ for a flat universe).[^raw]
- **Acceleration onset redshift:**
  $$z_a = (-1 + 3|w_X|)^{\frac{1}{3|w_X|}} \left(\frac{\Omega_{X,0}}{\Omega_{m,0}}\right)^{\frac{1}{3|w_X|}} - 1$$
  giving the redshift where $\ddot{x} = 0$ for constant $w_X < -1/3$.[^raw]
- **Critical-point equation:**
  $$y^{3|w_X|} + \alpha y + \beta = 0, \qquad y \equiv \left(\frac{\Omega_{X,0}}{\Omega_{m,0}}\right)^{\frac{1}{3|w_X|}} \ge 0$$
  with $\beta \equiv 1 - \Omega_{m,0}^{-1}$ and $\alpha \equiv -3|w_X|(-1 + 3|w_X|)^{\frac{1-3|w_X|}{3|w_X|}}$, governing static/loitering configurations ($\dot{x}_{\mathrm{cr}} = \ddot{x}_{\mathrm{cr}} = 0$).[^raw]
- **Luminosity distance:**
  $$d_L(z) = (1+z) H_0^{-1} |\Omega_k|^{-\frac{1}{2}} \mathcal{S}\left(H_0 |\Omega_k|^{\frac{1}{2}} \int_{(1+z)^{-1}}^1 \frac{dx}{x^2 H(x)}\right)$$
  where $\mathcal{S}(u) = \sin u$, $u$, or $\sinh u$ for closed, flat, or open geometries, respectively.[^raw]
- **Variable equation-of-state toy model:**
  $$w_X = -1 + \alpha + \beta(1 - x), \qquad \rho_X = \rho_{X,0} x^{-3(\alpha + \beta)} e^{-3\beta(1-x)}$$
  where $\alpha$ parameterizes the present-day departure from $w_X = -1$ and $\beta$ parameterizes the time variation of $w_X$ with scale factor $x = (1+z)^{-1}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $x$ | Normalized scale factor $a/a_0 = (1+z)^{-1}$ | dimensionless |
| $T$ | Dimensionless time variable $|H_0| t$ | dimensionless |
| $H_0$ | Present-day Hubble parameter ($h \equiv H_0 / 100\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $w_X$ | Equation-of-state parameter $p_X / \rho_X$ of the $X$-component | dimensionless |
| $\Omega_{m,0}$ | Present-day dustlike matter density parameter $\rho_{m,0}/\rho_{\mathrm{cr},0}$ | dimensionless |
| $\Omega_{X,0}$ | Present-day $X$-component density parameter $\rho_{X,0}/\rho_{\mathrm{cr},0}$ | dimensionless |
| $\Omega_{k,0}$ | Present-day curvature density parameter $-k / (a_0^2 H_0^2)$ | dimensionless |
| $q_0$ | Present-day deceleration parameter ($-\ddot{x}_0$) | dimensionless |
| $z_a$ | Redshift at which cosmic acceleration begins ($\ddot{x} = 0$) | dimensionless |
| $x_{\mathrm{cr}}$ | Critical point of the dimensionless scale factor ($\dot{x}_{\mathrm{cr}} = \dot{p}_{\mathrm{cr}} = 0$) | dimensionless |
| $t_0, t(z)$ | Age of the universe today and at redshift $z$ | $\mathrm{Gyr}$ |
| $d_L(z)$ | Luminosity distance at redshift $z$ | $H_0^{-1}$ (or $\mathrm{Mpc}$) |
| $\alpha, \beta$ | Toy-model parameters in $w_X = -1 + \alpha + \beta(1-x)$ (also auxiliary critical-point parameters in Sec. 2) | dimensionless |

## Data, Mocks & Tools Used
- **Supernova Cosmology Project** (`entities/supernova-cosmology-project`, candidate) — Type Ia supernova Hubble diagram up to $z \sim 1$ providing the flat-$\Lambda$ best fit $(\Omega_{\Lambda,0}, \Omega_{m,0}) = (0.72, 0.28)$[^raw]
- **High-z Supernova Search Team** (`entities/high-z-survey-project`, candidate) — Independent Type Ia supernova measurements indicating present-day cosmic acceleration[^raw]
- **Boomerang** (`entities/boomerang`, candidate) — CMB balloon experiment measuring the first acoustic peak supporting a nearly flat universe[^raw]
- **Maxima** (`entities/maxima`, candidate) — CMB balloon experiment measuring the first acoustic peak supporting a nearly flat universe[^raw]
- **SNAP (Supernova Acceleration Probe)** (`entities/snap`, candidate) — Planned space mission to measure thousands of SNe Ia at percent-level accuracy up to $z = 1.7$[^raw]

## Entities Mentioned
- **Supernova Cosmology Project** (`entities/supernova-cosmology-project`, candidate) — Observational SNe Ia survey cited for cosmic acceleration[^raw]
- **High-z Supernova Search Team** (`entities/high-z-survey-project`, candidate) — Observational SNe Ia survey cited for cosmic acceleration[^raw]
- **Boomerang** (`entities/boomerang`, candidate) — CMB balloon experiment constraining spatial flatness[^raw]
- **Maxima** (`entities/maxima`, candidate) — CMB balloon experiment constraining spatial flatness[^raw]
- **SNAP (Supernova Acceleration Probe)** (`entities/snap`, candidate) — Proposed high-$z$ supernova satellite mission[^raw]

## Concepts Covered
- [Dark Energy](../concepts/dark-energy.md) — Modeled as a perfect-fluid $X$-component with $-1 \le w_X < -1/3$ driving accelerated expansion[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Constant-$w_X$ dynamics and the phenomenological $w_X(x) = -1 + \alpha + \beta(1-x)$ parameterization[^raw]
- **Quintessence** (`concepts/quintessence`, candidate) — Minimally coupled scalar field $\phi$ with potential $V(\phi)$ as a physical candidate for the $X$-component[^raw]
- **Luminosity Distance** (`concepts/luminosity-distance`, candidate) — Background observable $d_L(z)$ used to test constant vs. time-varying $w_X(z)$[^raw]
- **Cosmic Coincidence Problem** (`concepts/cosmic-coincidence-problem`, candidate) — Proximity of the acceleration onset redshift $z_a$ to zero ($z_a \sim 0.4\text{--}0.7$)[^raw]

## Limitations & Caveats
- The relativistic (radiation) component is dropped throughout the dynamical analysis because it is negligible at low redshift.[^raw]
- The dimensionless parameterization $T \equiv |H_0| t$ and $\Omega_{i,0}$ fails in the singular case $H_0 = 0$, and the critical-point equation in $y$ cannot be used when $\Omega_{m,0} = 0$.[^raw]
- In the toy model $w_X = -1 + \alpha + \beta(1-x)$, parameter choices yielding $w_X < -1$ are treated purely phenomenologically and cannot be realized by a minimally coupled scalar field.[^raw]
- The paper explicitly defers a detailed quantitative analysis of statistical feasibility, fitting functions, and full equation-of-state reconstruction from $d_L(z)$ data.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Chevallier, Michel (2001). "Accelerating Universes with Scaling Dark Matter." 2001IJMPD..10..213C.
