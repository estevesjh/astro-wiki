---
type: Source
title: "First results from the IllustrisTNG simulations: the stellar mass content of groups and clusters of galaxies"
description: "Introduces the TNG100 and TNG300 magneto-hydrodynamical simulations of IllustrisTNG and quantifies the stellar mass budget, radial profiles, and scaling relations of ~4000 galaxy groups and clusters at z <= 1."
tags: ["simulations", "galaxy-clusters", "intracluster-light"]
aliases: ["2018MNRAS.475..648P", "1707.03406"]
bibcode: "2018MNRAS.475..648P"
arxiv: "1707.03406"
doi: "10.48550/arXiv.1707.03406"
year: 2018
first_author: "Pillepich, Annalisa"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:06:01Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.475..648P"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.475..648P"
    title: "First results from the IllustrisTNG simulations: the stellar mass content of groups and clusters of galaxies"
    author: "human:pillepich"
    last_modified: "2018-01-01T00:00:00Z"
---

# Pillepich (2018): First results from the IllustrisTNG simulations: the stellar mass content of groups and clusters of galaxies

## Summary
This paper introduces the first two completed cosmological volumes of the [IllustrisTNG](../entities/illustristng.md) project—TNG100 ($L_{\rm box} = 110.7\,{\rm cMpc}$) and TNG300 ($L_{\rm box} = 302.6\,{\rm cMpc}$)—run with the moving-mesh magneto-hydrodynamics code [Arepo](../entities/arepo.md) and an updated galaxy formation model featuring kinetic black hole wind feedback, ideal magneto-hydrodynamics, and revised galactic winds.[^raw] Using a statistical sample of roughly 4000 massive galaxy groups and clusters spanning $10^{13} \leq M_{\rm 200c}/M_\odot \leq 10^{15}$ at $z \leq 1$, the authors provide a census of the total stellar mass budget across central galaxies, diffuse [Intracluster Light (ICL)](../concepts/intracluster-light.md), and satellite galaxies.[^raw]

The simulations demonstrate that the spatial distribution of stars in massive haloes is strongly shaped by hierarchical accretion and tidal stripping, with halo mass alone acting as a tight predictor of both integrated stellar mass and the average 3D stellar mass profile beyond the inner few kiloparsecs.[^raw] Because the brightness profile of central galaxies blends smoothly into the extended stellar envelope without a population-wide physical transition, the paper advocates defining central galaxy stellar mass within fixed physical apertures (such as 30 kpc or 100 kpc) rather than attempting an ambiguous physical decomposition between the central galaxy and the ICL.[^raw]

## Key Claims & Measurements
- The flagship TNG100-1 run models $1820^3$ gas cells and $1820^3$ dark matter particles in a $110.7\,{\rm cMpc}$ box with $m_{\rm baryon} = 1.4 \times 10^6\,M_\odot$, $m_{\rm DM} = 7.5 \times 10^6\,M_\odot$, and $\epsilon_{\rm DM,stars}^{z=0} = 0.74\,{\rm kpc}$, while TNG300-1 models $2500^3$ gas cells and $2500^3$ dark matter particles in a $302.6\,{\rm cMpc}$ box with $m_{\rm baryon} = 1.1 \times 10^7\,M_\odot$, $m_{\rm DM} = 5.9 \times 10^7\,M_\odot$, and $\epsilon_{\rm DM,stars}^{z=0} = 1.48\,{\rm kpc}$.[^raw]
- In the richest clusters ($M_{\rm 200c} \sim 10^{15}\,M_\odot$), half of the total stellar mass is bound to satellite galaxies and the other half resides in the central galaxy plus diffuse ICL; up to $90\%$ ($80\%$) of the total stellar mass lies beyond clustercentric radii of $30\,{\rm kpc}$ ($100\,{\rm kpc}$).[^raw]
- Haloes more massive than $\sim 5 \times 10^{14}\,M_\odot$ contain more stellar mass in satellite galaxies than in diffuse material (central galaxy + ICL), and more diffuse stellar mass outside $100\,{\rm kpc}$ than within $100\,{\rm kpc}$.[^raw]
- The 3D radial stellar mass density profiles of massive haloes exhibit power-law slopes as shallow as the dark matter profile, $-3.5 \lesssim \alpha_{\rm 3D} \lesssim -3$.[^raw]
- At $z = 0$, the 3D stellar mass within $30\,{\rm kpc}$ scales with halo mass as $\propto (M_{\rm 500c})^{0.49}$ with a scatter of $\sim 0.12\,{\rm dex}$, which is steeper than available observational constraints above $\sim 10^{11}\,M_\odot$ in stellar mass even though the abundance of lower-mass galaxies ($\lesssim 10^{11}\,M_\odot$) agrees with observed galaxy stellar mass functions.[^raw]
- The 3D stellar half-mass sizes of massive galaxies follow a tight power-law relation with halo mass, $r^{\rm stars}_{\rm 0.5} \propto (M_{\rm 200c})^{0.53}$, with an intrinsic scatter of $\sim 0.16\,{\rm dex}$.[^raw]
- Across $10^{12.5} \lesssim M_{\rm 200c}/M_\odot$ and $0 \leq z \leq 1$, the intrinsic scatter in stellar mass at fixed halo mass is $0.15 \pm 0.03\,{\rm dex}$; at $z = 0$, the scatter is smallest for total halo stellar mass ($\lesssim 0.1\,{\rm dex}$), followed by total diffuse stellar mass ($0.11\,{\rm dex}$), central/outskirt stellar mass ($\sim 0.13\,{\rm dex}$), and satellite stellar mass ($> 0.2\,{\rm dex}$).[^raw]
- Measuring stellar mass within a $30\,{\rm kpc}$ aperture captures $> 90\%$ of the stellar mass in $10^{12}\,M_\odot$ haloes, but different central mass definitions change the inferred galaxy abundance at $M_{\rm stars} = 10^{12}\,M_\odot$ by up to a factor of 10.[^raw]
- For haloes with $M_{\rm 200c} \gtrsim 10^{14}\,M_\odot$, $80\%$ of the total stellar mass (exceeding $90\%$ beyond $100\,{\rm kpc}$, and $60\%$ even within the innermost $10\,{\rm kpc}$) was accreted ex-situ via mergers and tidal stripping.[^raw]
- In central galaxies with $M_{\rm stars} \gtrsim 5 \times 10^{11}\,M_\odot$ ($M_{\rm 200c} \gtrsim 10^{14}\,M_\odot$), $90\%$ of the accreted stellar mass comes from progenitors of at least $3\text{--}5 \times 10^{10}\,M_\odot$, whereas beyond $100\,{\rm kpc}$ in the ICL, $90\%$ of the accreted mass originates from galaxies of at least $5\text{--}8 \times 10^9\,M_\odot$.[^raw]

