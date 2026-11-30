---
type: Source
title: "Dark matter halo concentrations in the Wilkinson Microwave Anisotropy Probe year 5 cosmology"
description: "Quantifies the dark matter halo concentration-mass-redshift relation across four orders of magnitude in mass in the WMAP5 cosmology using N-body simulations, finding 16–23% lower z=0 concentrations than in WMAP1."
tags: ["cosmology", "dark-matter-haloes", "n-body-simulations"]
aliases: ["2008MNRAS.390L..64D", "0804.2486"]
bibcode: "2008MNRAS.390L..64D"
arxiv: "0804.2486"
doi: "10.48550/arXiv.0804.2486"
year: 2008
first_author: "Duffy, Alan R."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:58:48Z }
resource: "https://ui.adsabs.harvard.edu/abs/2008MNRAS.390L..64D"
sources:
  - id: "raw"
    resource: "../../raw/2008MNRAS.390L..64D"
    title: "Dark matter halo concentrations in the Wilkinson Microwave Anisotropy Probe year 5 cosmology"
    author: "human:duffy"
    last_modified: "2008-01-01T00:00:00Z"
---

# Duffy (2008): Dark matter halo concentrations in the Wilkinson Microwave Anisotropy Probe year 5 cosmology

## Summary
Duffy et al. (2008) investigate the mass and redshift dependence of dark matter (DM) halo concentrations in the [WMAP](../entities/wmap.md) year 5 (WMAP5) cosmology using a suite of three $512^3$-particle $N$-body simulations (*L025*, *L100*, and *L400* with box sizes of 25, 100, and $400\,h^{-1}\mathrm{Mpc}$) run with [Gadget2](../entities/gadget2.md). Spanning halo masses $10^{11} - 10^{15}\,h^{-1}\mathrm{M}_\odot$ and redshifts $z = 0$--$2$, the authors fit both Navarro-Frenk-White (NFW) and Einasto density profiles across three overdensity definitions ($M_{\rm vir}$, $M_{200}$, and $M_{\rm mean}$) for both a full halo sample and a dynamically relaxed subsample.[^raw]

They demonstrate that the median concentration-mass-redshift relation $c(M, z)$ is well described by a power law across all tested profiles and halo definitions, with concentration decreasing with both halo mass and redshift. Because WMAP5 features a $\sim 13$ per cent lower $\sigma_8$ ($0.796$) than WMAP1 ($0.9$) used in the [Millennium Simulation](../entities/millennium.md), haloes of a given mass form later and consequently exhibit significantly lower $z=0$ concentrations—reduced by 23 per cent at $10^{11}\,h^{-1}\mathrm{M}_\odot$ to 16 per cent at $10^{14}\,h^{-1}\mathrm{M}_\odot$.[^raw]

While these lower concentrations may ease tensions between galaxy formation models and observations, they lie substantially below the NFW concentrations inferred from X-ray observations of galaxy groups and clusters around $z = 0.1$, with the discrepancy widening toward lower masses. The authors also recalibrate the semi-empirical NFW and Eke, Navarro & Steinmetz (ENS) formation-time prescriptions to match the WMAP5 simulation results.[^raw]

