---
type: Source
title: "Profiles of dark haloes: evolution, scatter and environment"
description: "Statistical analysis of ~5000 simulated LambdaCDM dark-matter haloes (10^11-10^14 h^-1 Msun) establishing that median NFW concentration evolves as c_vir propto (1+z)^-1 with a 1-sigma scatter of Delta(log c_vir) = 0.18 and environmental enhancement in dense regions and subhaloes."
tags: ["cosmology", "dark-matter-haloes", "nfw-profile"]
aliases: ["2001MNRAS.321..559B", "astro-ph/9908159"]
bibcode: "2001MNRAS.321..559B"
arxiv: "astro-ph/9908159"
doi: "10.1046/j.1365-8711.2001.04068.x"
year: 2001
first_author: "Bullock, J. S."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:56:38Z }
resource: "https://ui.adsabs.harvard.edu/abs/2001MNRAS.321..559B"
sources:
  - id: "raw"
    resource: "../../raw/2001MNRAS.321..559B"
    title: "Profiles of dark haloes: evolution, scatter and environment"
    author: "human:bullock"
    last_modified: "2001-01-01T00:00:00Z"
---

# Bullock (2001): Profiles of dark haloes: evolution, scatter and environment

## Summary

Bullock et al. (2001) analyze the density profiles of a large, fair statistical sample of $\sim 5000$ dark-matter haloes spanning $10^{11}\text{--}10^{14}\,h^{-1}M_\odot$ in a high-resolution $60\,h^{-1}{\rm Mpc}$ $N$-body simulation of a flat $\Lambda$CDM cosmology ($\Omega_{\rm m} = 0.3$, $\Omega_\Lambda = 0.7$).[^raw] Parameterizing profiles with the two-parameter Navarro-Frenk-White (NFW) form via the concentration $c_{\rm vir} \equiv R_{\rm vir}/r_{\rm s}$, the authors measure the mean $c_{\rm vir}\text{--}M_{\rm vir}$ relation, its redshift evolution, its intrinsic scatter, and its dependence on environment and substructure, including subhaloes within host haloes.[^raw]

Contrary to the NFW97 toy model—which assumes constant collapse-fraction and overdensity parameters and over-predicts concentrations at $z \gtrsim 1$—the simulation shows that at fixed halo mass the median concentration evolves as $c_{\rm vir} \propto (1+z)^{-1}$, corresponding to an approximately constant inner scale radius $r_{\rm s}(z)$.[^raw] The authors present a revised two-parameter analytic toy model that defines the collapse epoch $a_{\rm c}$ from the typical collapsing mass $M_*(a_{\rm c})$ and reproduces both the $z=0$ mass-concentration relation and its redshift evolution.[^raw]

The authors also find a substantial intrinsic scatter in concentration at fixed mass, $\Delta(\log c_{\rm vir}) = 0.18$ ($1\sigma$), which translates into a $1\sigma$ scatter in maximum circular velocity of $\Delta V_{\rm max}/V_{\rm max} = 0.12$—larger than the reported intrinsic scatter of the Tully-Fisher (TF) relation.[^raw] Using an adiabatic baryonic-contraction model for exponential discs, they show that higher $c_{\rm vir}$ produces smaller disc scale lengths $r_{\rm d}$ and higher star-formation rates and luminosities, generating a positive correlation between $L/M_{\rm vir}$ and $V_{\rm max}$ that can reduce the predicted TF scatter by more than a factor of 2.[^raw]

## Key Claims & Measurements

- **Sample & Cosmology:** The $z=0$ sample contains $\sim 5000$ haloes over $10^{11}\text{--}10^{14}\,h^{-1}M_\odot$ in a $60\,h^{-1}{\rm Mpc}$ $\Lambda$CDM simulation ($\Omega_{\rm m} = 0.3$, $\Omega_\Lambda = 0.7$), where the spherical top-hat virial overdensity at $z=0$ is $\Delta_{\rm vir} \simeq 337$.[^raw]
- **Redshift Evolution of Concentration:** At fixed halo mass, the median concentration evolves as $c_{\rm vir} \propto (1+z)^{-1}$, corresponding to $r_{\rm s}(z) \sim \text{constant}$ and predicting more extended, lower-surface-brightness discs at high redshift than expected from NFW97.[^raw]
- **Intrinsic Scatter:** At fixed virial mass, distinct haloes exhibit a $1\sigma$ concentration scatter of $\Delta(\log c_{\rm vir}) = 0.18$, corresponding to a maximum circular velocity scatter of $\Delta V_{\rm max}/V_{\rm max} \simeq 0.12$ (1.3 to 4 times the reported intrinsic TF scatter).[^raw]
- **Environmental & Subhalo Trends:** Subhaloes and haloes residing in dense environments are systematically more concentrated than isolated ("distinct") haloes and display a larger scatter in concentration.[^raw]
- **Tully-Fisher Scatter Reduction:** For a $V_{\rm vir} = 200\ {\rm km\,s^{-1}}$ halo, the 68% concentration range ($c_{\rm vir}: 9.2 \rightarrow 21.3$) corresponds under adiabatic contraction to disc scale lengths $r_{\rm d}: 4.0 \rightarrow 2.6\,h^{-1}{\rm kpc}$ ($r_{\rm d} \propto c_{\rm vir}^{-0.5}$) and $V_{\rm max} \propto c_{\rm vir}^{0.27}$; combined with a Schmidt star-formation law ($\dot{\rho} \propto \rho^{1.5}$), this yields $L \propto r_{\rm d}^{-1} \propto c_{\rm vir}^{0.5}$ and reduces TF luminosity scatter by more than a factor of 2.[^raw]
- **Halo-Finder Completeness:** Cross-checks against a separate BDM halo finder and the mass-function turnover yield $\sim 80\%$ completeness at $N_{\rm particles} \sim 150$ and $\gtrsim 95\%$ completeness at $N_{\rm particles} \sim 500$, using a truncation-upturn significance threshold $\sigma_{R_{\rm t}} = 1.5$ and iterative unbound-particle removal to $< 1\%$.[^raw]