## Key Equations & Formalism
- **Adopted [Planck](../entities/planck.md) $\Lambda$CDM cosmology:**
  $$\Omega_{\rm m} = \Omega_{\rm dm} + \Omega_{\rm b} = 0.3089, \quad \Omega_{\rm b} = 0.0486, \quad \Omega_\Lambda = 0.6911, \quad h = 0.6774, \quad \sigma_8 = 0.8159, \quad n_s = 0.9667$$
  where $H_0 = 100\,h\,{\rm km\,s^{-1}\,Mpc^{-1}}$ sets the Hubble expansion rate at $z=0$.[^raw]
- **Central stellar mass–halo mass scaling ($z = 0$):**
  $$M_{\rm stars}(< 30\,{\rm kpc}) \propto (M_{\rm 500c})^{0.49}$$
  with $\sim 0.12\,{\rm dex}$ intrinsic scatter, illustrating that halo mass predicts central stellar mass (and vice versa to $\sim 0.2\,{\rm dex}$ precision).[^raw]
- **Stellar half-mass radius–halo mass scaling ($z = 0$):**
  $$r^{\rm stars}_{\rm 0.5} \propto (M_{\rm 200c})^{0.53}$$
  with $\sim 0.16\,{\rm dex}$ scatter.[^raw]
- **Outer stellar mass density profile slope:**
  $$\rho_{\rm stars}(r) \propto r^{\alpha_{\rm 3D}}, \quad -3.5 \lesssim \alpha_{\rm 3D} \lesssim -3$$
  where the outer diffuse stellar envelope approaches the radial slope of the dark matter halo.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $L_{\rm box}$ | Simulation box side length | $\mathrm{cMpc}$ |
| $N_{\rm GAS}$ | Initial number of gas cells | dimensionless |
| $N_{\rm DM}$ | Number of dark matter particles | dimensionless |
| $m_{\rm baryon}$ | Target baryonic cell / initial stellar particle mass | $10^6\,M_\odot$ |
| $m_{\rm DM}$ | Dark matter particle mass | $10^6\,M_\odot$ |
| $\epsilon_{\rm DM,stars}^{z=0}$ | Plummer-equivalent collisionless gravitational softening at $z=0$ | $\mathrm{kpc}$ |
| $\epsilon_{\rm gas,min}$ | Minimum comoving adaptive gas gravitational softening | $\mathrm{ckpc}$ |
| $M_{\rm 200c}$ | Total halo mass within $R_{\rm 200c}$ (mean density $200\rho_{\rm crit}$) | $M_\odot$ |
| $M_{\rm 500c}$ | Total halo mass within $R_{\rm 500c}$ (mean density $500\rho_{\rm crit}$) | $M_\odot$ |
| $r^{\rm stars}_{\rm 0.5}$ | 3D stellar half-mass radius | $\mathrm{kpc}$ |
| $\alpha_{\rm 3D}$ | Power-law slope of the 3D radial stellar mass density profile | dimensionless |
| $\Omega_{\rm m}, \Omega_{\rm b}, \Omega_\Lambda$ | Matter, baryon, and dark energy density parameters | dimensionless |

