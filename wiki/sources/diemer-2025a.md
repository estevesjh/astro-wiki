---
type: Source
title: "A dynamics-based density profile for dark haloes - III. Parameter space"
description: "Analyses the parameter space of the truncated Einasto orbiting plus power-law infalling halo density profile, demonstrating non-degeneracy in stacked profiles and physical links to formation time and accretion rate."
tags: ["halo-structure", "dark-matter", "n-body-simulations"]
aliases: ["2025MNRAS.536.1718D", "2410.17324"]
bibcode: "2025MNRAS.536.1718D"
arxiv: "2410.17324"
doi: "10.48550/arXiv.2410.17324"
year: 2025
first_author: "Diemer, Benedikt"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:22:03Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025MNRAS.536.1718D"
sources:
  - id: "raw"
    resource: "../../raw/2025MNRAS.536.1718D"
    title: "A dynamics-based density profile for dark haloes - III. Parameter space"
    author: "human:diemer"
    last_modified: "2025-01-01T00:00:00Z"
---

# Diemer (2025): A dynamics-based density profile for dark haloes - III. Parameter space

## Summary

This paper investigates the parameter space of the dynamics-based dark matter halo density profile introduced in Paper II of the series, which models the total density as the sum of an orbiting term (an exponentially truncated Einasto profile, Model B) and a power-law infalling overdensity term.[^raw] Using the Erebos suite of $14$ $N$-body simulations (each with $1024^3$ particles) spanning two $\Lambda$CDM cosmologies and four self-similar Einstein-de Sitter universes, the author separates orbiting and infalling particles dynamically via first pericentre passage in [SPARTA](../entities/sparta.md) and fits both averaged and individual halo profiles from $0.01$ to $10\, R_{\rm 200m}$.[^raw]

The analysis shows that the six free parameters—scale radius $r_{\rm s}$, truncation radius $r_{\rm t}$, Einasto steepening $\alpha$, truncation sharpness $\beta$, infalling normalization $\delta_1$, and infalling slope $s$—are largely non-degenerate in averaged profiles, and that fits to total profiles generally recover the underlying properties of the separate orbiting and infalling components.[^raw] Crucially, the two characteristic radii $r_{\rm s}$ and $r_{\rm t}$ respond to distinct physical drivers: $r_{\rm s}$ tracks halo formation time while $r_{\rm t}$ tracks recent mass accretion rate $\Gamma$, making $r_{\rm t}$ a cleaner and more model-independent indicator of accretion rate than the steepest-slope radius $r_{\rm steep}$.[^raw]

## Key Claims & Measurements

- The commonly cited dependence of the Einasto steepening parameter $\alpha$ on peak height $\nu$ is an artefact of fitting untruncated Einasto profiles to truncated halo profiles; in the new truncated fits, $\alpha$ is independent of $\nu$ and decreases with accretion rate $\Gamma$.[^raw]
- In averaged $\Lambda$CDM profiles at $z = 0$, the truncation radius follows a tight relation with dynamical mass accretion rate $\Gamma \equiv \Delta \ln M_{\rm 200m} / \Delta \ln a$, approximated by $r_{\rm t} / R_{\rm 200m} \approx 0.49 + 1.29\, e^{-\Gamma / 1.61}$.[^raw]
- The steepest-slope radius $r_{\rm steep}$ breaks down as an accretion-rate indicator at $\Gamma \lesssim 2$ due to competition with the infalling profile and the second-orbit caustic, and the ratio $r_{\rm steep} / r_{\rm t}$ varies by up to $50\%$ across $\nu$ and $\Gamma$ (with DK14 fits yielding $\sim 10\%$ lower $r_{\rm steep}$ at high $\Gamma$).[^raw]
- In individual halo fits (performed with fixed $\alpha = 0.18$ and $\beta = 3$), parameters exhibit substantial scatter but preserve the same physical trends with accretion rate as averaged profiles.[^raw]
- Compared against the dynamically measured 75th-percentile apocentre splashback radius $R_{\rm sp,75\%}$ from [SPARTA](../entities/sparta.md), $r_{\rm t}$ measured from orbiting-only fits tracks $R_{\rm sp,75\%}$ with a $68\%$ scatter of $0.13$ dex, whereas $r_{\rm t}$ from total-profile fits shows a larger scatter of $0.24$ dex.[^raw]
- Halo samples are restricted to isolated host haloes with at least $500$ particles within $R_{\rm 200m}$ and unbound mass fraction $M_{\rm 200m,all} / M_{\rm 200m,bnd} < 1.5$, fitted using a Cauchy loss function with a $5\%$ systematic error added in quadrature.[^raw]

