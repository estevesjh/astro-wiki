---
type: Source
title: "An Analytic Model of the Physical Properties of Galaxy Clusters"
description: "Derives a self-consistent analytic model for cluster gas density, temperature, pressure, and total mass based on a polytropic equation of state in hydrostatic equilibrium with a generalized NFW potential, including a core taper for cool-core clusters."
tags: ["galaxy-clusters", "x-ray-observations", "sunyaev-zeldovich-effect", "hydrostatic-equilibrium"]
aliases: ["2010ApJ...720.1038B", "0911.2827"]
bibcode: "2010ApJ...720.1038B"
arxiv: "0911.2827"
doi: "10.48550/arXiv.0911.2827"
year: 2010
first_author: "Bulbul, G. Esra"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:53:36Z }
resource: "https://ui.adsabs.harvard.edu/abs/2010ApJ...720.1038B"
sources:
  - id: "raw"
    resource: "../../raw/2010ApJ...720.1038B"
    title: "An Analytic Model of the Physical Properties of Galaxy Clusters"
    author: "human:bulbul"
    last_modified: "2010-01-01T00:00:00Z"
---

# Bulbul (2010): An Analytic Model of the Physical Properties of Galaxy Clusters

## Summary
Bulbul et al. (2010) introduce a self-consistent analytic model for the diffuse hot intergalactic medium in galaxy clusters, valid from the cluster core to the virial radius and applicable simultaneously to X-ray and Sunyaev-Zel'dovich Effect (SZE) observations.[^raw] Starting from a generalized Navarro-Frenk-White (NFW) total mass density profile with a variable asymptotic outer slope $\beta + 1$, the authors combine spherical hydrostatic equilibrium with a polytropic equation of state to derive closed-form radial profiles for the gravitational potential, electron number density, gas temperature, and electron pressure.[^raw] For non-cool-core (polytropic) clusters, the full thermodynamic and mass structure is governed by 5 global parameters ($n_{e0}$, $T_0$, $r_s$, $\beta$, $n$), with a single characteristic scale radius $r_s$ shared across all profiles.[^raw]

To describe cool-core clusters exhibiting a central temperature drop and density cusp, the model multiplies the polytropic temperature profile by a 3-parameter phenomenological core taper function $\tau_{\rm cool}(r)$ while keeping the electron pressure profile unchanged, yielding an analytic cool-core gas density and a modified hydrostatic total mass profile whose core modification vanishes at large radii.[^raw] The model is validated using deep Chandra ACIS-I imaging and spatially resolved spectroscopy (0.7–7.0 keV) of two non-cool-core clusters (MS 1137.5+6625 and CL J1226.9+3332) and two cool-core clusters (Abell 2204 and Abell 1835), demonstrating good fits across all four systems and resolving a previous total-mass discrepancy in Abell 1835 once Chandra CALDB 4.1.1 temperature calibration is accounted for.[^raw]

