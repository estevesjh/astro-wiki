---
type: Source
title: "Cold dark matter haloes in the Planck era: evolution of structural parameters for Einasto and NFW profiles"
description: "Uses a suite of N-body simulations in the Planck cosmology spanning five decades in halo mass ($10^{10}$–$10^{15}\,h^{-1}{\rm M}_\odot$) to quantify the evolution of NFW and Einasto structural parameters from $z=5$ to $z=0$."
tags: ["cosmology", "dark-matter-haloes", "n-body-simulations"]
aliases: ["2014MNRAS.441.3359D", "1402.7073"]
bibcode: "2014MNRAS.441.3359D"
arxiv: "1402.7073"
doi: "10.48550/arXiv.1402.7073"
year: 2014
first_author: "Dutton, Aaron A."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:02:06Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014MNRAS.441.3359D"
sources:
  - id: "raw"
    resource: "../../raw/2014MNRAS.441.3359D"
    title: "Cold dark matter haloes in the Planck era: evolution of structural parameters for Einasto and NFW profiles"
    author: "human:dutton"
    last_modified: "2014-01-01T00:00:00Z"
---

# Dutton (2014): Cold dark matter haloes in the Planck era: evolution of structural parameters for Einasto and NFW profiles

## Summary
This paper investigates the structure and redshift evolution ($z=5$ to $z=0$) of relaxed cold dark matter (CDM) haloes in a flat $\Lambda$CDM cosmology adopting parameters from the first data release of the [Planck Collaboration](../entities/planck.md) ($\Omega_{\rm m}=0.3175$, $h=0.671$, $\sigma_8=0.8344$, $n=0.9624$, $\Omega_{\rm b}=0.0490$). Using a suite of 17 cosmological $N$-body simulations run with **PKDGRAV** (`entities/pkdgrav`, candidate) across twelve box sizes from $20$ to $1000\,h^{-1}{\rm Mpc}$, the sample covers five orders of magnitude in halo mass ($10^{10}$–$10^{15}\,h^{-1}{\rm M}_\odot$), yielding 92,903 haloes with $N_{\rm vir}>500$ at $z=0$.[^raw]

The authors fit spherically averaged density profiles of relaxed haloes using both the two-parameter [NFW Profile](../concepts/nfw-profile.md) and the three-parameter **Einasto Profile** (`concepts/einasto-profile`, candidate), and compare these with concentrations inferred from $V_{\max}/V_{200}$. They show that the higher matter density and power spectrum normalization in the Planck cosmology raise the $z=0$ concentration–mass relation by $\sim 20\%$ relative to the WMAP5 cosmology, while confirming that the Einasto profile provides a superior description of CDM halo density profiles. Because existing analytic models in the literature fail to reproduce the simulated evolution, the authors provide simple fitting formulae for the NFW and Einasto concentration–mass relations valid over $0 \le z \le 5$, and find good agreement with low-redshift observations of spiral galaxies and galaxy clusters.[^raw]

## Key Claims & Measurements
- **Planck vs. WMAP concentration normalization:** Due to higher $\Omega_{\rm m}$ and $\sigma_8$, the $z=0$ concentration–mass relation in the Planck cosmology has a $\sim 20\%$ higher normalization than in the WMAP5 cosmology, while remaining very similar to WMAP1 because the higher $\Omega_{\rm m}$ is balanced by lower $\sigma_8$, $n$, and $h$.[^raw]
- **Cosmological parameter uncertainty:** Propagating Planck cosmological parameter uncertainties introduces only a $3.5\%$ uncertainty in the concentrations of Milky Way-mass haloes at $z=0$, smaller than typical systematic measurement uncertainties.[^raw]
- **Relaxed halo fraction:** Selecting relaxed haloes via $\rho_{\rm rms} < 0.5$ and $x_{\rm off} < 0.07$ retains $\sim 80\%$ of haloes at $z=0$, decreasing to $\sim 50\%$ at $z=5$.[^raw]
- **Einasto vs. NFW profile slopes:** Between $2\%$ and $4\%$ of the virial radius, simulated haloes of mass $M_{200} \sim 10^{13}\,h^{-1}{\rm M}_\odot$ have average logarithmic density slopes $d\log\rho/d\log r \simeq -1.6$, significantly steeper than $\simeq -1.4$ implied by NFW fits.[^raw]
- **Einasto shape parameter ($\alpha$) evolution:** At fixed redshift, the median $\alpha$ increases with halo mass from $\alpha \sim 0.16$ for dwarf-galaxy haloes to $\alpha \sim 0.25$ for cluster-mass haloes; at fixed mass, $\alpha$ increases with redshift and is well described by the redshift-independent $\alpha$–$\nu(M,z)$ relation of Gao et al. (2008).[^raw]
- **Scatter in structural parameters:** Both $c$ and $\alpha$ follow log-normal distributions, with a roughly redshift-independent scatter of $\sim 0.13\ {\rm dex}$ in $c$ and a scatter in $\alpha$ of $\sim 0.2\ {\rm dex}$ following $\sigma_{\log_{10}\alpha} = 0.16 + 0.03z$.[^raw]
- **Method-dependent systematics and high-mass upturn:** Relative to Einasto profile fits, NFW fits yield concentrations differing by up to $15\%$, and the $V_{\max}/V_{200}$ method yields differences of up to $25\%$; consequently, the high-mass/high-redshift upturn reported in $V_{\max}/V_{200}$-based studies is absent in the Einasto fits.[^raw]
- **Concentration vs. peak height evolution:** In contrast to $\alpha(\nu)$, the $c_{200}$–$\nu(M,z)$ relation is not redshift-independent, showing a factor of $1.6$ increase in concentration at $\nu=2$ from $z=4$ to $z=0$.[^raw]
- **Comparison with observations:** Combining low-redshift NFW fits for spiral galaxies (DiskMass) and X-ray/strong-lensing galaxy clusters yields an observed concentration–mass slope of $\simeq -0.1$ in good agreement with the simulations, indicating only mild halo response to galaxy formation on these scales.[^raw]

