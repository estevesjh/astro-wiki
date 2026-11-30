---
type: Source
title: "Dependence of the Outer Density Profiles of Halos on Their Mass Accretion Rate"
description: "Systematic N-body study showing that outer halo density profiles steepen sharply near R_200m with increasing peak height or mass accretion rate, and introducing a fitting formula accurate to ~10% out to 9 R_vir."
tags: ["halo-structure", "dark-matter", "n-body-simulations", "density-profiles"]
aliases: ["2014ApJ...789....1D", "1401.1216"]
bibcode: "2014ApJ...789....1D"
arxiv: "1401.1216"
doi: "10.48550/arXiv.1401.1216"
year: 2014
first_author: "Diemer, Benedikt"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:56:12Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014ApJ...789....1D"
sources:
  - id: "raw"
    resource: "../../raw/2014ApJ...789....1D"
    title: "Dependence of the Outer Density Profiles of Halos on Their Mass Accretion Rate"
    author: "human:diemer"
    last_modified: "2014-01-01T00:00:00Z"
---

# Diemer (2014): Dependence of the Outer Density Profiles of Halos on Their Mass Accretion Rate

## Summary
Diemer & Kravtsov (2014) present a systematic study of the spherically averaged density profiles of $\Lambda$CDM dark matter halos across the radial range $0.1 < r / R_{\mathrm{vir}} < 9$, focusing on the outer regions.[^raw] Using a suite of five dissipationless $N$-body simulations spanning box sizes from $62.5\,h^{-1}\,\mathrm{Mpc}$ to $1000\,h^{-1}\,\mathrm{Mpc}$ (each with $1024^3$ particles), the authors examine median and mean density profiles for isolated halos across $0 < z < 6$ and $M_{\mathrm{vir}} > 1.7 \times 10^{10}\,h^{-1}\,M_\odot$.[^raw]

They demonstrate that the median and mean profiles of halos binned by peak height $\nu$ deviate significantly from universal analytic forms such as the Navarro–Frenk–White (NFW) and Einasto profiles at radii $r \gtrsim 0.5\,R_{200\mathrm{m}}$.[^raw] Specifically, massive or rapidly accreting halos exhibit a sharp steepening of their logarithmic density slope at $r \approx R_{200\mathrm{m}}$, reaching slopes of $-4$ and steeper before flattening at larger radii.[^raw]

The authors also find that the outermost density profiles ($r \gtrsim R_{200\mathrm{m}}$) are remarkably self-similar when radii are rescaled by $R_{200\mathrm{m}}$, whereas the inner profiles are most self-similar when rescaled by $R_{200\mathrm{c}}$.[^raw] They propose a new fitting formula—combining an inner Einasto-like term with a steepening transition term and a power-law outer profile—that reproduces both median and mean halo profiles to $\lesssim 10\%$ accuracy across all studied radii, redshifts, and masses, and note that this outer steepening should be detectable in future weak-lensing analyses of massive clusters as a probe of mass accretion rate.[^raw]