## Key Claims & Measurements
- **Model Parameterization:** The full model uses 8 free parameters: 5 global parameters ($n_{e0}$, $T_0$, $r_s$, $\beta$, $n$) that suffice for non-cool-core polytropic clusters, plus 3 core-taper parameters ($r_{\rm cool}$, $\alpha$, $\gamma$) for cool-core clusters; the electron pressure profile alone depends on 4 parameters ($P_{e0}$, $r_s$, $\beta$, $n$).[^raw]
- **Continuity at $\beta = 2$:** Both the total enclosed mass $M(r)$ and gravitational potential $\phi(r)$ (and hence $T_{\rm poly}(r)$, $n_{e,{\rm poly}}(r)$, and $P_e(r)$) are continuous at $\beta = 2$ via L'Hôpital's rule, reducing to the standard NFW potential $\phi(r) = \phi_0 \ln(1+r/r_s)/(r/r_s)$.[^raw]
- **Polytropic Cluster Fits ($\beta = 2.0$ fixed):** For MS 1137.5+6625 ($z = 0.784$), the best fit yields $n_{e0} = 2.17^{+0.07}_{-0.19} \times 10^{-2}\ {\rm cm}^{-3}$, $r_s = 23.84^{+10.88}_{-2.19}\ {\rm arcsec}$, $n = 4.83^{+1.30}_{-0.27}$, $T_0 = 7.84^{+1.08}_{-1.26}\ {\rm keV}$, $\chi^2 = 14.4$ for 26 d.o.f. ($P = 96.7\%$), and $M_{\rm tot}(r_{500}) = 2.56^{+0.82}_{-0.59} \times 10^{14}\ M_\odot$ at $r_{500} = 98.5^{+9.6}_{-8.2}\ {\rm arcsec}$.[^raw] For CL J1226.9+3332 ($z = 0.888$), the fit yields $n_{e0} = 3.99^{+0.23}_{-0.23} \times 10^{-2}\ {\rm cm}^{-3}$, $r_s = 22.65^{+5.06}_{-2.79}\ {\rm arcsec}$, $n = 4.54^{+0.54}_{-0.31}$, $T_0 = 13.32^{+2.28}_{-2.98}\ {\rm keV}$, $\chi^2 = 14.6$ for 29 d.o.f. ($P = 98.8\%$), and $M_{\rm tot}(r_{500}) = 4.25^{+1.22}_{-1.14} \times 10^{14}\ M_\odot$ at $r_{500} = 104.6^{+9.1}_{-10.4}\ {\rm arcsec}$.[^raw]
- **Cool-Core Cluster Fits ($\gamma = 2.0$):** For Abell 2204 ($z = 0.152$), the fit yields $n_{e0} = 4.42^{+0.37}_{-0.24} \times 10^{-2}\ {\rm cm}^{-3}$, $r_s = 21.73^{+1.50}_{-2.01}\ {\rm arcsec}$, $n = 6.44^{+1.02}_{-0.51}$, $\beta = 1.39^{+0.04}_{-0.06}$, $T_0 = 14.28^{+0.75}_{-0.78}\ {\rm keV}$, $r_{\rm cool} = 19.42^{+0.60}_{-0.73}\ {\rm arcsec}$, $\alpha = 0.16^{+0.01}_{-0.01}$, $\chi^2 = 115.5$ for 145 d.o.f. ($P = 96.6\%$), and $M_{\rm tot}(r_{500}) = 6.47^{+0.47}_{-0.44} \times 10^{14}\ M_\odot$ at $r_{500} = 479.8^{+11.4}_{-11.2}\ {\rm arcsec}$.[^raw] For Abell 1835 ($z = 0.252$), the fit yields $n_{e0} = 2.57^{+0.29}_{-0.07} \times 10^{-2}\ {\rm cm}^{-3}$, $r_s = 40.32^{+3.29}_{-6.48}\ {\rm arcsec}$, $n = 3.98^{+0.73}_{-0.41}$, $\beta = 1.94^{+0.15}_{-0.22}$, $T_0 = 18.26^{+0.42}_{-1.61}\ {\rm keV}$, $r_{\rm cool} = 22.65^{+0.28}_{-1.17}\ {\rm arcsec}$, $\alpha = 0.18^{+0.02}_{-0.01}$, $\chi^2 = 99.3$ for 93 d.o.f. ($P = 30.8\%$), and $M_{\rm tot}(r_{500}) = 6.47^{+0.64}_{-0.79} \times 10^{14}\ M_\odot$ at $r_{500} = 309.7^{+9.8}_{-13.1}\ {\rm arcsec}$.[^raw]
- **Comparison on Abell 1835 & CALDB Calibration:** At fixed $r_{2500} = 169.0\ {\rm arcsec}$ and $r_{500} = 363.0\ {\rm arcsec}$, the polytropic model gives $M_{2500,{\rm gas}} = 5.79^{+0.35}_{-0.46} \times 10^{13}\ M_\odot$ and $M_{500,{\rm gas}} = 14.31^{+0.71}_{-0.82} \times 10^{13}\ M_\odot$, consistent at $1\sigma$ with Mroczkowski et al. (2009).[^raw] Revising Mroczkowski et al. (2009) from CALDB 3.4 to CALDB 4.1.1 lowers peak X-ray temperatures by $\sim 2\ {\rm keV}$ and reduces their total masses by $17\%$ (to $\sim 4.40 \times 10^{14}\ M_\odot$ at $r_{2500}$ and $\sim 8.86 \times 10^{14}\ M_\odot$ at $r_{500}$), bringing them within $1\sigma$ of this work's $M_{2500,{\rm tot}} = 4.13^{+0.31}_{-0.32} \times 10^{14}\ M_\odot$ and $M_{500,{\rm tot}} = 7.37^{+0.82}_{-0.83} \times 10^{14}\ M_\odot$.[^raw]
- **Chandra Systematic Uncertainties:** The analysis incorporates a $5\%$ uncertainty on the blank-sky background count rate, $1\%$ uncertainty on photon count rates from spatial variations of $A_{\rm eff}$ ($3\%$ absolute calibration), and $5\%$ uncertainty on temperature measurements from energy calibration of $A_{\rm eff}$.[^raw]