## Key Equations & Formalism
- **NFW density profile:**
  $$\frac{\rho_{\rm NFW}(r)}{\rho_{-2}} = \frac{4}{(r/r_{-2})(1+r/r_{-2})^2}$$
  where $r_{-2}$ is the scale radius where the logarithmic density slope equals $-2$, and $\rho_{-2}$ is the density at $r_{-2}$.[^raw]
- **Density profile fit r.m.s.:**
  $$\rho_{\rm rms} = \sqrt{\frac{1}{N}\sum_i^N (\ln \rho_i - \ln \rho_{\rm m})^2}$$
  measuring the goodness of fit between the binned halo density $\rho_i$ and the model density $\rho_{\rm m}$ across $N$ spherical shells.[^raw]
- **Einasto density profile:**
  $$\frac{\rho_{\rm EIN}(r)}{\rho_{-2}} = \exp\left\{-\frac{2}{\alpha}\left[ (r/r_{-2})^{\alpha} -1 \right]\right\}$$
  where $\alpha$ is the dimensionless shape parameter governing how rapidly the logarithmic slope transitions from $0$ as $r\to 0$ to $-\infty$ as $r\to\infty$.[^raw]
- **Non-parametric $V_{\max}/V_{200}$ concentration estimator (NFW assumption):**
  $$V_{\max}/V_{200} \simeq \sqrt{0.216\, c_{200} / f(c_{200})}, \qquad f(c) = \ln(1+c) - c/(1+c)$$
  where $V(r) = \sqrt{GM(r)/r}$ is the circular velocity and $c_{200} \equiv r_{200}/r_{-2}$.[^raw]
- **Dimensionless peak height parameter:**
  $$\nu(M,z) = \frac{\delta_{\rm crit}(z)}{\sigma(M,z)}$$
  used to parameterize the mass and redshift dependence of $\alpha$ and $c_{200}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200}$ | Mass within sphere of density $200\rho_{\rm crit}$ | $h^{-1}{\rm M}_\odot$ |
| $r_{200}$ | Radius enclosing mean density $200\rho_{\rm crit}$ | $h^{-1}{\rm kpc}$ or $h^{-1}{\rm Mpc}$ |
| $M_{\rm vir}, r_{\rm vir}$ | Virial mass and radius at overdensity $\Delta(z)\rho_{\rm crit}$ | $h^{-1}{\rm M}_\odot$, $h^{-1}{\rm kpc}$ |
| $r_{-2}$ | Scale radius where $d\ln\rho/d\ln r = -2$ | $h^{-1}{\rm kpc}$ |
| $\rho_{-2}$ | Density at the scale radius $r_{-2}$ | $h^2{\rm M}_\odot\,{\rm kpc}^{-3}$ |
| $c_{200}, c_{\rm vir}$ | Halo concentration ($r_{200}/r_{-2}$ or $r_{\rm vir}/r_{-2}$) | dimensionless |
| $\alpha$ | Einasto profile shape parameter | dimensionless |
| $V_{\max}, V_{200}$ | Maximum circular velocity and circular velocity at $r_{200}$ | ${\rm km\,s}^{-1}$ |
| $\rho_{\rm rms}$ | Root-mean-square residual of $\ln\rho$ profile fit | dimensionless |
| $x_{\rm off}$ | Offset between most-bound particle and center of mass in units of $r_{\rm vir}$ | dimensionless |
| $\nu(M,z)$ | Dimensionless peak height $\delta_{\rm crit}(z)/\sigma(M,z)$ | dimensionless |
| $\Omega_{\rm m}, \sigma_8, h$ | Present-day matter density, $\sigma_8$ normalization, and reduced Hubble constant | dimensionless |

## Data, Mocks & Tools Used
- [Planck Collaboration](../entities/planck.md) — First data release cosmological parameters ($\Omega_{\rm m}=0.3175$, $h=0.671$, $\sigma_8=0.8344$, $n=0.9624$, $\Omega_{\rm b}=0.0490$) adopted for the simulation suite.[^raw]
- **PKDGRAV** (`entities/pkdgrav`, candidate) — Tree $N$-body code used to run all 17 Planck-cosmology simulations (`P-20.1` through `P-1000`) with spline kernel softening and hexadecapole force terms.[^raw]
- **GRAFIC2** (`entities/grafic2`, candidate) — Package used to generate simulation initial conditions.[^raw]
- **DiskMass Survey** (`entities/diskmass`, candidate) — Observational spiral galaxy sample at $z \simeq 0$ used to test the simulated $c$–$M$ relation.[^raw]