## Key Equations & Formalism

- Orbiting profile (Model B) with fixed nuisance parameter $\eta = 0.1$, designed to preserve $\gamma(r_{\rm s}) = -2$ even when $r_{\rm s} \to r_{\rm t}$:
  $$\rho_{\rm orb}(r) = \rho_{\rm s} e^{S(r)}, \quad S(r) = -\frac{2}{\alpha} \left[ \left(\frac{r}{r_{\rm s}}\right)^\alpha - 1 \right] - \frac{1}{\beta} \left[ \left(\frac{r}{r_{\rm t}}\right)^\beta - \left(\frac{r_{\rm s}}{r_{\rm t}}\right)^\beta \right] + \frac{1}{\eta} \left(\frac{r_{\rm s}}{r_{\rm t}}\right)^\beta \left[ \left(\frac{r}{r_{\rm s}}\right)^\eta - 1 \right]$$
  where $\rho_{\rm s}$ is the density normalization, $r_{\rm s}$ is the scale radius, $r_{\rm t}$ is the truncation radius, $\alpha$ is the Einasto steepening parameter, and $\beta$ controls truncation sharpness.[^raw]
- Infalling profile over $r \lesssim 10\, R_{\rm 200m}$:
  $$\rho_{\rm inf}(r) = \rho_{\rm m} \left( \frac{\delta_1}{\sqrt{(\delta_1 / \delta_{\rm max})^2 + (r / R_{\rm 200m})^{2s}}} + 1 \right)$$
  where $\rho_{\rm m}(z)$ is the mean matter density, $\delta_1$ is the infalling normalization at $R_{\rm 200m}$, $s$ is the infalling power-law slope, and $\delta_{\rm max}$ is the central asymptotic overdensity.[^raw]
- Effective linear power-spectrum slope at the Lagrangian radius $R_{\rm L}$:
  $$n_{\rm eff}(\nu, z) = -2 \left. \frac{d\ln \sigma(R, z)}{d \ln R} \right|_{R = R_{\rm L}} - 3$$
  where $\sigma(R, z)$ is the linear matter variance.[^raw]
- Cauchy loss function minimized in log-parameter space:
  $$\chi_{\rm cauchy}^2 \equiv \sum_i \ln \left(1 + \chi_i^2 \right), \quad \chi_i \equiv \frac{\ln \rho_{i,\rm fit} - \ln \rho_{i,\rm data}}{\ln(1 + \sigma_i / \rho_{i,\rm data})}$$
  where $i$ indexes radial bins and $\sigma_i$ is the bin uncertainty.[^raw]
- Empirical $\Lambda$CDM ($z = 0$) relation between truncation radius and accretion rate:
  $$r_{\rm t} / R_{\rm 200m} \approx 0.49 + 1.29\, e^{-\Gamma / 1.61}$$
  where $\Gamma$ is the dynamical mass accretion rate.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $r_{\rm s}$ | Scale radius where $\gamma(r_{\rm s}) = -2$ | $R_{\rm 200m}$ (or physical length) |