## Key Equations & Formalism
- **Generalized NFW Total Mass Density:**
  $$\rho_{\rm tot}(r) = \frac{\rho_i}{(r/r_s)(1 + r/r_s)^\beta}$$
  where $\rho_i$ is the density normalization, $r_s$ is the scale radius, and $\beta + 1$ is the asymptotic density slope at large radii.[^raw]
- **Gravitational Potential ($\phi(\infty) = 0$):**
  $$\phi(r) = \phi_0 \left(\frac{1}{(\beta - 2)} \frac{(1 + r/r_s)^{\beta - 2} - 1}{(r/r_s)(1 + r/r_s)^{\beta - 2}}\right), \qquad \phi_0 = -\frac{4\pi G \rho_i r_s^2}{\beta - 1}$$
  which reduces to $\phi(r) = \phi_0 \ln(1 + r/r_s)/(r/r_s)$ at $\beta = 2$.[^raw]
- **Polytropic Temperature, Electron Density, and Pressure Profiles:**
  $$T_{\rm poly}(r) = T_0 \left(\frac{1}{(\beta - 2)} \frac{(1 + r/r_s)^{\beta - 2} - 1}{(r/r_s)(1 + r/r_s)^{\beta - 2}}\right), \qquad T_0 = \frac{4\pi G \mu m_p}{k(n + 1)} \frac{r_s^2 \rho_i}{\beta - 1}$$
  $$n_{e,{\rm poly}}(r) = n_{e0} \left(\frac{T_{\rm poly}(r)}{T_0}\right)^n, \qquad P_e(r) = P_{e0} \left(\frac{T_{\rm poly}(r)}{T_0}\right)^{n+1}$$
  where $n > 0$ is the polytropic index ($n \to \infty$ is the isothermal limit), $\mu$ is the mean molecular weight, $m_p$ is the proton mass, and $n_{e0}$, $T_0$, $P_{e0}$ are central values at $r = 0$.[^raw]
- **Cool-Core Taper and Modified Profiles:**
  $$\tau_{\rm cool}(r) = \frac{\alpha + (r/r_{\rm cool})^\gamma}{1 + (r/r_{\rm cool})^\gamma}, \qquad T(r) = T_{\rm poly}(r)\,\tau_{\rm cool}(r), \qquad n_e(r) = n_{e,{\rm poly}}(r)\,\tau_{\rm cool}^{-1}(r)$$
  where $0 < \alpha < 1$ measures central cooling depth, $r_{\rm cool}$ is the cooling radius, and $\gamma$ controls the transition steepness; hydrostatic equilibrium then multiplies the polytropic enclosed mass $M(r)$ by $\tau_{\rm cool}(r)$.[^raw]
- **X-ray Surface Brightness:**
  $$S_x = \frac{1}{4\pi (1 + z)^3} \int n_e^2 \Lambda_{ee}(T)\,dl$$
  where $\Lambda_{ee}(T)$ is the APEC plasma emissivity in detector units and $l$ is the line-of-sight distance.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\rho_{\rm tot}(r)$ | Total cluster mass density profile | ${\rm M_\odot\,kpc^{-3}}$ (or cgs) |
| $\rho_i$ | Normalization constant of total mass density | ${\rm M_\odot\,kpc^{-3}}$ (or cgs) |
| $r_s$ | Characteristic scale radius | ${\rm arcsec}$ (or ${\rm kpc}$) |
| $\beta$ | Outer slope parameter (asymptotic density slope $\beta + 1$) | dimensionless |
| $\phi(r)$ | Gravitational potential with boundary condition $\phi(\infty) = 0$ | ${\rm erg\,g^{-1}}$ |
| $n$ | Polytropic equation-of-state index ($n \to \infty$ isothermal) | dimensionless |
| $n_{e0}$ | Central electron number density at $r = 0$ | $10^{-2}\ {\rm cm}^{-3}$ |
| $T_0$ | Central polytropic gas temperature normalization at $r = 0$ | ${\rm keV}$ |
| $P_{e0}$ | Central electron gas pressure at $r = 0$ | ${\rm keV\,cm^{-3}}$ |
| $\tau_{\rm cool}(r)$ | Phenomenological cool-core taper function | dimensionless |
| $\alpha$ | Core cooling amplitude parameter ($0 < \alpha < 1$) | dimensionless |
| $r_{\rm cool}$ | Characteristic cooling radius | ${\rm arcsec}$ |
| $\gamma$ | Slope parameter of the cool-core taper | dimensionless |
| $S_x$ | X-ray surface brightness | ${\rm counts\,cm^{-2}\,arcmin^{-2}\,s^{-1}}$ |

