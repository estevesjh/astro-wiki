---
type: Source
title: "Halo Profiles and the Concentration-Mass Relation for a ΛCDM Universe"
description: "Uses the Q Continuum and Outer Rim N-body simulations to measure individual and stacked dark matter halo density profiles and the concentration-mass relation across 0 <= z <= 4 and eight decades in M/M_*."
tags: ["cosmology", "halo-profiles", "concentration-mass-relation", "n-body-simulations"]
aliases: ["2018ApJ...859...55C", "1804.10199"]
bibcode: "2018ApJ...859...55C"
arxiv: "1804.10199"
doi: "10.48550/arXiv.1804.10199"
year: 2018
first_author: "Child, Hillary L."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:05:30Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018ApJ...859...55C"
sources:
  - id: "raw"
    resource: "../../raw/2018ApJ...859...55C"
    title: "Halo Profiles and the Concentration-Mass Relation for a ΛCDM Universe"
    author: "human:child"
    last_modified: "2018-01-01T00:00:00Z"
---

# Child (2018): Halo Profiles and the Concentration-Mass Relation for a ΛCDM Universe

## Summary
Child et al. (2018) investigate dark matter halo density profiles and the halo concentration–mass ($c$–$M$) relation across $0 \leq z \leq 4$ down to a minimum halo mass of $M_{200c} \sim 2 \times 10^{11}\,M_\odot$, using two large gravity-only $N$-body simulations—Q Continuum and Outer Rim—run with the HACC framework.[^raw] These simulations increase the available cosmological volume at their respective mass resolutions by roughly two orders of magnitude over prior work, yielding $\sim 20$ million and $\sim 10$ million halos with at least 2000 particles at $z=0$ in Q Continuum and Outer Rim, respectively.[^raw]

The authors characterize both individual halo profiles and stacked halo profiles in narrow mass bins, using three concentration measurement methods (radial mass distribution $dM/dr$ fitting as the primary method, an accumulated mass method, and a profile-independent peak-finding method) to verify robustness against operational definitions and numerical systematics.[^raw] When halo mass is scaled by the nonlinear collapse mass scale $M_\star(z)$, the $c$–$M/M_\star$ relation is well described by a simple non-power-law form across eight decades in $M/M_\star$ and $0 \leq z \leq 4$, transitioning from an approximate power law below a threshold mass $M_T \simeq 500\text{–}1000\,M_\star$ to a constant concentration floor $c_0 \sim 3$ at higher masses.[^raw]

Comparing [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) and Einasto fits to stacked profiles, the authors find that the Einasto profile provides a better overall description of stacked simulation profiles, though both NFW and Einasto agree well with simulations and recent [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) observations at cluster scales and low redshift.[^raw]

## Key Claims & Measurements
- **Simulation Specifications (WMAP-7 $\Lambda$CDM):** Both Q Continuum ($L_{\rm QC} = 1300\,{\rm Mpc} = 923\,h^{-1}\,{\rm Mpc}$, $8192^3 = 0.55$ trillion particles, $m_p = 1.48 \times 10^8\,M_\odot = 1.05 \times 10^8\,h^{-1}M_\odot$, force resolution $2\,h^{-1}\,{\rm kpc}$) and Outer Rim ($L_{\rm OR} = 4225\,{\rm Mpc} = 3000\,h^{-1}\,{\rm Mpc}$, $10240^3 = 1.1$ trillion particles, $m_p = 2.6 \times 10^9\,M_\odot = 1.85 \times 10^9\,h^{-1}M_\odot$, force resolution $3\,h^{-1}\,{\rm kpc}$) share a [WMAP](../entities/wmap.md)-7 cosmology ($\omega_{\rm cdm} = 0.1109$, $\Omega_{\rm cdm} = 0.220$, $\omega_b = 0.02258$, $n_s = 0.963$, $h = 0.71$, $\sigma_8 = 0.8$, $w = -1.0$, $\Omega_\nu = 0.0$) initialized at $z_{\rm in} = 200$.[^raw]
- **Scaled $c$–$M/M_\star$ Relation:** Scaling halo mass by $M_\star(z)$ ($M_\star \approx 10^{12.5}\,h^{-1}M_\odot$ at $z=0$, $10^{11}\,h^{-1}M_\odot$ at $z=1$, $10^{9.5}\,h^{-1}M_\odot$ at $z=2$, and $\sim 10^8\,M_\odot$ at $z=3$) yields a non-power-law relation valid across eight decades in $M/M_\star$ for $0 \leq z \leq 4$, with an approximate power law below $M_T \simeq 500\text{–}1000\,M_\star$ transitioning to a constant floor $c_0 \sim 3$ ($c_{200c} \sim 3$) at higher masses.[^raw]
- **Relaxed Halo Fraction:** The relaxed halo fraction decreases with mass and transitions to a constant value of $\sim 0.5$ above the same threshold mass $M_T$ (i.e., roughly half of halos above $M_T$ are unrelaxed).[^raw]
- **Population Variance & Cosmology Dependence:** Other $\Lambda$CDM simulations fall within the population variance $\bar{c} \pm \bar{c}/3$ of the $c$–$M/M_\star$ relation for $0 \leq z \leq 3$, though this universal scaling breaks down for $w$CDM cosmologies far from the fiducial model.[^raw]
- **Minimum Particle Count:** A threshold of $2000$ particles is sufficient for the profile-fit and accumulated-mass methods to agree across the $20\times$ mass-resolution difference between Q Continuum and Outer Rim, whereas the peak-finding method ($c_{\rm peak}$) requires roughly an order of magnitude more particles to avoid noisy inner-bin counts.[^raw]
- **Numerical & Centering Systematics:**
  - *Initial redshift ($z_{\rm in}=200$ vs. $30$):* $c$–$M$ relations differ by only a few percent (e.g., $c_{\rm fit}$ shifts from $3.44$ to $3.49$ for a $2 \times 10^{13}\,h^{-1}M_\odot$ stack at $z=2$).[^raw]
  - *Timesteps (at $z=3$):* Doubling timesteps shifts $c$–$M$ up by $< 5\%$, while halving timesteps shifts it down by $\sim 8\%$.[^raw]
  - *Halo centering (at $z=0$):* For relaxed halos, most-bound-particle (MBP) and most-connected-particle (MCP) centers differ by $60\,h^{-1}\,{\rm kpc}$ with $< 5\%$ variation in concentration; for unrelaxed halos, centers differ by $160\,h^{-1}\,{\rm kpc}$ on average, and MCP/histogram concentrations are up to $20\%$ higher than MBP at $2000$ particles ($M_{200c} = 2 \times 10^{13}\,h^{-1}M_\odot$), returning to $< 5\%$ at high masses.[^raw]
  - *Inner profile at high $z$:* For $M_{200c} = 5 \times 10^{12}\,h^{-1}M_\odot$ at $z=3$, inner-profile resolution differences between Outer Rim and Q Continuum cause a $20\%$ discrepancy in the Einasto shape parameter $\alpha$, but $< 5\%$ difference in fit concentration.[^raw]