## Key Claims & Measurements
- **Sharp outer steepening:** At radii $r \gtrsim 0.5\,R_{200\mathrm{m}}$, the logarithmic slope $\gamma(r) \equiv d\log\rho / d\log r$ of massive or rapidly accreting halos steepens more sharply than NFW or Einasto predictions, reaching a steepest slope at $r \approx R_{200\mathrm{m}}$ with absolute values of $-4$ and steeper as peak height $\nu$ or mass accretion rate $\Gamma$ increases.[^raw]
- **Radial self-similarity:** Outermost density profiles at $r \gtrsim R_{200\mathrm{m}}$ are self-similar when rescaled by $R_{200\mathrm{m}}$, while inner density profiles are most self-similar when rescaled by $R_{200\mathrm{c}}$.[^raw]
- **Fitting formula accuracy:** The proposed fitting formula describes median and mean profiles of $\nu$-selected or $\Gamma$-selected halo samples to $\lesssim 10\%$ accuracy across $r \lesssim 9\,R_{\mathrm{vir}}$, $0 < z < 6$, and $M_{\mathrm{vir}} > 1.7 \times 10^{10}\,h^{-1}\,M_\odot$ (with deviations slightly exceeding $10\%$ at $z = 6$ near the steepest slope; 8 free parameters achieve $< 5\%$ error at almost all radii).[^raw]
- **Limitations of prior outer-profile models:** For halos with $3.0 < \nu < 3.5$ at $z = 0$, the Tavio et al. (2008) function exhibits errors up to $\approx 35\%$ at $r \sim 1\text{--}2\,R_{200\mathrm{m}}$, while the standard 2-halo term matches the mean profile only to $\approx 20\%$ and overestimates median profiles by larger margins.[^raw]
- **Resolution convergence:** Comparing halo samples of identical mass across the five simulation boxes shows that mean and median profiles of halos with $N_{\mathrm{p}} \geq 1000$ particles within $R_{\mathrm{vir}}$ converge to better than $5\%$ (typically $\approx 3\%$) over $0.1\,R_{\mathrm{vir}} < r < 9\,R_{\mathrm{vir}}$.[^raw]
- **Simulation suite parameters:** Five $1024^3$-particle $\Lambda$CDM runs ($\Omega_{\mathrm{m}} = 0.27$, $\Omega_{\Lambda} = 0.73$, $\Omega_{\mathrm{b}} = 0.0469$, $h = 0.7$, $\sigma_8 = 0.82$, $n_{\mathrm{s}} = 0.95$) with box sizes $L \in \{1000, 500, 250, 125, 62.5\}\,h^{-1}\,\mathrm{Mpc}$, particle masses $m_{\mathrm{p}} \in [1.7 \times 10^7, 7.0 \times 10^{10}]\,h^{-1}\,M_\odot$, and force softenings $\epsilon \in [1.0, 33.0]\,h^{-1}\,\mathrm{kpc}$.[^raw]

## Key Equations & Formalism
- **Peak height ($\nu$):**
  $$\nu \equiv \frac{\delta_{\mathrm{c}}}{\sigma(M, z)} = \frac{\delta_{\mathrm{c}}}{\sigma(M, z = 0) \times D_+(z)}$$
  where $\delta_{\mathrm{c}} = 1.686$ is the spherical top-hat collapse critical overdensity, $D_+(z)$ is the linear growth factor normalized to $D_+(0) = 1$, and $\sigma(M, z)$ is evaluated at $M = M_{\mathrm{vir}}$.[^raw]
- **Linear mass variance ($\sigma^2$):**
  $$\sigma^2(R) = \frac{1}{2\pi^2} \int_0^\infty k^2 P(k) |\tilde{W}(kR)|^2 \, dk$$
  where $P(k)$ is the Eisenstein & Hu (1998) linear matter power spectrum normalized to $\sigma_8 = 0.82$ at $8\,h^{-1}\,\mathrm{Mpc}$, $\tilde{W}(kR)$ is the Fourier transform of the spherical top-hat filter, and $M = (4\pi/3)\rho_{\mathrm{m}}(z=0) R^3$.[^raw]
- **Logarithmic density slope:**
  $$\gamma(r) \equiv \frac{d \log \rho}{d \log r}$$
  computed numerically using a fourth-order Savitzky–Golay filter over 15 radial bins (with Churazov et al. 2010 boundary handling for the 7 innermost and outermost bins).[^raw]
- **2-halo outer profile with power-law correction:**
  $$\rho_{\mathrm{outer}} = \rho_{\mathrm{m}} \left[ b_{\mathrm{e}} \left( \frac{r}{5\,R_{200\mathrm{m}}} \right)^{-s_{\mathrm{e}}} b_{\mathrm{h}}(\nu) \xi_{\mathrm{lin}}(r) + 1 \right]$$
  where $\rho_{\mathrm{m}}$ is the mean matter density, $b_{\mathrm{h}}(\nu)$ is the Tinker et al. (2010) halo bias, $\xi_{\mathrm{lin}}(r)$ is the linear matter correlation function, and $b_{\mathrm{e}}, s_{\mathrm{e}}$ are the excess bias and excess slope parameters.[^raw]
