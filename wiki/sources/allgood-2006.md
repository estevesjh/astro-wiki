---
type: Source
title: "The shape of dark matter haloes: dependence on mass, redshift, radius and formation"
description: "Quantifies the mass, redshift, sigma_8, radial, and formation-history dependence of dark matter halo shapes across six dissipationless LCDM N-body simulations."
tags: ["cosmology", "halo-shapes", "n-body-simulations"]
aliases: ["2006MNRAS.367.1781A", "astro-ph/0508497"]
bibcode: "2006MNRAS.367.1781A"
arxiv: "astro-ph/0508497"
doi: ""
year: 2006
first_author: "\parbox[t]\textwidth{Brandon Allgood"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:51:53Z }
resource: "https://ui.adsabs.harvard.edu/abs/2006MNRAS.367.1781A"
sources:
  - id: "raw"
    resource: "../../raw/2006MNRAS.367.1781A"
    title: "The shape of dark matter haloes: dependence on mass, redshift, radius and formation"
    author: "human:allgood"
    last_modified: "2006-01-01T00:00:00Z"
---

# \parbox[t]\textwidth{Brandon Allgood (2006): The shape of dark matter haloes: dependence on mass, redshift, radius and formation

## Summary

This paper investigates the three-dimensional shapes of isolated dark matter halos across three orders of magnitude in mass ($M_{\rm vir} = 9.0 \times 10^{11} - 2.0 \times 10^{14}\,h^{-1}\,M_\odot$) and redshifts $z = 0 - 3$ using six high-resolution dissipationless $\Lambda$CDM N-body simulations run with the Adaptive Refinement Tree (ART) code.[^raw] By iteratively deforming an ellipsoidal search volume via the reduced inertia tensor $\tilde{I}_{ij}$ starting from $0.3 R_{\rm vir}$ (keeping the major axis fixed), the authors measure the principal axes $a \geq b \geq c$ and axial ratios $s \equiv c/a$ and $q \equiv b/a$ for halos resolved with $N_p \geq 7000$ particles within $R_{\rm vir}$.[^raw]

The authors find that the mass, redshift, and $\sigma_8$ ($\sigma_8 = 0.75$ and $0.9$) dependences of the mean smallest-to-largest axial ratio $\langle s \rangle$ at $0.3 R_{\rm vir}$ are unified by a single power-law scaling with $M_{\rm vir} / M_*(z, \sigma_8)$, where $M_*$ is the characteristic nonlinear mass.[^raw] Most halos are prolate—especially for $M_{\rm vir} > M_*$—and their spatial principal axes align closely with those of the velocity anisotropy tensor, while their angular momentum vector aligns with the minor axis $c$, pointing to anisotropic merging as the primary driver of halo shapes.[^raw]

Finally, by tracking individual halos across $\sim 100$ simulation snapshots and determining their formation scalefactor $a_c$, the study shows that earlier-forming halos are more spherical at $z = 0$ and evolve toward sphericity more rapidly after $a_c$.[^raw] The authors also compare their iterative ellipsoidal methodology against previous studies and demonstrate that apparent discrepancies in the literature stem primarily from methodological differences (such as spherical versus ellipsoidal windows and weighted versus unweighted inertia tensors).[^raw]

## Key Claims & Measurements

- **Unified $\langle s \rangle$ scaling relation:** At $0.3 R_{\rm vir}$, the mean smallest-to-largest axis ratio follows $\langle s \rangle = (0.54 \pm 0.02)(M_{\rm vir}/M_*)^{-0.050 \pm 0.003}$ (quoted as $0.54 \pm 0.03$ in the concluding summary), where redshift and $\sigma_8$ dependences enter solely through $M_*(z, \sigma_8)$.[^raw]
- **Intrinsic scatter:** The distribution of $s$ in fixed mass and redshift bins is well described by a Gaussian with dispersion $\sigma \approx 0.1$ across all masses and redshifts.[^raw]
- **Galaxy-mass halos at $z = 0$:** Galaxy-scale halos have $\langle s \rangle \sim 0.6$ with dispersion $0.1$, consistent with Sagittarius stream M-giant constraints ($s = 0.6$) but $\sim 2\sigma$ less spherical than oblate Milky Way estimates ($q \gtrsim 0.8$) unless baryonic cooling significantly rounds the inner halo.[^raw]
- **Triaxiality and dynamics:** Using the triaxiality parameter $T$, the majority of halos are prolate, with the prolate fraction increasing above $M_*$; angular momentum correlates strongly with the minor axis $c$, and all three principal axes of the velocity anisotropy tensor align closely with the spatial principal axes.[^raw]
- **Radial dependence:** Mean halo shapes become shallower with mass and more spherical at larger radii, while higher-mass (dynamically younger) halos exhibit a steeper radial gradient in shape than lower-mass halos.[^raw]
- **Post-formation shape evolution:** Tracking individual halos through $\sim 100$ snapshots shows that for $a > a_c + 0.1$, halo sphericity evolves as $\langle s \rangle(a) \propto (a - a_c)^\nu$ with $\nu = 1.74 \times a_c^{-0.3}$, independent of final halo mass.[^raw]
- **Resolution threshold:** Monte Carlo and convergence tests show an artificial turnover at $\sim 3000$ particles within $R_{\rm vir}$ ($\sim 1000$ particles within $0.3 R_{\rm vir}$) and a slight spherical bias below $n_p < 7000$; requiring $N_p \geq 7000$ keeps the reduced-tensor bias in $s$ to $\leq 0.01$ at $M_{\rm vir} \sim 10^{11.9}\,h^{-1}\,M_\odot$ (and $0.03$ at $\sim 1000$ particles).[^raw]