## Key Equations & Formalism
- **NFW Density Profile:**
  $$\rho(r) = \frac{\delta_c \rho_{\rm c}}{\left(r/r_s\right)\left(1 + r/r_s\right)^2}$$
  where $\delta_c$ is the characteristic dimensionless density parameter, $\rho_c(z) = 3H^2(z)/8\pi G$ is the critical density, and $r_s$ is the NFW scale radius.[^raw]
- **Scale Radius Definition:**
  $$n_{\rm eff} = \frac{d\ln\rho}{d\ln(r/r_s)} = -2$$
  where $n_{\rm eff}$ is the logarithmic profile slope ($n_{\rm eff} \rightarrow -1$ for $r/r_s \ll 1$ and $n_{\rm eff} \rightarrow -3$ for $r/r_s \gg 1$).[^raw]
- **Spherical Overdensity (SO) Halo Mass and Concentration:**
  $$M_{\Delta} \equiv \frac{4}{3}\pi r_{\Delta}^3 \rho_c \Delta, \qquad c_{\Delta} \equiv \frac{r_{\Delta}}{r_s}$$
  where $\Delta$ is the dimensionless overdensity parameter (set to $\Delta = 200$ with respect to $\rho_c$, giving $M_{200c}$ and $c_{200c}$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\rho(r)$ | Radial halo mass density profile | $M_\odot\,{\rm Mpc}^{-3}$ or $h^2 M_\odot\,{\rm Mpc}^{-3}$ |
| $\delta_c$ | Characteristic dimensionless NFW density parameter | dimensionless |
| $\rho_c(z)$ | Critical density of the universe, $3H^2(z)/8\pi G$ | $M_\odot\,{\rm Mpc}^{-3}$ |
| $r_s$ | NFW scale radius where $n_{\rm eff} = -2$ | $h^{-1}\,{\rm Mpc}$ |
| $n_{\rm eff}$ | Logarithmic density profile slope $d\ln\rho/d\ln(r/r_s)$ | dimensionless |
| $c_{\Delta}, c_{200c}$ | Halo concentration $r_{\Delta}/r_s$ ($\Delta = 200$ w.r.t. $\rho_c$) | dimensionless |
| $M_{\Delta}, M_{200c}$ | Spherical overdensity halo mass within $r_\Delta$ | $M_\odot$ or $h^{-1}M_\odot$ |
| $r_{\Delta}, r_{200}$ | Spherical overdensity halo radius | $h^{-1}\,{\rm Mpc}$ |
| $M_\star(z)$ | Nonlinear (collapse) mass scale | $h^{-1}M_\odot$ |
| $M_T$ | Threshold mass where $c$–$M/M_\star$ flattens ($\sim 500\text{–}1000\,M_\star$) | $h^{-1}M_\odot$ |
| $\alpha$ | Einasto profile shape parameter | dimensionless |
| $m_p$ | Simulation particle mass | $M_\odot$ or $h^{-1}M_\odot$ |
| $z_{\rm in}$ | Simulation initial redshift | dimensionless |

## Data, Mocks & Tools Used
- **HACC** (`entities/hacc`, candidate) — Hybrid CPU/GPU and BG/Q $N$-body code used to run the Q Continuum and Outer Rim simulations.[^raw]
- **Q Continuum** (`entities/q-continuum`, candidate) — $923\,h^{-1}\,{\rm Mpc}$, $8192^3$-particle gravity-only $N$-body simulation.[^raw]
- **Outer Rim** (`entities/outer-rim`, candidate) — $3000\,h^{-1}\,{\rm Mpc}$, $10240^3$-particle gravity-only $N$-body simulation.[^raw]
- **CosmoTools** (`entities/cosmotools`, candidate) — Parallel in situ and offline halo-finding and profile-characterization framework within HACC.[^raw]
- [CAMB](../entities/camb.md) — Used to generate linear matter transfer functions for $z_{\rm in} = 200$ Zel'dovich initial conditions.[^raw]

## Entities Mentioned
- [WMAP](../entities/wmap.md) — Source of the fiducial WMAP-7 cosmological parameters used in Q Continuum and Outer Rim.[^raw]
- [Planck](../entities/planck.md) — Referenced for comparison against Planck-cosmology concentration–mass and Einasto $\alpha$–$\nu$ fits.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Ongoing survey cited as relying on accurate halo profile and $c$–$M$ predictions.[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Next-generation spectroscopic survey cited as requiring accurate halo profile models.[^raw]
- [Euclid](../entities/euclid.md) — Next-generation survey cited for cluster and lensing cosmology applications.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Next-generation survey expected to increase known clusters by over an order of magnitude.[^raw]
- [WFIRST](../entities/wfirst.md) — Next-generation space survey cited for cluster and weak lensing cosmology.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) / [BOSS / eBOSS](../entities/boss.md) — Outer Rim is noted as the basis for several SDSS-IV eBOSS clustering analyses.[^raw]

## Concepts Covered
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Primary two-parameter profile used to fit individual halos and define $c_{200c}$.[^raw]
- [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — Central focus of the paper, measured across $0 \leq z \leq 4$ and parameterized via $M/M_\star$.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Discussed alongside $c$–$M$ as an essential cosmological prediction for cluster abundance and galaxy modeling.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Primary observational motivation for characterizing cluster-scale halo profiles.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Stacked cluster weak lensing and galaxy–galaxy lensing observations compared against simulated $c$–$M$ predictions.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Cited among observational systematics (alongside strong-lensing bias and line-of-sight projection) affecting individual cluster $c$–$M$ comparisons.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Noted as potentially modifying cluster-scale concentrations at the $\sim 10\%$ level, though omitted in these gravity-only runs.[^raw]

## Limitations & Caveats
- **Gravity-Only Physics:** The simulations omit baryonic physics, which can alter cluster-scale halo concentrations at the $\sim 10\%$ level.[^raw]
- **Cosmology Dependence:** While $c$–$M/M_\star$ exhibits near-universal behavior within $\Lambda$CDM, it does not hold for $w$CDM cosmologies sufficiently far from the fiducial WMAP-7 model.[^raw]
- **Methodological Discrepancies Across Literature:** Differences in halo finders, unbound-particle exclusion, and operational concentration definitions produce shape differences in $c$–$M$ across published studies that cannot be explained by timestep, initial redshift, or centering tests alone.[^raw]
- **Inner-Profile & Peak-Method Resolution Limits:** Peak-finding concentrations ($c_{\rm peak}$) suffer from Poisson noise in inner radial bins at low masses, and Einasto $\alpha$ measurements diverge between Outer Rim and Q Continuum at high redshift ($z=3$) due to inner-profile resolution limits.[^raw]

## Key Figures
- `f11.pdf` — Individual-halo $c$–$M$ relation compared with X-ray and strong/weak lensing cluster observations, showing the simulated $1\sigma$ intrinsic scatter band.[^raw]
- `f12.pdf` — Stacked-halo $c$–$M$ relation compared with galaxy–galaxy lensing and cluster weak lensing measurements, contrasting NFW and Einasto fits.[^raw]
- `f1.pdf`, `f2.pdf`, `f3.pdf`, `f4.pdf`, `f5.pdf`, `f6.pdf`, `f7.pdf`, `f8.pdf`, `f9.pdf`, `f10.pdf`, `fA13.pdf`, `fA14.pdf`, `fA15.pdf` — Additional figure files extracted in the raw directory (corresponding to the middle and appendix sections omitted from the provided excerpt).[^raw]

[^raw]: Child, Hillary L. (2018). "Halo Profiles and the Concentration-Mass Relation for a ΛCDM Universe." 2018ApJ...859...55C.