## Key Claims & Measurements
- **Simulation cosmology (WMAP5 CMB-only):** $[\Omega_m, \Omega_b, \Omega_\Lambda, h, \sigma_8, n_{\rm s}] = [0.258, 0.0441, 0.742, 0.719, 0.796, 0.963]$, compared to WMAP1 $[0.25, 0.045, 0.75, 0.73, 0.9, 1.0]$.[^raw]
- **Sample sizes at $z=0$:** 1269 haloes in the default sample ($\ge 10^4$ particles within $r_{\rm vir}$ and convergence radius $< 0.05\,r_{\rm vir}$) and 561 haloes in the relaxed sample (separation between most bound particle and FOF centre of mass $< 0.07\,r_{\rm vir}$).[^raw]
- **Reduction relative to Millennium Simulation (WMAP1):** Fixing $C=0$ and $M_{\rm pivot} = 10^{14}\,h^{-1}\mathrm{M}_\odot$ at $z=0$ gives $(A_{200}, B_{200}) = (3.93, -0.097)$ versus $(4.67, -0.11)$ from Neto et al. (2007), corresponding to concentrations lower by 23 per cent at $10^{11}\,h^{-1}\mathrm{M}_\odot$ and 16 per cent at $10^{14}\,h^{-1}\mathrm{M}_\odot$.[^raw]
- **Best-fit $c_{200}(M, z)$ for NFW ($M_{\rm pivot} = 2\times 10^{12}\,h^{-1}\mathrm{M}_\odot$):**
  - Full sample ($z=0$): $A_{200} = 5.74 \pm 0.12$, $B_{200} = -0.097 \pm 0.006$.[^raw]
  - Full sample ($z=0$--$2$): $A_{200} = 5.71 \pm 0.12$, $B_{200} = -0.084 \pm 0.006$, $C_{200} = -0.47 \pm 0.04$.[^raw]
  - Relaxed sample ($z=0$): $A_{200} = 6.67 \pm 0.11$, $B_{200} = -0.092 \pm 0.007$.[^raw]
  - Relaxed sample ($z=0$--$2$): $A_{200} = 6.71 \pm 0.12$, $B_{200} = -0.091 \pm 0.009$, $C_{200} = -0.44 \pm 0.05$.[^raw]
- **Best-fit $c_{200}(M, z)$ for Einasto ($M_{\rm pivot} = 2\times 10^{12}\,h^{-1}\mathrm{M}_\odot$):**
  - Full sample ($z=0$--$2$): $A_{200} = 6.40 \pm 0.16$, $B_{200} = -0.108 \pm 0.007$, $C_{200} = -0.62 \pm 0.04$.[^raw]
  - Relaxed sample ($z=0$--$2$): $A_{200} = 7.74^{+0.15}_{-0.16}$, $B_{200} = -0.123^{+0.009}_{-0.008}$, $C_{200} = -0.60 \pm 0.05$.[^raw]
- **Halo definition dependence:** At $z=0$, $c_{\rm mean}$ values are nearly twice as large as $c_{200}$ (e.g., Full NFW $z=0$--$2$: $A_{\rm vir} = 7.85^{+0.17}_{-0.18}$, $B_{\rm vir} = -0.081 \pm 0.006$, $C_{\rm vir} = -0.71 \pm 0.04$; $A_{\rm mean} = 10.14^{+0.22}_{-0.23}$, $B_{\rm mean} = -0.081 \pm 0.006$, $C_{\rm mean} = -1.01 \pm 0.04$), converging at high redshift where $\rho_{\rm crit} \approx \rho_{\rm mean}$.[^raw]
- **Relaxation offset & lognormal scatter:** At $z=0$, median concentrations for the relaxed sample are $\sim 10$ per cent higher than for the default sample; lognormal scatter is $\sigma(\log_{10} c_{200}) = 0.15$ (NFW) and $0.17$ (Einasto) for the default sample, dropping to $0.11$ (NFW) and $0.12$ (Einasto) for relaxed haloes.[^raw]
- **Semi-empirical prescriptions:** Modified NFW parameters $(F, f, C) = (0.05, 0.01, 300)$ fit the full sample (and $(0.23, 0.01, 1000)$ for the relaxed sample, though poorly constrained), replacing the original $(0.5, 0.01, 3000)$; the ENS prescription best fits are $C_\sigma = 29$ (NFW) and $C_\sigma = 30$ (Einasto).[^raw]