## Key Equations & Formalism

- **Reduced inertia tensor and elliptical radius:**
  $$\tilde{I}_{ij} \equiv \sum_{n} \frac{x_{i,n} x_{j,n}}{r_n^2}, \qquad r_n = \sqrt{x_n^2 + y_n^2/q^2 + z_n^2/s^2}$$
  where $x_{i,n}$ are particle coordinates in the eigenvector frame, $q \equiv b/a$ and $s \equiv c/a$ are the axial ratios ($a \geq b \geq c$), and $r_n$ is the elliptical distance from the halo centre.[^raw]
- **NFW density profile and virial overdensity:**
  $$\rho_{\rm NFW}(r) = \frac{\rho_s}{(r/r_s)(1+r/r_s)^2}, \qquad M_{\rm vir} = \frac{4\pi}{3}\Delta_{\rm vir}\rho_o R_{\rm vir}^3$$
  where $\rho_s$ and $r_s$ are the NFW scale density and radius, $\rho_o(z) = \Omega_m(z)\rho_c(z)$ is the mean matter density, and $\Delta_{\rm vir}(0) \approx 337$ for the adopted $\Lambda$CDM cosmology ($\Omega_m = 0.3$, $\Omega_\Lambda = 0.7$, $h = 0.7$).[^raw]
- **Mean axial ratio–mass–redshift relation:**
  $$\langle s \rangle(M_{\rm vir}, z) = (0.54 \pm 0.03) \left(\frac{M_{\rm vir}}{M_*(z)}\right)^{-0.050 \pm 0.003}$$
  where $M_*(z)$ is the characteristic nonlinear mass at redshift $z$ (and normalization $\sigma_8$).[^raw]
- **Post-formation shape evolution ($a > a_c + 0.1$):**
  $$\langle s \rangle(a) \propto (a - a_c)^\nu, \qquad \nu = 1.74 \times a_c^{-0.3}$$
  where $a$ is the cosmological scalefactor and $a_c$ is the halo formation scalefactor.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $a, b, c$ | Principal ellipsoid semi-axes ($a \geq b \geq c$) | $h^{-1}\,{\rm kpc}$ or $h^{-1}\,{\rm Mpc}$ |
| $s$ | Smallest-to-largest axial ratio ($c/a$) | dimensionless |
| $q$ | Intermediate-to-largest axial ratio ($b/a$) | dimensionless |
| $p$ | Smallest-to-intermediate axial ratio ($c/b$) | dimensionless |
| $\tilde{I}_{ij}$ | Reduced (elliptically weighted) inertia tensor | dimensionless |
| $r_n$ | Elliptical distance of particle $n$ in eigenvector frame | $h^{-1}\,{\rm kpc}$ or $h^{-1}\,{\rm Mpc}$ |
| $M_{\rm vir}$ | Virial halo mass within $R_{\rm vir}$ | $h^{-1}\,M_\odot$ |
| $R_{\rm vir}$ | Virial radius enclosing mean density $\Delta_{\rm vir}\rho_o$ | $h^{-1}\,{\rm kpc}$ or $h^{-1}\,{\rm Mpc}$ |
| $M_*$ | Characteristic nonlinear mass | $h^{-1}\,M_\odot$ |
| $\sigma_8$ | RMS matter fluctuation in $8\,h^{-1}\,{\rm Mpc}$ spheres | dimensionless |
| $a_c$ | Halo formation scalefactor | dimensionless |
| $T$ | Triaxiality parameter | dimensionless |

