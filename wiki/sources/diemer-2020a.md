---
type: Source
title: "Universal at Last? The Splashback Mass Function of Dark Matter Halos"
description: "Systematic test of halo mass function universality across WMAP7, Planck, and self-similar N-body simulations showing that splashback mass functions are significantly more universal than spherical overdensity definitions at z <= 2 and across extreme power spectra."
tags: ["cosmology", "halo-mass-function", "splashback-radius"]
aliases: ["2020ApJ...903...87D", "2007.10346"]
bibcode: "2020ApJ...903...87D"
arxiv: "2007.10346"
doi: "10.48550/arXiv.2007.10346"
year: 2020
first_author: "Diemer, Benedikt"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:08:24Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020ApJ...903...87D"
sources:
  - id: "raw"
    resource: "../../raw/2020ApJ...903...87D"
    title: "Universal at Last? The Splashback Mass Function of Dark Matter Halos"
    author: "human:diemer"
    last_modified: "2020-01-01T00:00:00Z"
---

# Diemer (2020): Universal at Last? The Splashback Mass Function of Dark Matter Halos

## Summary
This paper investigates whether the persistent non-universality of the dark matter halo mass function $f(\nu)$ in cosmological simulations is an artifact of conventional spherical overdensity (SO) mass definitions rather than a failure of universal collapse models.[^raw] Using the **Erebos** (`entities/erebos`, candidate) suite of 14 $N$-body simulations spanning [WMAP](../entities/wmap.md) ($\Lambda$CDM), [Planck](../entities/planck.md) ($\Lambda$CDM), and four self-similar Einstein--de Sitter universes with power-law spectra ($n = -1.0, -1.5, -2.0, -2.5$), the author compares conventional SO masses ($M_{200\mathrm{c}}$, $M_{500\mathrm{c}}$, $M_{\rm vir}$, $M_{200\mathrm{m}}$) against splashback masses $M_{\rm sp}$ measured with [SPARTA](../entities/sparta.md).[^raw]

In $\Lambda$CDM cosmologies, all mass definitions exhibit non-universality that grows with peak height $\nu$, with $M_{\rm vir}$, $M_{200\mathrm{m}}$, and $M_{\rm sp}$ showing comparable overall deviations.[^raw] However, splashback mass functions—particularly those defined by high percentiles of the particle splashback distribution such as $R_{\rm sp,90\%}$—are universal to better than 10% at $z \lesssim 2$ (where SO definitions evolve due to dark energy) and remain universal to 40%–60% across extreme self-similar power spectra where SO definitions diverge by 180%–450%.[^raw] The author provides a simple four-parameter universal fitting function for the splashback multiplicity function $f(\nu)$.[^raw]

## Key Claims & Measurements
- In $\Lambda$CDM, all tested mass definitions exhibit non-universality that increases with peak height $\nu$, reaching between 20% and 500% at the highest masses probed.[^raw]
- Among conventional SO definitions in $\Lambda$CDM, $M_{200\mathrm{m}}$ is the most universal (~20% deviations across a wide mass range), $M_{\rm vir}$ is most universal at low $\nu$ but exceeds 50% non-universality at the highest masses, and $M_{200\mathrm{c}}$ and $M_{500\mathrm{c}}$ are non-universal at all masses.[^raw]
- Splashback mass functions are universal to better than 10% at $z \lesssim 2$ in $\Lambda$CDM, whereas SO mass functions evolve due to dark energy; at the highest masses and redshifts, $M_{\rm sp}$ shows ~40% non-universality.[^raw]
- Across two $\Lambda$CDM cosmologies and four self-similar cosmologies ($n = -1.0, -1.5, -2.0, -2.5$), splashback mass functions remain universal to 40%–60% (40% for the $R_{\rm sp,90\%}$ definition), whereas SO definitions reach non-universalities between 180% and 450%.[^raw]
- Larger splashback radii corresponding to high percentiles of the particle splashback distribution (e.g., $R_{\rm sp,90\%}$) yield the most universal mass functions, indicating that a physical halo boundary should enclose the vast majority of particle and subhalo orbits.[^raw]
- At low peak heights, the Press--Schechter prediction differs from the $M_{\rm sp,90\%}$ fit by only 20% (compared to 50% for friends-of-friends masses), though it still substantially underpredicts halo abundance at high $\nu$.[^raw]
- Imposing a minimum halo particle count of $N_{\rm min} = 500$ corresponds to a minimum Lagrangian radius $R_{\rm L,min} \approx 2.5\,(N_{\rm min}/500)^{1/3} R_{\rm ny}$, ensuring the upper cutoff of the $\sigma$ integral does not appreciably affect $\sigma$ even for shallow power spectra.[^raw]