## Key Equations & Formalism
- **NFW density profile:**
  $$\rho(r) = \rho_{\rm crit} \frac{\delta_{\rm c}}{(r/r_{\rm s})(1+r/r_{\rm s})^{2}}$$
  where $\rho_{\rm crit} = 3H^2 / 8\pi G$ is the critical density, $\delta_{\rm c}$ is the characteristic density contrast, and $r_{\rm s}$ is the scale radius, giving concentration $c_{200} \equiv r_{200}/r_{\rm s}$.[^raw]
- **Einasto density profile:**
  $$\frac{{\rm d}\ln \rho}{{\rm d}\ln r} = -2 \left(\frac{r}{r_{-2}}\right)^{\alpha}, \qquad \ln(\rho/\rho_{-2}) = -\frac{2}{\alpha}\left[\left(\frac{r}{r_{-2}}\right)^\alpha - 1\right]$$
  where $r_{-2}$ is the radius where the logarithmic density slope equals $-2$, $\rho_{-2}$ is the density at $r_{-2}$, $c_{200} \equiv r_{200}/r_{-2}$, and $\alpha$ is fixed via the peak-height relation $\alpha(\nu)$ of Gao et al. (2008).[^raw]
- **Concentration-mass-redshift fitting function:**
  $$c = A (M / M_{\rm pivot})^B (1 + z)^C$$
  where $M_{\rm pivot} = 2 \times 10^{12}\,h^{-1}\mathrm{M}_\odot$ is chosen to minimize covariance between $A$ and $B$.[^raw]
- **ENS collapse-epoch condition:**
  $$D(z_c)\,\sigma_{\rm eff}(M_{\rm s}) = \frac{1}{C_\sigma}$$
  where $D(z)$ is the linear growth factor, $\sigma_{\rm eff}(M)$ is the effective linear power spectrum amplitude at $z=0$, $M_{\rm s} = M(r < 2.17 r_{\rm s})$, and $C_\sigma$ is the single free parameter.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $c_{200}, c_{\rm vir}, c_{\rm mean}$ | Halo concentration ($r_{\Delta}/r_{\rm s}$ or $r_{\Delta}/r_{-2}$) | dimensionless |
| $M_{200}, M_{\rm vir}, M_{\rm mean}$ | Halo mass within $r_{200}$, $r_{\rm vir}$, or $r_{\rm mean}$ | $h^{-1}\mathrm{M}_\odot$ |
| $r_{\rm s}$ | NFW scale radius | $h^{-1}\mathrm{Mpc}$ or $h^{-1}\mathrm{kpc}$ |
| $r_{-2}$ | Einasto radius where ${\rm d}\ln\rho/{\rm d}\ln r = -2$ | $h^{-1}\mathrm{Mpc}$ or $h^{-1}\mathrm{kpc}$ |
| $\delta_{\rm c}$ | NFW characteristic density contrast | dimensionless |
| $\rho_{\rm crit}$ | Critical density of the Universe ($3H^2 / 8\pi G$) | $\mathrm{M}_\odot\,\mathrm{Mpc}^{-3}$ |
| $\alpha$ | Einasto rolling power-law shape parameter | dimensionless |
| $\nu$ | Dimensionless peak-height parameter ($\delta_{\rm crit}/\sigma(M_{\rm vir}, z)$) | dimensionless |
| $A, B, C$ | Amplitude, mass slope, and $(1+z)$ exponent of $c(M,z)$ | dimensionless |
| $M_{\rm pivot}$ | Pivot mass for $c(M,z)$ fits ($2\times 10^{12}$) | $h^{-1}\mathrm{M}_\odot$ |
| $\sigma(\log_{10} c_{200})$ | Lognormal scatter in $\log_{10}$ concentration | dex |
| $C_\sigma$ | ENS collapse-redshift normalization parameter | dimensionless |