## Entities Mentioned
- [Planck Collaboration](../entities/planck.md) — Reference cosmology for the simulation suite and parameter uncertainty propagation.[^raw]
- [WMAP](../entities/wmap.md) — WMAP1, WMAP3, and WMAP5 cosmologies compared against Planck.[^raw]
- [Millennium Simulation](../entities/millennium.md) — Reference cosmology and literature comparison for $c_{200}$–$\nu$ evolution.[^raw]
- [Bolshoi Simulation](../entities/bolshoi.md) — Reference cosmology and $V_{\max}/V_{200}$ concentration comparison.[^raw]
- **PKDGRAV** (`entities/pkdgrav`, candidate) — $N$-body simulation code.[^raw]
- **GRAFIC2** (`entities/grafic2`, candidate) — Initial conditions generator.[^raw]
- **DiskMass Survey** (`entities/diskmass`, candidate) — Low-redshift spiral galaxy observational sample.[^raw]

## Concepts Covered
- [NFW Profile](../concepts/nfw-profile.md) — Two-parameter universal density profile fitted to simulated haloes and compared against observations.[^raw]
- **Einasto Profile** (`concepts/einasto-profile`, candidate) — Three-parameter density profile shown to outperform NFW fits and remove the artificial high-mass concentration upturn.[^raw]
- [Halo Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — Primary scaling relation studied across $10^{10}$–$10^{15}\,h^{-1}{\rm M}_\odot$ and $0 \le z \le 5$.[^raw]
- **Dimensionless Peak Height** (`concepts/peak-height`, candidate) — Used to test universality of $\alpha(\nu)$ and redshift evolution of $c_{200}(\nu)$.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Discussed via halo contraction/expansion response to galaxy formation when comparing dark-matter-only predictions to spiral and cluster observations.[^raw]

## Limitations & Caveats
- **Dark-matter-only simulations:** The simulations exclude baryonic physics, which can contract or expand haloes on galaxy scales, though comparison with low-redshift spirals and clusters suggests only mild average halo response.[^raw]
- **Relaxed halo selection:** Results apply to relaxed haloes ($\rho_{\rm rms} < 0.5$ and $x_{\rm off} < 0.07$); unrelaxed haloes (increasing from $\sim 20\%$ at $z=0$ to $\sim 50\%$ at $z=5$) have poorly defined centers and transient $V_{\max}$ enhancements.[^raw]
- **Einasto parameter covariance:** When fitting three-parameter Einasto profiles to individual haloes, $\alpha$ and $c$ are negatively correlated at fixed halo mass (unlike NFW $c$ vs. Einasto $\alpha$), so the intrinsic scatter in $\alpha$ and its correlation with $c$ should not be over-interpreted.[^raw]
- **Method-dependent concentration bias:** Estimating concentration from $V_{\max}/V_{200}$ under an NFW assumption introduces systematic biases of up to $25\%$ whenever $\alpha \neq 0.2$.[^raw]

## Key Figures
- `fig1.eps` — Constraints on $\Omega_{\rm m}$ and $\sigma_8$ from Planck (2013) compared with WMAP (1st, 3rd, and 5th year), Millennium, and Bolshoi cosmologies.[^raw]
- `fig13a.eps` — Evolution of the median Einasto shape parameter $\alpha$ versus halo mass $M_{200}$ compared with the Gao et al. (2008) relation.[^raw]
- `fig13b.eps` — Evolution of the median Einasto shape parameter $\alpha$ versus dimensionless peak height $\nu(M,z)$.[^raw]
- `fig14a.eps` — Evolution of median NFW concentration $c_{200}$ as a function of $\nu(M,z)$ for haloes with $>500$ particles.[^raw]
- `fig14b.eps` — Evolution of median Einasto concentration $c_{200}$ as a function of $\nu(M,z)$ for haloes satisfying the resolution threshold $N_{\min}$.[^raw]
- `fig15a.eps` — Redshift dependence of the log-normal scatter in Einasto concentration $c$ ($\sim 0.13\ {\rm dex}$).[^raw]
- `fig15b.eps` — Redshift dependence of the log-normal scatter in Einasto shape parameter $\alpha$ ($\sim 0.2\ {\rm dex}$).[^raw]
- `fig16.eps` — Comparison of the simulated NFW concentration–mass relation at $z=0, 0.2, 0.4$ with observations of spiral galaxies (DiskMass) and galaxy clusters (Ettori et al. 2010; Auger et al. 2013).[^raw]

[^raw]: Dutton, Aaron A. (2014). "Cold dark matter haloes in the Planck era: evolution of structural parameters for Einasto and NFW profiles." 2014MNRAS.441.3359D.