## Key Equations & Formalism
- Multiplicity function in terms of $\sigma$ and peak height $\nu$:
  $$\frac{dn}{d\ln(M)} = f(\sigma) \frac{\rho_{\rm m,0}}{M} \frac{d\ln(\sigma^{-1})}{d\ln(M)}, \qquad f(\nu) = \frac{M}{\rho_{\rm m,0}} \frac{dn}{d\ln(\nu)}$$
  where $n(M)$ is the comoving halo number density, $\rho_{\rm m,0}$ is the mean matter density at $z = 0$, and $d\ln(\sigma^{-1}) = d\ln(\nu)$ at fixed redshift.[^raw]
- Peak height $\nu$ and linear density variance $\sigma(R, z)$ with finite-box cutoff $k_{\rm min} = 2\pi / L$:
  $$\nu \equiv \frac{\delta_{\rm c}(z)}{\sigma(R_{\rm L}, z)} = \frac{\delta_{\rm c}(z)}{\sigma(R_{\rm L}, z=0) \times D_+(z)}, \qquad \sigma^2(R,z) = \frac{1}{2\pi^2} \int_{k_{\rm min}}^{\infty} k^2 P(k,z) \left| \widetilde{W}(kR) \right|^2 dk$$
  where $D_+(z)$ is the linear growth factor, $R_{\rm L} = [3M / (4\pi \rho_{\rm m,0})]^{1/3}$ is the Lagrangian radius, and $\widetilde{W}_{\rm tophat}(kR) = 3(kR)^{-3}[\sin(kR) - kR\cos(kR)]$.[^raw]
- Redshift-dependent critical overdensity for collapse:
  $$\delta_{\rm c}(z) \simeq \delta_{\rm c,EdS}\,\Omega_{\rm m}(z)^{0.0055}$$
  with $\delta_{\rm c,EdS} \simeq 1.68647$, introducing a $<1\%$ evolution with dark energy that still affects $f(\nu)$ universality.[^raw]
- Universal four-parameter fitting function for the multiplicity function:
  $$f(\nu) = A \left[ \left( \frac{\nu}{b} \right)^a + 1 \right] e^{-c\nu^2}$$
  expressing the Tinker/Warren/Sheth--Tormen form directly in terms of $\nu$ via $b = \delta_{\rm c}/b'$ and $c = c'/\delta_{\rm c}^2$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $n(M)$ | Comoving halo number density as a function of mass | $(\mathrm{Mpc}/h)^{-3}$ |
| $f(\sigma), f(\nu)$ | Halo multiplicity function (collapsed mass fraction per $\ln$ interval) | dimensionless |
| $\nu$ | Peak height $\delta_{\rm c}(z)/\sigma(R_{\rm L}, z)$ | dimensionless |
| $\sigma(R, z)$ | Linear density field rms variance smoothed on scale $R$ | dimensionless |
| $\delta_{\rm c}(z)$ | Critical linear overdensity for spherical collapse | dimensionless |
| $D_+(z)$ | Linear growth factor | dimensionless |
| $\rho_{\rm m,0}$ | Mean matter density of the universe at $z = 0$ | $M_\odot\,h^2\,\mathrm{Mpc}^{-3}$ |
| $R_{\rm L}$ | Lagrangian radius enclosing mass $M$ at $\rho_{\rm m,0}$ | $\mathrm{Mpc}/h$ (comoving) |
| $R_{\rm sp}$ | Splashback radius (e.g., $R_{\rm sp,90\%}$ at 90th percentile) | length |
| $M_{\rm sp}$ | Splashback mass enclosed within $R_{\rm sp}$ | $M_\odot/h$ |
| $M_{200\mathrm{m}}, M_{\rm vir}, M_{200\mathrm{c}}, M_{500\mathrm{c}}$ | Spherical overdensity halo masses | $M_\odot/h$ |
| $k_{\rm min}$ | Fundamental finite-box wavenumber cutoff $2\pi/L$ | $h\,\mathrm{Mpc}^{-1}$ |