## Data, Mocks & Tools Used
- [IllustrisTNG](../entities/illustristng.md) — Primary cosmological magneto-hydrodynamical simulation suite analyzed (TNG100-1/2/3 and TNG300-1/2/3).[^raw]
- [Arepo](../entities/arepo.md) — Moving-mesh Voronoi finite-volume magneto-hydrodynamics and TreePM gravity solver used to run IllustrisTNG.[^raw]
- [Planck](../entities/planck.md) — Source of the adopted $\Lambda$CDM cosmological parameters (Planck 2015 XIII).[^raw]

## Entities Mentioned
- [IllustrisTNG](../entities/illustristng.md) — Primary simulation suite (TNG50, TNG100, TNG300) introduced and analyzed in this paper.
- [Illustris](../entities/illustris.md) — Predecessor simulation suite upon whose infrastructure and resolution TNG100 builds.
- [EAGLE simulations](../entities/eagle.md) — Comparison cosmological hydrodynamical simulation suite (including Hydrangea and C-EAGLE cluster zoom-ins).
- [SDSS](../entities/sdss.md) — Observational survey referenced for stacked ICL measurements and galaxy color bimodality comparisons.
- [HST](../entities/hst.md) — Space telescope referenced for intermediate-redshift Frontier Fields and CLASH ICL observations.
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Wide-field imaging survey referenced for massive galaxy light profiles out to $100\,{\rm kpc}$.
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Referenced via the 2dF Fornax cluster survey for dwarf galaxy populations in clusters.
- [Planck](../entities/planck.md) — CMB collaboration providing the baseline $\Lambda$CDM cosmological parameters.

## Concepts Covered
- [Intracluster Light (ICL)](../concepts/intracluster-light.md) — Diffuse stellar component surrounding central galaxies, formed via tidal stripping and mergers, dominating the diffuse mass beyond $100\,{\rm kpc}$ in $M_{\rm 200c} \gtrsim 5 \times 10^{14}\,M_\odot$ haloes.
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Central galaxies in massive haloes whose stellar masses, sizes, ex-situ assembly fractions, and aperture definitions are quantified.
- [Galaxy Stellar Mass Function](../concepts/stellar-mass-function.md) — High-mass end sensitivity to 3D spherical aperture definitions (factor of 10 abundance difference at $10^{12}\,M_\odot$) and comparison to observations below $\sim 10^{11}\,M_\odot$.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Kinetic AGN wind feedback and supernova-driven galactic winds regulating star formation and stellar mass assembly in massive haloes.
- [Environmental and Satellite Galaxy Quenching](../concepts/galaxy-quenching.md) — Quenching of central and accreted satellite galaxies across the halo mass spectrum.
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Environmental interaction between cluster galaxies and the intra-cluster medium discussed as a key cluster evolution mechanism.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Steeply falling abundance of $10^{14}\text{--}10^{15}\,M_\odot$ dark matter haloes motivating the large $302.6\,{\rm cMpc}$ TNG300 volume.

## Limitations & Caveats
- Numerical resolution affects stellar mass predictions: TNG300 has 8 times coarser mass resolution and 2 times coarser spatial softening than TNG100, requiring resolution rescaling factors (up to $\lesssim 1.4$) to match TNG100 results.[^raw]
- The $z=0$ TNG relation between central stellar mass ($< 30\,{\rm kpc}$) and halo mass is steeper than some observational/abundance-matching inferences above $M_{\rm stars} \sim 10^{11}\,M_\odot$, leaving open whether this reflects a model limitation or observational stellar mass measurement systematics.[^raw]
- No population-wide physical transition is found in 3D stellar mass density profiles between the central galaxy and the ICL, making any separation between central and ICL components dependent on an arbitrary spatial aperture.[^raw]
- The TNG galaxy formation physics model was not directly calibrated in the $M_{\rm 200c} \gtrsim 10^{14}\,M_\odot$ cluster regime prior to running TNG300.[^raw]

## Key Figures
- `fig_budget_01.pdf`, `fig_budget_02.pdf`, `fig_budget_11.pdf`, `fig_budget_12.pdf`, `fig_budget_13.pdf`, `fig_budget_14.pdf`, `fig_budget_21.pdf`, `fig_budget_22.pdf`, `fig_budget_23.pdf`, `fig_budget_24.pdf` — Stellar mass budget scaling relations, fractional contributions of central, ICL, and satellite components, and halo-to-halo scatter across group and cluster masses.[^raw]
- `fig_fits_11.pdf`, `fig_fits_12.pdf`, `fig_fits_21.pdf` — Analytic fits to the 3D enclosed stellar mass profiles and density profiles as a function of halo mass or aperture stellar mass.[^raw]
- `fig_gsmf_1.pdf`, `fig_gsmf_2.pdf` — Galaxy stellar mass functions in TNG100 and TNG300 across redshift and for different 3D spherical aperture definitions.[^raw]

[^raw]: Pillepich, Annalisa (2018). "First results from the IllustrisTNG simulations: the stellar mass content of groups and clusters of galaxies." 2018MNRAS.475..648P.