## Data, Mocks & Tools Used

- [Adaptive Refinement Tree (ART)](../entities/art.md) — N-body simulation code used to run all six dissipationless $\Lambda$CDM boxes ($\text{L80}_{0.75}$, $\text{L80}_{0.9a}$, $\text{L80}_{0.9b}$, $\text{L200}_{0.9}$, $\text{L120}_{0.9}$, and the $\text{L120}_{0.9r}$ zoomed subregion).[^raw]
- **Bound Density Maximum (BDM)** (`entities/bdm`, candidate) — Halo and subhalo finder used to identify density maxima ($r_{\rm min} = 50\,h^{-1}\,{\rm kpc}$), remove unbound particles iteratively, and classify host versus subhalos.[^raw]
- **smooth** (`entities/smooth`, candidate) — Publicly available SPH 32-nearest-neighbour density estimator used as the first step in BDM halo identification.[^raw]

## Entities Mentioned

- [Adaptive Refinement Tree (ART)](../entities/art.md) — Primary N-body simulation code.[^raw]
- **Bound Density Maximum (BDM)** (`entities/bdm`, candidate) — Halo and subhalo identification algorithm.[^raw]
- **smooth** (`entities/smooth`, candidate) — SPH density estimation tool.[^raw]
- [CFHTLS](../entities/cfhtls.md) — Referenced as the ongoing Canada-France Legacy survey for galaxy-galaxy weak lensing shape measurements.[^raw]

## Concepts Covered

- [NFW Profile](../concepts/nfw-profile.md) — Fit to bound halo density profiles out to $R_{500}$ and used to generate Monte Carlo ellipsoidal halos for resolution tests.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Discussed via literature comparisons of gas cooling and star formation, which increase $s$ in halo centres relative to dissipationless runs.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Used to determine the $\gtrsim 50$-particle completeness limit of the BDM halo catalog.[^raw]
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — Cited as an observational probe of halo asphericity at higher redshift (e.g., $\langle \epsilon \rangle = 0.20^{+0.04}_{-0.05}$).[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Mentioned in relation to prior clustering studies using the $\text{L80}_{0.75}$ simulation.[^raw]
- **Halo Shapes & Triaxiality** (`concepts/halo-shapes`, candidate) — Core subject: mass, redshift, $\sigma_8$, radial, and formation-time dependence of $s$, $q$, and $T$.[^raw]
- **Velocity Anisotropy** (`concepts/velocity-anisotropy`, candidate) — Principal axes of the velocity anisotropy tensor shown to align closely with the spatial halo axes.[^raw]
- **Halo Formation Time** (`concepts/halo-formation-time`, candidate) — Parameterized by $a_c$ and linked to present-day sphericity and post-formation shape evolution.[^raw]

## Limitations & Caveats

- **Dissipationless (dark-matter-only) physics:** The simulations neglect baryonic cooling and star formation, which prior studies indicate can increase $s$ by $\leq 0.09$ at $R > 0.3 R_{\rm vir}$ and up to $0.2 - 0.3$ in inner regions (though affected by uncertain over-cooling).[^raw]
- **Cosmic variance in $\text{L80}_{0.75}$ and $\text{L80}_{0.9a}$:** Both boxes were initialized with slightly above-average large-scale power; $\text{L80}_{0.9a}$ was stopped at $z = 0.1$ to avoid large-scale nonlinearity, necessitating $\text{L80}_{0.9b}$ for $z = 0$ statistics.[^raw]
- **Resimulation selection & mass resolution:** The $\text{L120}_{0.9r}$ subregion was chosen to exclude halos with $M_{\rm vir} > 10^{13}\,h^{-1}\,M_\odot$, and halos with $N_p < 7000$ within $R_{\rm vir}$ are excluded to avoid resolution-driven spherical/aspherical biases.[^raw]
- **Incomplete explanation of scatter:** Mass accretion history ($a_c$) alone does not fully explain the $\sigma \approx 0.1$ dispersion in $s$ at fixed mass, indicating that three-dimensional accretion geometry is also required.[^raw]

## Key Figures

- `JSshells.eps` — Figure included in the raw arXiv source directory (caption not present in the extracted text excerpt).[^raw]

[^raw]: \parbox[t]\textwidth{Brandon Allgood (2006). "The shape of dark matter haloes: dependence on mass, redshift, radius and formation." 2006MNRAS.367.1781A.