## Key Equations & Formalism

- **NFW Density Profile:**
  $$\rho_{\rm NFW}(r) = \frac{\rho_{\rm s}}{(r/r_{\rm s})(1 + r/r_{\rm s})^2}$$
  where $r_{\rm s}$ is the inner scale radius (equal to $r_{-2}$, where the logarithmic slope is $-2$) and $\rho_{\rm s} = 4\rho_{\rm NFW}(r_{\rm s})$ is the characteristic inner density.[^raw]
- **Virial Mass, Concentration, and Enclosed Mass Relation:**
  $$M_{\rm vir} \equiv \frac{4\pi}{3}\Delta_{\rm vir}\rho_{\rm u} R_{\rm vir}^3, \qquad c_{\rm vir} \equiv \frac{R_{\rm vir}}{r_{\rm s}}, \qquad M_{\rm vir} = 4\pi \rho_{\rm s} r_{\rm s}^3 A(c_{\rm vir}), \quad A(c_{\rm vir}) \equiv \ln(1+c_{\rm vir}) - \frac{c_{\rm vir}}{1+c_{\rm vir}}$$
  where $\rho_{\rm u}$ is the mean universal matter density and $\Delta_{\rm vir} \simeq (18\pi^2 + 82x - 39x^2)/\Omega(z)$ with $x \equiv \Omega(z)-1$ for flat cosmologies.[^raw]
- **Circular Velocity Curve & Maximum Velocity:**
  $$V_{\rm c}^2(r) = V_{\rm vir}^2 \frac{c_{\rm vir}}{A(c_{\rm vir})}\frac{A(x)}{x}, \qquad \frac{V_{\rm max}^2}{V_{\rm vir}^2} \simeq 0.216\,\frac{c_{\rm vir}}{A(c_{\rm vir})}$$
  where $x \equiv r/r_{\rm s}$, $V_{\rm vir}^2 \equiv G M_{\rm vir}/R_{\rm vir}$, and the maximum circular velocity $V_{\rm max}$ occurs at $r_{\rm max} \simeq 2.16\,r_{\rm s}$.[^raw]
- **Adiabatic-Contraction Disc Scale Length:**
  $$r_{\rm d} \simeq 5.7\,h^{-1}{\rm kpc}\left(\frac{R_{\rm vir}}{100\,h^{-1}{\rm kpc}}\right)\left[1 + (c_{\rm vir}/3.73)^{0.71}\right]^{-1}$$
  accurate to within $1\%$ for $1 < c_{\rm vir} < 50$, assuming cold disc gas mass $\sim 0.03\,M_{\rm vir}$ and halo spin parameter $\lambda = 0.035$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $r_{\rm s}$ | NFW inner scale radius (equivalent to $r_{-2}$, log slope $-2$) | $h^{-1}{\rm kpc}$ or $h^{-1}{\rm Mpc}$ |