| $r_{\rm t}$ | Truncation radius of the orbiting term | $R_{\rm 200m}$ (or physical length) |
| $\alpha$ | Einasto inner steepening parameter | dimensionless |
| $\beta$ | Orbiting profile truncation sharpness | dimensionless |
| $\eta$ | Model B nuisance parameter (fixed to $0.1$) | dimensionless |
| $\rho_{\rm s}$ | Orbiting profile density normalization at $r_{\rm s}$ | $\rho_{\rm m}(z)$ |
| $\delta_1$ | Infalling profile overdensity normalization at $R_{\rm 200m}$ | dimensionless |
| $s$ | Infalling profile power-law slope | dimensionless |
| $\delta_{\rm max}$ | Central asymptotic infalling overdensity | dimensionless |
| $R_{\rm 200m}$ | Spherical overdensity radius enclosing $200\,\rho_{\rm m}(z)$ | physical length |
| $\nu$ | Peak height $\delta_{\rm c} / \sigma(M_{\rm 200m})$ ($\delta_{\rm c} = 1.686$) | dimensionless |
| $\Gamma$ | Dynamical mass accretion rate $\Delta \ln M_{\rm 200m} / \Delta \ln a$ | dimensionless |
| $r_{\rm steep}$ | Radius of steepest logarithmic density slope | $R_{\rm 200m}$ |
| $R_{\rm sp,75\%}$ | Dynamical splashback radius (75th percentile of first apocentres) | $R_{\rm 200m}$ |

## Data, Mocks & Tools Used

- [Erebos simulation suite](../entities/erebos.md) — $14$ $N$-body simulations ($1024^3$ particles each) in [WMAP](../entities/wmap.md) ([Bolshoi](../entities/bolshoi.md)), [Planck](../entities/planck.md), and four self-similar ($n = -1, -1.5, -2, -2.5$) cosmologies.[^raw]
- [CAMB](../entities/camb.md) — generates initial linear matter power spectra.[^raw]
- [2LPTic](../entities/2lptic.md) — generates initial particle conditions from power spectra.[^raw]
- [Gadget2](../entities/gadget2.md) — evolves dark matter particle distributions.[^raw]
- [Rockstar](../entities/rockstar.md) and [Consistent-Trees](../entities/consistent-trees.md) — phase-space halo finding and merger-tree construction.[^raw]
- [SPARTA](../entities/sparta.md) — tracks particle trajectories to split orbiting and infalling components by first pericentre and measures dynamical $R_{\rm sp,75\%}$.[^raw]
- [Colossus](../entities/colossus.md) — cosmology and halo calculations used in the analysis.[^raw]

## Entities Mentioned

- [Erebos simulation suite](../entities/erebos.md) — primary $N$-body simulation suite analysed.[^raw]
- [Bolshoi](../entities/bolshoi.md) — WMAP7 $\Lambda$CDM cosmology reference ($\Omega_{\rm m}=0.27$, $\sigma_8=0.82$, $h=0.7$).[^raw]
- [WMAP](../entities/wmap.md) — WMAP7 cosmological parameters for the first $\Lambda$CDM simulation set.[^raw]
- [Planck](../entities/planck.md) — Planck-like cosmological parameters ($\Omega_{\rm m}=0.32$, $\sigma_8=0.834$, $h=0.67$).[^raw]
- [CAMB](../entities/camb.md) — Boltzmann solver for initial power spectra.[^raw]
- [2LPTic](../entities/2lptic.md) — initial conditions generator.[^raw]
- [Gadget2](../entities/gadget2.md) — $N$-body gravity solver.[^raw]
- [Rockstar](../entities/rockstar.md) — phase-space halo finder.[^raw]
- [Consistent-Trees](../entities/consistent-trees.md) — merger-tree builder.[^raw]
- [SPARTA](../entities/sparta.md) — particle-orbit dynamics and splashback code.[^raw]
- [Colossus](../entities/colossus.md) — Python cosmology toolkit.[^raw]

## Concepts Covered