## Data, Mocks & Tools Used
- [Gadget2](../entities/gadget2.md) — TreePM $N$-body code used to run the *L025*, *L100*, and *L400* DM-only simulations.[^raw]
- **CMBFAST** (`entities/cmbfast`, candidate) — Boltzmann code (v. 4.1) used to generate the linear transfer function at $z=127$.[^raw]
- [SUBFIND](../entities/subfind.md) — Halo and subhalo finder whose spherical overdensity routine defines halo virial masses and radii around Friends-of-Friends groups.[^raw]
- **charden** (`entities/charden`, candidate) and **cens** (`entities/cens`, candidate) — Codes used to evaluate the NFW and ENS $c(M)$ prescriptions, respectively.[^raw]

## Entities Mentioned
- [WMAP](../entities/wmap.md) — Source of the WMAP5 cosmological parameters (and WMAP1 baseline) governing halo formation times and concentrations.[^raw]
- [Millennium Simulation](../entities/millennium.md) — WMAP1 $N$-body benchmark ($500\,h^{-1}\mathrm{Mpc}$, $2160^3$ particles) used to quantify the $\sigma_8$ shift in $c(M)$.[^raw]
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Combined with WMAP1 to define the Millennium Simulation cosmology.[^raw]
- [SUBFIND](../entities/subfind.md) — Used for spherical overdensity halo mass and centre definitions.[^raw]

## Concepts Covered
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Two-parameter DM halo density profile fit to all resolved haloes.[^raw]
- **Einasto Profile** (`concepts/einasto-profile`, candidate) — Three-parameter rolling power-law profile reduced to two parameters via $\alpha(\nu)$.[^raw]
- [Halo Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — Core power-law $c(M,z)$ measurement and comparison to NFW/ENS prescriptions.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Appears via the peak-height parameter $\nu = \delta_{\rm crit}/\sigma(M_{\rm vir}, z)$ used in $\alpha(\nu)$.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Discussed as omitted gas/baryonic physics that could alter halo concentrations relative to DM-only predictions.[^raw]

## Limitations & Caveats
- **Dark-matter-only physics:** Simulations neglect baryonic/gas physics, which may modify halo concentrations and partially explain discrepancies with X-ray cluster observations.[^raw]
- **X-ray observational selection bias:** Observed group/cluster samples (e.g., Buote et al. 2007; Schmidt & Allen 2007) may be biased toward high-concentration systems because such haloes tend to have higher X-ray luminosities, especially at the group scale.[^raw]
- **Relaxed-sample NFW prescription degeneracy:** The modified NFW prescription parameters $(0.23, 0.01, 1000)$ for the relaxed halo sample are noted as poorly constrained.[^raw]
- **ENS Einasto discrepancy at low mass:** While the ENS prescription fits NFW profiles well below $z=2$, it underestimates $z=0$ Einasto concentrations for $M < 10^{12}\,h^{-1}\mathrm{M}_\odot$.[^raw]

## Key Figures
- `DM_N512_Einasto_DM_Bins_PeakHeight_alpha_sims.eps` — Einasto shape parameter $\alpha$ as a function of peak height $\nu$ for stacked haloes at $z=0, 1, 2$, compared against the Gao et al. (2008) relation.[^raw]
- `DM_N512_3.eps` — Median NFW $c_{200}(M_{200})$ relations at $z=0, 1, 2$ with power-law fits, Neto et al. (2007) WMAP1 comparison, and NFW/ENS/Bullock prescriptions.[^raw]
- `DM_N512_DM_conc_Log_evo_sims_allhaloes.eps` — Histograms of $z=0$ halo concentrations for NFW and Einasto fits across the default and relaxed samples, illustrating lognormal scatter and the unrelaxed low-$c$ tail.[^raw]
- `DM_N512_DM_NFW_Mvir_cvir_cluster.eps` — Comparison of predicted $z=0.1$ NFW $c_{\rm vir}(M_{\rm vir})$ medians and $\pm 1\sigma$ scatter (default and relaxed) against X-ray group/cluster measurements.[^raw]

[^raw]: Duffy, Alan R. (2008). "Dark matter halo concentrations in the Wilkinson Microwave Anisotropy Probe year 5 cosmology." 2008MNRAS.390L..64D.