## Data, Mocks & Tools Used
- **Erebos** (`entities/erebos`, candidate) — Suite of 14 $N$-body simulations ($1024^3$ particles each) covering WMAP7, Planck, and self-similar power-law ($n = -1.0, -1.5, -2.0, -2.5$) cosmologies.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann solver used to compute linear matter power spectra $P(k)$ for the $\Lambda$CDM simulations.[^raw]
- [2LPTic](../entities/2lptic.md) — Second-order Lagrangian perturbation theory code used to generate initial conditions for all simulations.[^raw]
- [Gadget2](../entities/gadget2.md) — $N$-body simulation code used to evolve the Erebos boxes.[^raw]
- [SPARTA](../entities/sparta.md) — Code used to construct halo catalogs, merger trees, and splashback radii/masses.[^raw]
- [Colossus](../entities/colossus.md) — Public Python library used to interpolate $P(k)$ and compute $\sigma(R, z)$, $\nu$, and mass functions.[^raw]
- **gotetra** (`entities/gotetra`, candidate) — Tetrahedron-based density estimator used to render density slices of the self-similar simulations.[^raw]

## Entities Mentioned
- [WMAP](../entities/wmap.md) — WMAP7 $\Lambda$CDM cosmology ($\Omega_{\rm m} = 0.27$, $\Omega_{\rm b} = 0.0469$, $h = 0.7$, $\sigma_8 = 0.82$, $n_{\rm s} = 0.95$) adopted in seven Erebos boxes.
- [Planck](../entities/planck.md) — Planck-like $\Lambda$CDM cosmology ($\Omega_{\rm m} = 0.32$, $\Omega_{\rm b} = 0.0491$, $h = 0.67$, $\sigma_8 = 0.834$, $n_{\rm s} = 0.9624$) adopted in three Erebos boxes.
- **Erebos** (`entities/erebos`, candidate) — Primary $N$-body simulation suite analyzed.
- [Bolshoi](../entities/bolshoi.md) — Reference simulation whose WMAP7 cosmological parameters were adopted.
- [CAMB](../entities/camb.md) — Linear power spectrum solver.
- [2LPTic](../entities/2lptic.md) — Initial conditions generator.
- [Gadget2](../entities/gadget2.md) — Gravitational $N$-body solver.
- [SPARTA](../entities/sparta.md) — Particle-tracking splashback and halo catalog code.
- [Colossus](../entities/colossus.md) — Cosmology and halo-model Python toolkit.
- **gotetra** (`entities/gotetra`, candidate) — Density-field visualization tool.

## Concepts Covered
- [Halo Mass Function](../concepts/halo-mass-function.md) — Tests universality of $f(\nu)$ across redshifts, cosmologies, and mass definitions, and provides a universal fitting formula for $M_{\rm sp}$.
- [Splashback Radius](../concepts/splashback-radius.md) — Evaluates $R_{\rm sp}$ and enclosed $M_{\rm sp}$ (including percentile definitions such as $R_{\rm sp,90\%}$) as a physical halo boundary.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivates universal mass functions for cluster abundance cosmology while noting observational mass-proxy limitations.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Highlighted as the dominant systematic uncertainty limiting practical use of a universal mass function in cluster cosmology.
- [Cluster Richness](../concepts/cluster-richness.md) — Noted as an observable that may correlate tightly with $R_{\rm sp}$ because it is designed to include all subhalos.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Discussed in future work as an effect to test, though expected to impact $R_{\rm sp}$ less than SO definitions due to its larger radius.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Dark energy drives low-$z$ evolution in $\Omega_{\rm m}(z)$ and $\delta_{\rm c}(z)$, inducing redshift non-universality in SO mass functions at $z \lesssim 2$.