| $\rho_{\rm s}$ | NFW characteristic inner density ($\rho_{\rm s} = 4\rho_{\rm NFW}(r_{\rm s})$) | $h^2 M_\odot\,{\rm kpc}^{-3}$ |
| $R_{\rm vir}$ | Halo virial radius enclosing mean density $\Delta_{\rm vir}\rho_{\rm u}$ | $h^{-1}{\rm kpc}$ or $h^{-1}{\rm Mpc}$ |
| $M_{\rm vir}$ | Halo virial mass within $R_{\rm vir}$ | $h^{-1}M_\odot$ |
| $V_{\rm vir}$ | Virial circular velocity ($V_{\rm vir}^2 \equiv G M_{\rm vir}/R_{\rm vir}$) | ${\rm km\,s^{-1}}$ |
| $\Delta_{\rm vir}$ | Virial overdensity relative to $\rho_{\rm u}$ ($\simeq 337$ at $z=0$ in $\Lambda$CDM) | dimensionless |
| $c_{\rm vir}$ | Halo concentration parameter ($c_{\rm vir} \equiv R_{\rm vir}/r_{\rm s}$) | dimensionless |
| $V_{\rm max}$ | Maximum circular velocity of the halo (at $r_{\rm max} \simeq 2.16\,r_{\rm s}$) | ${\rm km\,s^{-1}}$ |
| $r_{\rm d}$ | Exponential disc scale length after adiabatic contraction | $h^{-1}{\rm kpc}$ |
| $R_{\rm t}$ | Halo truncation radius where $d\log\rho/d\log r > 0$ signals overlap | $h^{-1}{\rm kpc}$ |
| $\lambda$ | Halo dimensionless spin parameter ($\lambda = 0.035$ fiducial) | dimensionless |

## Data, Mocks & Tools Used

- **60 h^-1 Mpc LambdaCDM N-body Simulation** (`entities/lcdm-60mpc-sim`, candidate) — High-resolution dissipationless $N$-body simulation ($\Omega_{\rm m}=0.3$, $\Omega_\Lambda=0.7$) providing $\sim 5000$ haloes across $10^{11}\text{--}10^{14}\,h^{-1}M_\odot$ at $z=0$ and high-redshift outputs.[^raw]
- **Bound Density Maxima (BDM) & NFW-Fitting Halo Finder** (`entities/bdm`, candidate) — Spherical density-peak finder with iterative centre-of-mass refinement, truncation radius $R_{\rm t}$ detection, unbound-particle removal, and completeness cross-checks.[^raw]

## Entities Mentioned

- None of the canonical surveys, telescopes, simulations, or codes in the controlled vocabulary are explicitly named in the provided text excerpt; the analysis relies on the **60 h^-1 Mpc LambdaCDM N-body Simulation** (`entities/lcdm-60mpc-sim`, candidate) and **Bound Density Maxima (BDM)** (`entities/bdm`, candidate) halo-finding pipeline.[^raw]

## Concepts Covered

- [Navarro-Frenk-White (NFW) Density Profile](../concepts/nfw-profile.md) — Two-parameter density profile $\rho_{\rm NFW}(r)$ used to fit all distinct haloes and subhaloes across mass and redshift.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Used via the observed mass-function roll-over to independently verify halo-finder completeness at low particle numbers.[^raw]
- [Halo Model](../concepts/halo-model.md) — Provides the structural parameterization of dark-matter haloes and subhaloes ($M_{\rm vir}$, $c_{\rm vir}$, $R_{\rm vir}$) underlying galaxy-formation and lensing models.[^raw]

## Limitations & Caveats

- **Dissipationless Simulation & Baryonic Contraction:** The $N$-body simulation models dark matter only; comparisons with observed disc rotation curves and $r_{\rm max}$ require accounting for baryonic infall and adiabatic contraction, which is treated only analytically in the TF-scatter estimate.[^raw]
- **Core Resolution ($r \lesssim 0.02\,R_{\rm vir}$):** NFW fits are restricted to radial bins outside $\max(2f_{\rm res}, 0.02\min(R_{\rm vir}, R_{\rm t}))$, and deviations from NFW extrapolation at smaller radii ($r \lesssim 0.02\,R_{\rm vir}$, e.g., Burkert-like cores) are noted as possible.[^raw]
- **Low-Mass Incompleteness:** Halo-finder completeness drops near the minimum particle threshold $N_{\rm p}^{\rm min}$, reaching $\sim 80\%$ at $N_{\rm particles} \sim 150$ and $\gtrsim 95\%$ at $N_{\rm particles} \sim 500$.[^raw]
- **Unbound Particle & Subhalo Truncation Approximations:** Unbound-particle removal for subhaloes uses the isolated NFW potential $\Phi_{\rm NFW}(r)$ without the host background potential (except for "partner" pairs with mass ratio $\ge 0.75$), and subhalo outer radii are truncated at $R_{\rm t}$ using $\sigma_{R_{\rm t}} = 1.5$.[^raw]

## Key Figures

- `fig1.eps` — Maximum circular velocity ratio $V_{\rm max}/V_{\rm vir}$ as a function of halo concentration $c_{\rm vir}$ for an NFW halo.[^raw]
- `fig2.eps`–`fig13.eps` — Additional figure files present in the raw directory (captions not included in the provided text excerpt).[^raw]

[^raw]: Bullock, J. S. (2001). "Profiles of dark haloes: evolution, scatter and environment." 2001MNRAS.321..559B.
