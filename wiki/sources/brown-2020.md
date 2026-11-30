---
type: Source
title: "Connecting the structure of dark matter haloes to the primordial power spectrum"
description: "Uses collisionless $\\Lambda$CDM N-body simulations with varied primordial power spectrum amplitude, spectral index, and pivot scale to show that dark matter halo density and pseudo-phase space density profiles retain memory of initial conditions rather than being strictly universal."
tags: ["cosmology", "dark-matter-haloes", "primordial-power-spectrum", "n-body-simulations"]
aliases: ["2020MNRAS.495.4994B", "2005.12933"]
bibcode: "2020MNRAS.495.4994B"
arxiv: "2005.12933"
doi: "10.48550/arXiv.2005.12933"
year: 2020
first_author: "Brown, Shaun T."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:08:50Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020MNRAS.495.4994B"
sources:
  - id: "raw"
    resource: "../../raw/2020MNRAS.495.4994B"
    title: "Connecting the structure of dark matter haloes to the primordial power spectrum"
    author: "human:brown"
    last_modified: "2020-01-01T00:00:00Z"
---

# Brown (2020): Connecting the structure of dark matter haloes to the primordial power spectrum

## Summary
This paper investigates whether the apparent universality of dark matter (DM) halo density profiles and pseudo-phase space density (PPSD) profiles in collisionless $\Lambda$CDM simulations is fundamental or an artifact of adopting a narrow range of CMB-normalised initial conditions.[^raw] Holding the background expansion history and gravitational force law fixed to a WMAP 9-yr $\Lambda$CDM cosmology, the authors run four complementary suites of $200\,h^{-1}\,\mathrm{Mpc}$, $512^3$-particle collisionless N-body simulations that systematically vary the primordial scalar spectral index $n_s$, the primordial amplitude $A_s$, and the pivot scale $k_{\rm pivot}$ to isolate shape and amplitude changes in the initial linear power spectrum.[^raw]

The simulations demonstrate that collapsed DM haloes retain a clear memory of the primordial power spectrum.[^raw] Increasing (decreasing) the amplitude of primordial fluctuations increases (decreases) halo concentration and shifts halo formation to earlier (later) times.[^raw] When the initial amplitude is pushed sufficiently high, halo density profiles develop outer logarithmic slopes steeper than $\gamma = -3$ and deviate strongly from the Navarro-Frenk-White (NFW) form, whereas an Einasto profile continues to provide a good description across all suites.[^raw] Similarly, the PPSD (or pseudo-entropy) profile slope is not universal: it steepens with increasing power-spectrum amplitude, flattens with decreasing amplitude, and exhibits a strong halo mass dependence away from CMB-normalised initial conditions.[^raw]

## Key Claims & Measurements
- All simulations use a comoving $200\,h^{-1}\,\mathrm{Mpc}$ box with $512^3$ particles, a particle mass of $4.62 \times 10^{9}\,h^{-1}\,M_\odot$, gravitational softening of $4\,h^{-1}\,\mathrm{kpc}$ (physical for $z \le 3$, comoving for $z > 3$), starting redshift $z = 127$ with 2LPT initial conditions and identical phases, and a WMAP 9-yr background cosmology ($h = 0.7$, $\Omega_m = 0.2793$, $\Omega_b = 0.0463$, $\Omega_\Lambda = 0.7207$).[^raw]
- Halo properties are measured for relaxed, well-resolved host haloes with $N_{200} > 2 \times 10^3$ particles within $R_{\rm 200c}$, where $M_{\rm 200c}$ and $R_{\rm 200c}$ are defined at $200$ times the critical density.[^raw]
- Four simulation suites span $n_s \in [0.5, 1.75]$ and $\sigma_8 \in [0.208, 8.103]$: **WMAP9 pivot** ($k_{\rm pivot} = 2.86 \times 10^{-3}\,h\,\mathrm{Mpc}^{-1}$, $A_s = 2.392 \times 10^{-9}$, $\sigma_8 = 0.328$--$4.114$); **Matched amplitude** ($n_s = 0.96$, $A_s = 0.1617$--$56.55 \times 10^{-9}$ matched at $k = 1\,h\,\mathrm{Mpc}^{-1}$, $\sigma_8 = 0.208$--$8.103$); **Planck pivot** ($k_{\rm pivot} = 7.14 \times 10^{-2}\,h\,\mathrm{Mpc}^{-1}$, $A_s = 2.103 \times 10^{-9}$, $\sigma_8 = 0.687$--$1.154$); and **$k_{\rm pivot} = 1\,h\,\mathrm{Mpc}^{-1}$** ($A_s = 1.892 \times 10^{-9}$, $\sigma_8 = 0.407$--$1.261$).[^raw]
- For CMB-normalised initial conditions ($n_s = 0.96$, $\sigma_8 = 0.801$), NFW fits work well and the pseudo-entropy power-law slope is roughly constant at $\chi \approx 1.22$ with only mild mass dependence, consistent with standard PPSD scaling $Q(r) \propto r^{-1.875}$.[^raw]
- When primordial fluctuation amplitude is increased, NFW breaks down because outer logarithmic density slopes become steeper than $\gamma = -3$, while the Einasto profile remains an accurate fit across all tested cosmologies.[^raw]
- Variations in initial power-spectrum amplitude dominate changes in halo concentration and are largely encapsulated by peak height $\nu$ (with secondary effects), whereas shape variations ($n_s$) are not accounted for by $\nu$ alone and correlate poorly with $\nu$ in the $k_{\rm pivot} = 1\,h\,\mathrm{Mpc}^{-1}$ suite.[^raw]
- Semi-analytic $c$--$\nu$ models of Correa et al., Diemer & Joyce (2019), and Ludlow et al. match the fiducial $n_s = 0.96$ cosmology (and Diemer & Joyce / Ludlow et al. match high-amplitude runs), but all three fail to reproduce the $\nu$ dependence in reduced-amplitude, shape-dominated suites such as $k_{\rm pivot} = 1\,h\,\mathrm{Mpc}^{-1}$.[^raw]