- **Outer profile forced to converge to the 2-halo term at $r \gg 9\,R_{\mathrm{vir}}$:**
  $$\rho_{\mathrm{outer}} = \rho_{\mathrm{m}} \left[ b_{\mathrm{h}}(\nu) \xi_{\mathrm{lin}}(r) \left( 1 + b_{\mathrm{e}} \left( \frac{r}{5\,R_{200\mathrm{m}}} \right)^{-s_{\mathrm{e}}} \right) + 1 \right]$$
  yielding fractional deviations up to $\approx 15\%$ on mean profiles at $r < 9\,R_{\mathrm{vir}}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $r$ | Three-dimensional halo-centric radius | $h^{-1}\,\mathrm{Mpc}$ or $h^{-1}\,\mathrm{kpc}$ |
| $R_{\mathrm{vir}}$, $M_{\mathrm{vir}}$ | Virial radius and enclosed mass ($\Delta_{\mathrm{vir}}(z=0) \approx 358$, $\Delta_{\mathrm{vir}}(z>2) \approx 180$ w.r.t. $\rho_{\mathrm{m}}$) | $h^{-1}\,\mathrm{Mpc}$, $h^{-1}\,M_\odot$ |
| $R_{200\mathrm{m}}$, $M_{200\mathrm{m}}$ | Radius and mass enclosing $200\rho_{\mathrm{m}}$ | $h^{-1}\,\mathrm{Mpc}$, $h^{-1}\,M_\odot$ |
| $R_{200\mathrm{c}}$, $M_{200\mathrm{c}}$ | Radius and mass enclosing $200\rho_{\mathrm{c}}$ | $h^{-1}\,\mathrm{Mpc}$, $h^{-1}\,M_\odot$ |
| $\nu$ | Halo peak height $\delta_{\mathrm{c}} / \sigma(M_{\mathrm{vir}}, z)$ | dimensionless |
| $\Gamma$ | Halo mass accretion rate | dimensionless |
| $\gamma(r)$ | Logarithmic density profile slope $d\log\rho / d\log r$ | dimensionless |
| $r_{\mathrm{s}}, \rho_{\mathrm{s}}$ | Inner profile scale radius and characteristic density | $h^{-1}\,\mathrm{Mpc}$, $h^2\,M_\odot\,\mathrm{Mpc}^{-3}$ |
| $r_{\mathrm{t}}$ | Transition radius of the outer steepening | $h^{-1}\,\mathrm{Mpc}$ |
| $\alpha, \beta, \gamma$ | Einasto inner steepness parameter and transition steepness parameters | dimensionless |
| $b_{\mathrm{e}}, s_{\mathrm{e}}$ | Outer profile normalization / excess bias and excess slope at $5\,R_{200\mathrm{m}}$ | dimensionless |
| $\rho_{\mathrm{m}}, \rho_{\mathrm{c}}$ | Mean matter density and critical density of the universe | $h^2\,M_\odot\,\mathrm{Mpc}^{-3}$ |

## Data, Mocks & Tools Used
- [Bolshoi](../entities/bolshoi.md) — Reference cosmology ($\Omega_{\mathrm{m}} = 0.27$, $\sigma_8 = 0.82$, $h = 0.7$) and independent profile cross-check.[^raw]
- [Gadget2](../entities/gadget2.md) — $N$-body tree-PM code used to run the five $1024^3$ dissipationless $\Lambda$CDM simulations from $z = 49$ with timestep parameter $\eta = 0.025$.[^raw]
- [2LPTic](../entities/2lptic.md) — Second-order Lagrangian perturbation theory code used to generate initial conditions at $z = 49$.[^raw]
- [Rockstar](../entities/rockstar.md) — Phase-space halo finder used to extract isolated halos and subhalos across 100 snapshots per box.[^raw]