- [NFW Profile](../concepts/nfw-profile.md) — baseline two-parameter halo profile and mass-concentration framework contrasted with truncated Einasto.[^raw]
- [Einasto Profile](../concepts/einasto-profile.md) — three-parameter inner profile extended by the Model B truncation term.[^raw]
- [Splashback Radius](../concepts/splashback-radius.md) — physical halo boundary compared against $r_{\rm t}$ and $r_{\rm steep}$.[^raw]
- [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — scale-radius dependence on mass/peak height and formation epoch.[^raw]
- [Halo Model](../concepts/halo-model.md) — decomposition into orbiting (1-halo) and infalling (outer) density components.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — peak-height $\nu$ and power-spectrum slope $n_{\rm eff}$ conventions.[^raw]
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — observational context where mass-concentration parameter degeneracies caused the over-concentration problem.[^raw]

## Limitations & Caveats

- The power-law infalling profile (Model B's outer term) is a purely phenomenological fit designed for $r \lesssim 10\, R_{\rm 200m}$ and should not be extrapolated to large linear scales or used to model the matter correlation function $\xi_{\rm mm}$ without a more complex prescription.[^raw]
- Model B fixes the nuisance parameter $\eta = 0.1$, and individual-halo fits require fixing $\alpha = 0.18$ and $\beta = 3$ to avoid parameter degeneracies, yet still exhibit large scatter ($0.24$ dex in $r_{\rm t}$ vs $R_{\rm sp,75\%}$) and extreme outliers in total-profile fits.[^raw]
- Inner radial bins affected by force resolution or two-body scattering are excluded, so the Model B extrapolation at $r \ll r_{\rm s}$ is not numerically tested.[^raw]
- The $r_{\rm t}$–$\Gamma$ fitting formula is calibrated for $\Lambda$CDM at $z = 0$; self-similar universes exhibit larger scatter around this relation.[^raw]

## Key Figures

- `parameters_modb+plmk.pdf` — impact of varying each free parameter ($r_{\rm s}$, $r_{\rm t}$, $\alpha$, $\beta$, $\delta_1$, $s$) on the Model B plus infalling profile.[^raw]
- `fits_summary_md_fits.pdf` — dependence of best-fit total, orbiting, and infalling profiles and logarithmic slopes on peak height $\nu$, redshift $z$, accretion rate $\Gamma$, and power-spectrum slope $n$.[^raw]
- `paramrel_paper_rsteep_xGamma.pdf` — comparison of $r_{\rm t}$ and $r_{\rm steep}$ as functions of accretion rate $\Gamma$ against DK14 and More et al. (2015) relations.[^raw]
- `paramrel_paper_rsteep_xnu.pdf` — ratio $r_{\rm steep} / r_{\rm t}$ as a function of peak height $\nu$ across redshifts.[^raw]
- `ind_rsp_orb_Rsp-apr-p75.pdf` — recovery of dynamical $R_{\rm sp,75\%}$ from $r_{\rm t}$ in orbiting-only individual halo fits ($0.13$ dex scatter).[^raw]
- `ind_rsp_tot_Rsp-apr-p75.pdf` — recovery of dynamical $R_{\rm sp,75\%}$ from $r_{\rm t}$ in total-profile individual halo fits ($0.24$ dex scatter).[^raw]
- `ind_orb_tot_rs.pdf`, `ind_orb_tot_rt.pdf`, `paramrel_ind_timescales_a_half.pdf`, `paramrel_ind_timescales_a_last_mm.pdf`, `paramrel_paper_alpha_einasto.pdf`, `paramrel_paper_alpha_modb.pdf`, `paramrel_paper_gamma.pdf`, `paramrel_paper_gamma_inf.pdf`, `paramrel_paper_nu.pdf` — additional parameter-relation and individual-halo comparison figures in the raw bundle.[^raw]

[^raw]: Diemer, Benedikt (2025). "A dynamics-based density profile for dark haloes - III. Parameter space." 2025MNRAS.536.1718D.