## Key Equations & Formalism
- Navarro-Frenk-White (NFW) density profile:
  $$\rho (r) = \frac{\rho_0}{r/r_s (1+r/r_s)^2}$$
  where $\rho_0$ is a normalisation constant fixed by the enclosed halo mass and $r_s$ is the scale radius where the logarithmic slope equals $-2$ (with concentration $c \equiv R_\Delta / r_s$).[^raw]
- Pseudo-phase space density (PPSD) profile:
  $$Q(r) \equiv \frac{\rho(r)}{\sigma(r)^3}$$
  where $\rho(r)$ is the mass density and $\sigma(r)$ is the total velocity dispersion at radius $r$, which in CMB-normalised simulations is approximately a power law $Q(r) \propto r^{-1.875}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $A_s$ | Primordial scalar power spectrum amplitude at $k_{\rm pivot}$ | dimensionless ($10^{-9}$ scale) |
| $n_s$ | Primordial scalar spectral index | dimensionless |
| $k_{\rm pivot}$ | Pivot wavenumber for power spectrum normalisation | $h\,\mathrm{Mpc}^{-1}$ |
| $\sigma_8$ | RMS linear matter fluctuation in $8\,h^{-1}\,\mathrm{Mpc}$ spheres | dimensionless |
| $M_{\rm 200c}$ | Spherical overdensity halo mass at $200\rho_{\rm crit}$ | $h^{-1}\,M_\odot$ |
| $R_{\rm 200c}$ | Spherical overdensity halo radius at $200\rho_{\rm crit}$ | $h^{-1}\,\mathrm{Mpc}$ (or $\mathrm{kpc}$) |
| $r_s$ | NFW scale radius (logarithmic slope $-2$) | $h^{-1}\,\mathrm{kpc}$ (or $\mathrm{Mpc}$) |
| $c$ | Halo concentration parameter ($R_\Delta / r_s$) | dimensionless |
| $\nu$ | Halo peak height | dimensionless |
| $\rho(r)$ | Spherically averaged halo mass density profile | $M_\odot\,\mathrm{kpc}^{-3}$ (or $h^2\,M_\odot\,\mathrm{Mpc}^{-3}$) |
| $\sigma(r)$ | Total 3D velocity dispersion profile | $\mathrm{km\,s}^{-1}$ |
| $Q(r)$ | Pseudo-phase space density ($\rho(r)/\sigma(r)^3$) | $M_\odot\,\mathrm{kpc}^{-3}\,(\mathrm{km\,s}^{-1})^{-3}$ |
| $\chi$ | Power-law slope of the pseudo-entropy profile | dimensionless |

## Data, Mocks & Tools Used
- [CAMB](../entities/camb.md) — computes linear matter power spectra at $z = 127$ for each $(A_s, n_s, k_{\rm pivot})$ model.[^raw]
- **N-GENIC / S-GenIC** (`entities/n-genic`, candidate) — generates 2LPT initial particle positions and velocities with identical phases across runs.[^raw]
- [GADGET-3](../entities/gadget-3.md) — collisionless N-body gravity solver (modified version as in [BAHAMAS](../entities/bahamas.md)) used to evolve the $512^3$ simulations.[^raw]
- [SUBFIND](../entities/subfind.md) — identifies FOF groups, host haloes, potential centres, $M_{\rm 200c}$, and $R_{\rm 200c}$.[^raw]