## Data, Mocks & Tools Used
- [Chandra X-ray Observatory](../entities/chandra.md) — ACIS-I X-ray imaging and spectroscopy (0.7–7.0 keV) for Abell 2204 (Obs. ID 7940), Abell 1835 (Obs. ID 6880), MS 1137.5+6625 (Obs. ID 536), and CL J1226.9+3332 (Obs. IDs 5014, 3180).[^raw]
- [CIAO](../entities/ciao.md) — CIAO 4.1 with CALDB 4.1.1 for afterglow, bad-pixel, CTI corrections, and flare filtering of Level 1 event files.[^raw]
- [XSPEC](../entities/xspec.md) — APEC optically thin plasma emission model used to fit extracted annular X-ray spectra and compute $\Lambda_{ee}(T)$.[^raw]

## Entities Mentioned
- [Chandra X-ray Observatory](../entities/chandra.md) — Primary X-ray observatory providing ACIS-I cluster observations and CALDB 4.1.1 calibration.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Referenced for cross-instrument cluster temperature agreement with EPIC under CALDB 4.1.1.[^raw]
- [CIAO](../entities/ciao.md) — Chandra Interactive Analysis of Observations software (v4.1) used for data reduction.[^raw]
- [XSPEC](../entities/xspec.md) — X-ray spectral fitting package hosting the APEC plasma emission model.[^raw]

## Concepts Covered
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Generalized to include a variable asymptotic outer density slope $\beta + 1$.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Assumes spherical hydrostatic equilibrium to link gas thermodynamics to total enclosed mass $M(r)$.[^raw]
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Analytic 4-parameter electron pressure profile $P_e(r)$ directly applicable to SZE data.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Simultaneous applicability to X-ray and SZE cluster mass and scaling-relation measurements.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivates accurate cluster mass measurements for gas mass fractions, growth of structure, and $H_0$.[^raw]

## Limitations & Caveats
- The model assumes spherical symmetry and hydrostatic equilibrium throughout the cluster volume.[^raw]
- For non-cool-core clusters (MS 1137.5+6625 and CL J1226.9+3332), the polytropic index $n$ and outer slope $\beta$ cannot both be constrained simultaneously from the available X-ray data, requiring $\beta = 2.0$ to be fixed.[^raw]
- In the cool-core extension, the electron pressure profile is assumed to remain identical to the polytropic case, which requires multiplying the hydrostatic total mass $M(r)$ by $\tau_{\rm cool}(r)$ at small radii.[^raw]
- All Chandra analyses assume a fixed flat $\Lambda$CDM cosmology ($h = 0.73$, $\Omega_M = 0.27$, $\Omega_\Lambda = 0.73$).[^raw]

## Key Figures
- `f1.eps` — Normalized gravitational potential $\phi(r)/\phi_0$ (and $T_{\rm poly}(r)/T_0$) for $1.0 \leq \beta \leq 3.0$.[^raw]
- `f2a.eps` — Normalized temperature profiles with ($\alpha = 0.3$, $r_{\rm cool} = r_s$, $\gamma = 2.0$) and without the core taper function for varying $\beta$.[^raw]
- `f2b.eps` — Normalized gas density profiles with and without the core taper function for varying $\beta$.[^raw]
- `f3a.eps` — X-ray surface brightness profile and best-fit cool-core model for Abell 2204 (0–540 arcsec).[^raw]
- `f3b.eps` — X-ray temperature profile and best-fit cool-core model for Abell 2204 (0–540 arcsec).[^raw]
- `f4a.eps` — X-ray surface brightness profile and best-fit cool-core model for Abell 1835 (0–360 arcsec).[^raw]
- `f4b.eps` — X-ray temperature profile and best-fit cool-core model for Abell 1835 (0–360 arcsec).[^raw]
- `f5a.eps` — X-ray surface brightness profile and best-fit polytropic model for MS 1137.5+6625 (0–90 arcsec).[^raw]
- `f5b.eps` — X-ray temperature profile and best-fit polytropic model for MS 1137.5+6625 (0–90 arcsec).[^raw]
- `f6a.eps` — X-ray surface brightness profile and best-fit polytropic model for CL J1226.9+3332 (0–120 arcsec).[^raw]
- `f6b.eps` — X-ray temperature profile and best-fit polytropic model for CL J1226.9+3332 (0–120 arcsec).[^raw]

[^raw]: Bulbul, G. Esra (2010). "An Analytic Model of the Physical Properties of Galaxy Clusters." 2010ApJ...720.1038B.