## Limitations & Caveats
- Non-sphericity: splashback shells are strongly non-spherical and poorly approximated by ellipsoids or isodensity contours due to filaments; measuring $M_{\rm sp}$ within spherical apertures may introduce residual non-universality at high $z$ and bias subhalo counts.[^raw]
- Finite-volume corrections: cutting off the linear power spectrum at $k_{\rm min} = 2\pi / L$ does not fully account for physical box-size effects on halo growth.[^raw]
- Resolution limit: a threshold of $N_{\rm min} = 500$ particles per halo is required; below $N_{\rm min} \lesssim 100$, the high-$k$ tail of the top-hat filter makes $\sigma$ sensitive to resolution.[^raw]
- Dark-matter-only simulations: baryonic effects on $M_{\rm sp}$ and observable scaling relations are not modeled.[^raw]
- Standard CDM only: non-Gaussian initial conditions, modified gravity, and alternative dark matter models are not tested.[^raw]
- Observational bottleneck: because true halo masses (SO or $M_{\rm sp}$) are not directly observable, cluster cosmology remains dominated by uncertainties in mass-observable scaling relations rather than mass-function accuracy.[^raw]

## Key Figures
- `mfunc_corrections_lcdm_0.pdf` — $\Lambda$CDM mass function corrections comparison (panel 0).[^raw]
- `mfunc_corrections_lcdm_1.pdf` — $\Lambda$CDM mass function corrections comparison (panel 1).[^raw]
- `mfunc_corrections_lcdm_2.pdf` — $\Lambda$CDM mass function corrections comparison (panel 2).[^raw]
- `mfunc_corrections_lcdm_3.pdf` — $\Lambda$CDM mass function corrections comparison (panel 3).[^raw]
- `mfunc_corrections_lcdm_4.pdf` — $\Lambda$CDM mass function corrections comparison (panel 4).[^raw]
- `mfunc_corrections_lcdm_5.pdf` — $\Lambda$CDM mass function corrections comparison (panel 5).[^raw]
- `mfunc_planck_z01_sp-apr-p50_nu_f.pdf` — Multiplicity function $f(\nu)$ in the Planck cosmology at $z = 0.1$ for the median splashback definition (`sp-apr-p50`).[^raw]
- `mfunc_ss10_200m_all_spa_nu_f.pdf` — Multiplicity function $f(\nu)$ for $M_{200\mathrm{m}}$ in the self-similar $n = -1.0$ simulation.[^raw]
- `mfunc_ss10_sp-apr-p90_nu_f.pdf` — Multiplicity function $f(\nu)$ for $M_{\rm sp,90\%}$ in the self-similar $n = -1.0$ simulation.[^raw]
- `mfunc_ss25_200m_all_spa_nu_f.pdf` — Multiplicity function $f(\nu)$ for $M_{200\mathrm{m}}$ in the self-similar $n = -2.5$ simulation.[^raw]
- `mfunc_univ1_selfsim_200m_all_spa.pdf` — Universality comparison across self-similar simulations for $M_{200\mathrm{m}}$.[^raw]
- `mfunc_univ1_selfsim_sp-apr-mn.pdf` — Universality comparison across self-similar simulations for mean splashback mass (`sp-apr-mn`).[^raw]
- `mfunc_univ1_selfsim_sp-apr-p75.pdf` — Universality comparison across self-similar simulations for 75th-percentile splashback mass (`sp-apr-p75`).[^raw]
- `mfunc_univ1_selfsim_sp-apr-p90.pdf` — Universality comparison across self-similar simulations for 90th-percentile splashback mass (`sp-apr-p90`).[^raw]
- `mfunc_univ1_wmap7_200c_all_spa.pdf` — Universality comparison in the WMAP7 cosmology for $M_{200\mathrm{c}}$.[^raw]

[^raw]: Diemer, Benedikt (2020). "Universal at Last? The Splashback Mass Function of Dark Matter Halos." 2020ApJ...903...87D.