## Entities Mentioned
- [WMAP](../entities/wmap.md) — provides the 9-yr background cosmology and $k_{\rm pivot} = 2.86 \times 10^{-3}\,h\,\mathrm{Mpc}^{-1}$ normalisation.[^raw]
- [Planck](../entities/planck.md) — provides the $k_{\rm pivot} = 7.14 \times 10^{-2}\,h\,\mathrm{Mpc}^{-1}$ pivot scale and CMB constraints on $n_s$.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann code used for initial linear power spectra.[^raw]
- [SUBFIND](../entities/subfind.md) — halo finder used for host halo identification and bulk properties.[^raw]
- [Millennium](../entities/millennium.md) — N-body simulations used to calibrate the Correa et al. and Ludlow et al. concentration models compared in this work.[^raw]
- [BAHAMAS](../entities/bahamas.md), [Illustris](../entities/illustris.md), [IllustrisTNG](../entities/illustristng.md), [cosmo-OWLS](../entities/owls.md), [EAGLE](../entities/eagle.md) — hydrodynamical simulation suites cited as context for baryonic effects on halo structure.[^raw]

## Concepts Covered
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — shown to break down when primordial fluctuation amplitude is substantially increased, as outer slopes steepen past $\gamma = -3$.[^raw]
- **Einasto Profile** (`concepts/einasto-profile`, candidate) — extra shape parameter accurately fits halo density profiles across all varied primordial power spectra.[^raw]
- **Pseudo-Phase Space Density (PPSD)** (`concepts/pseudo-phase-space-density`, candidate) — power-law slope ($\chi$ / $Q(r)$ exponent) varies with initial amplitude and halo mass rather than being universal.[^raw]
- [Halo Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — tested via $c$--$\nu$ against Correa et al., Diemer & Joyce (2019), and Ludlow et al. semi-analytic predictions.[^raw]
- **Mass Accretion History (MAH)** (`concepts/mass-accretion-history`, candidate) — links earlier formation times in high-amplitude cosmologies to higher concentrations.[^raw]
- **Primordial Power Spectrum** (`concepts/primordial-power-spectrum`, candidate) — varied in $A_s$, $n_s$, and $k_{\rm pivot}$ to separate amplitude and shape effects on late-time haloes.[^raw]

## Limitations & Caveats
- All simulations with $n_s \ne 0.96$ or non-standard $A_s$ are strongly ruled out by CMB and large-scale structure observations; they serve as controlled numerical experiments rather than viable cosmological models.[^raw]
- Simulations are strictly collisionless (dark-matter-only) and exclude baryonic physics (cooling, feedback) as well as extensions to the gravitational force law or expansion history.[^raw]
- Only relaxed host haloes with $N_{200} > 2 \times 10^3$ particles are analysed, and PPSD power-law behaviour is only probed over the radial range resolved by the simulations (typically $> 1\%$ of the virial radius).[^raw]
- A systematic amplitude offset exists between the simulated $c$--$\nu$ relations and the Diemer & Joyce (2019) model due to differing concentration estimation methods and relaxation cuts, and none of the tested semi-analytic models explain the $\nu$ dependence in the $k_{\rm pivot} = 1\,h\,\mathrm{Mpc}^{-1}$ suite.[^raw]

## Key Figures
- `Initial_power_spectra.pdf` — linear power spectra at $z = 127$ from CAMB for all four simulation suites (WMAP9 pivot, Matched amplitude, Planck pivot, $k_{\rm pivot} = 1\,h\,\mathrm{Mpc}^{-1}$), with vertical dashed lines marking the box fundamental mode and Nyquist frequency.[^raw]
- `Prediction_comparison.pdf` — comparison of the simulated $c$--$\nu$ relations at $z = 0$ (solid lines) against the semi-analytic predictions of Correa et al., Ludlow et al., and Diemer & Joyce (dashed lines) across all four suites.[^raw]
- `Density_profile_all.pdf` — stacked halo density profiles across the four simulation suites.[^raw]
- `NFW_einasto_fit.pdf` — comparison of NFW and Einasto profile fits to the simulated halo density profiles.[^raw]
- `Entropy_profile_all.pdf` — stacked pseudo-entropy / PPSD profiles across the four simulation suites.[^raw]
- `velocity_profile_all.pdf` — stacked velocity dispersion profiles across the four simulation suites.[^raw]
- `Parameter_mass_stacked.pdf` — fitted density and pseudo-entropy profile parameters as a function of halo mass.[^raw]
- `Parameter_mass_stacked_peak_height.pdf` — fitted density and pseudo-entropy profile parameters as a function of peak height $\nu$.[^raw]
- `MAH_CMH_history.pdf` — halo mass accretion histories (MAHs) and collapsed mass histories (CMHs) across cosmologies.[^raw]
- `chi_delta_s.pdf` — pseudo-entropy slope $\chi$ and profile parameter relations.[^raw]
- `Density_maps.png` — visualisations of the simulated dark matter density field.[^raw]
- `Density_box_test.pdf` — box-size convergence test for halo density profiles.[^raw]
- `Density_res_test.pdf` — numerical resolution convergence test for halo density profiles.[^raw]
- `Kernel_test_errors_density.pdf` — kernel estimation error test for density profiles.[^raw]
- `Kernel_test_r2_parameter.pdf` — kernel parameter test for $r^2$-weighted profiles.[^raw]

[^raw]: Brown, Shaun T. (2020). "Connecting the structure of dark matter haloes to the primordial power spectrum." 2020MNRAS.495.4994B.