## Entities Mentioned
- [Bolshoi](../entities/bolshoi.md) — Cosmological parameter baseline and profile validation benchmark.
- [Gadget2](../entities/gadget2.md) — Simulation code for the L1000, L0500, L0250, L0125, and L0063 boxes.
- [2LPTic](../entities/2lptic.md) — Initial conditions generator.
- [Rockstar](../entities/rockstar.md) — Halo and subhalo cataloger.
- [WMAP](../entities/wmap.md) — WMAP5/WMAP7 cosmological parameter consistency reference.

## Concepts Covered
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Baseline analytic profile shown to fail at $r \gtrsim 0.5\,R_{200\mathrm{m}}$ for massive or rapidly accreting halos.
- [Einasto Profile](../concepts/einasto-profile.md) — Inner profile parameterization whose outer slope fails to capture the sharp steepening near $R_{200\mathrm{m}}$.
- [Halo Model](../concepts/halo-model.md) — 1-halo and 2-halo decomposition tested against outer density profiles at $r < 9\,R_{\mathrm{vir}}$.
- [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — Zhao et al. (2009) relation used to set force-softening criteria.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Observational probe proposed to detect outer profile steepening and infer cluster mass accretion rates.
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Referenced in cosmological parameter concordance.
- **Peak Height** (`concepts/peak-height`, candidate) — Primary mass-redshift binning variable $\nu$.
- **Halo Mass Accretion Rate** (`concepts/halo-mass-accretion-rate`, candidate) — Physical driver of the outer steepening feature and transition radius $r_{\mathrm{t}}$.

## Limitations & Caveats
- All five simulations are dissipationless dark-matter-only runs, omitting baryonic physics.[^raw]
- Only isolated halos (centers outside $R_{\mathrm{vir}}$ of any larger halo) with $N_{\mathrm{p}} \geq 1000$ particles within $R_{\mathrm{vir}}$ are analyzed; subhalos are excluded from the halo sample, though subhalos residing within host halos are retained in the host profiles.[^raw]
- When fitting NFW and Einasto profiles, radii $r > 0.5\,R_{\mathrm{vir}}$ are excluded to prevent the outer profile from biasing central-region fits, and the Einasto $\alpha$ parameter is fixed using Gao et al. (2008) rather than fitted jointly with $r_{\mathrm{s}}$ due to force-resolution limits.[^raw]
- The 2-halo term cannot accurately describe median profiles (which are significantly overestimated) and exhibits sample-variance deviations in the lowest-$\nu$ bins of the smallest simulation box (L0063 vs. L0125).[^raw]

## Key Figures
- `Figure_NuM.pdf` — Virial mass $M_{\mathrm{vir}}$ as a function of peak height $\nu$ across redshifts, marking $\nu$ bin edges and the $1000\,m_{\mathrm{p}}$ ($1.7 \times 10^{10}\,h^{-1}\,M_\odot$) resolution limit.[^raw]
- `Figure_FittingFunctions.pdf` — Comparison of previously proposed outer-profile fitting functions against the mean density profile of $3.0 < \nu < 3.5$ halos at $z = 0$ and the new fitting formula.[^raw]
- `Figure_AccRate_Samples.pdf` — Density profiles of halo samples binned by mass accretion rate $\Gamma$.[^raw]
- `Figure_AccRate_Samples_normm.pdf` — Mass-normalized density profiles of halo samples binned by mass accretion rate $\Gamma$.[^raw]
- `Figure_Gamma_Slope.pdf` — Relationship between mass accretion rate $\Gamma$ and the outer logarithmic slope.[^raw]
- `Figure_Gamma_rt_median.pdf` — Transition radius $r_{\mathrm{t}}$ of median profiles as a function of mass accretion rate $\Gamma$.[^raw]
- `Figure_Projected.pdf` — Projected surface density / weak-lensing observational signatures of the outer profile steepening.[^raw]
- `Figure_SlopeDistribution.pdf` — Distribution of outer logarithmic slopes across halo samples.[^raw]

[^raw]: Diemer, Benedikt (2014). "Dependence of the Outer Density Profiles of Halos on Their Mass Accretion Rate." 2014ApJ...789....1D.
