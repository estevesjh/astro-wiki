---
type: Source
title: "Evolution and clustering of rich clusters"
description: "Derives self-similar scaling laws for the redshift evolution of rich galaxy cluster catalogues, X-ray and optical properties, gravitational lensing, and spatial clustering bias under scale-free hierarchical gravitational instability."
tags: ["cluster-cosmology", "hierarchical-clustering", "cluster-evolution"]
aliases: ["1986MNRAS.222..323K"]
bibcode: "1986MNRAS.222..323K"
arxiv: ""
doi: ""
year: 1986
first_author: "Unknown"
journal: "MNRAS"
data_tier: "full-md"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:48:38Z }
resource: "https://ui.adsabs.harvard.edu/abs/1986MNRAS.222..323K"
sources:
  - id: "raw"
    resource: "../../raw/1986MNRAS.222..323K"
    title: "Evolution and clustering of rich clusters"
    author: "human:unknown"
    last_modified: "1986-01-01T00:00:00Z"
---

# Unknown (1986): Evolution and clustering of rich clusters

## Summary
This paper develops an analytic formalism to predict the redshift evolution and spatial clustering of rich galaxy clusters in hierarchical structure-formation theories, such as cold dark matter, where the initial density perturbation spectrum around cluster mass scales is approximated by a scale-free power law in a critical-density ($\Omega = 1$) Universe.[^raw] By combining collisionless dark-matter dynamics with adiabatic, shock-heated gas infall (assuming $t_{\mathrm{cool}} \gg t_{\mathrm{dynamical}}$), the model establishes temporal self-similarity for the density contrast and peculiar velocity fields, yielding simple scaling relations for cluster observables at $z \ge 0$ without requiring full three-dimensional hydrodynamical simulations.[^raw]

To connect these scaling laws to observations, the paper formulates evolution predictions in terms of cluster catalogue distribution functions $n(X_1, X_2, \dots, X_N)$ using scale-free selection parameters (such as virial velocity dispersion or mass within a fixed density contrast) rather than fixed physical apertures like the Abell radius.[^raw] It predicts that X-ray selected clusters should exhibit strong positive density evolution with a roughly constant characteristic luminosity $L^*$, whereas Abell-like optically selected clusters should maintain a roughly constant comoving number density, with smaller core radii and enhanced gravitational lensing power at higher redshift.[^raw] Furthermore, long-wavelength density perturbations modulate the rapid evolution of the cluster mass scale, enhancing the cluster correlation function $\xi_{\mathrm{c}}$ relative to the underlying matter density correlation function $\xi_{\varrho}$.[^raw]

## Key Claims & Measurements
- **Present-epoch rich cluster properties:** Coma has a virial mass $\simeq 10^{15}\,M_{\odot}$ within $R_{\mathrm{A}} = 1.5 h^{-1}\,\mathrm{Mpc}$, central velocity dispersion $\sigma_0 \simeq 1000\,\mathrm{km\,s^{-1}}$, $M/L \simeq 400 h$, and mean interior density $\sim 300\,\varrho_{\mathrm{crit}}$; typical Abell richness $R = 1$ ($50 \le N_{\mathrm{A}} \le 79$) clusters have $\sigma_0 \simeq 700\,\mathrm{km\,s^{-1}}$, mass $\simeq 5 \times 10^{14}\,M_{\odot}$, mean interior density $\sim 150\,\varrho_{\mathrm{crit}}$, and space number density $N \simeq 5 \times 10^{-6}\,(h^{-1}\,\mathrm{Mpc})^{-3}$ (contributing $\sim 1$ per cent of closure density).[^raw]
- **Optical and X-ray mass/temperature functions:** Adjusting Abell richness counts to a fixed density-contrast mass $M_{\Delta}$ yields $N(M_{\Delta}) \propto M_{\Delta}^{-1.8}$ and $N(T) \propto T^{-2.7}$ (for $M_{\Delta} \propto T^{3/2}$), in good agreement with X-ray estimates combining $N \propto L_{\mathrm{X}}^{-1.15}$ and $L_{\mathrm{X}} \propto T^{2.3 \pm 0.2}$ to give $N \propto T^{-2.7 \pm 0.3}$.[^raw]
- **Intracluster gas fraction:** Diffuse X-ray-emitting gas constitutes a fraction $\sim 0.1 h^{-3/2}$ of the mass in cluster core regions, requiring dark matter to bind the core.[^raw]
- **Recent cluster formation:** Spherical collapse ($\Omega = 1$) virializes at $\approx 170\,\bar{\varrho}$ ($\simeq 80\,\varrho_{\mathrm{crit}}$ as $\Omega \to 0$), and $N$-body hierarchies show quasi-equilibrium inside a density contrast of $\sim 200$ and infall outside, indicating that rich clusters are forming and rapidly accreting mass at the present epoch.[^raw]
- **Catalogue evolution predictions:** X-ray selected clusters should display strong positive density evolution with roughly constant $L^*$, optically selected Abell-like clusters should have roughly constant comoving number density, and cluster core radii should be much smaller in the past while gravitational lensing power is enhanced.[^raw]
- **Cluster clustering enhancement:** Combining the observed clustering lengths of galaxies and rich clusters with the steepness of the cluster mass function and the $\xi_{\mathrm{c}} / \xi_{\varrho}$ modulation formula requires an initial fluctuation spectral index $n \simeq -1.5$ (consistent with the effective slope $n_{\mathrm{eff}} \simeq -1.5$ for isothermal CDM or $n_{\mathrm{eff}} \simeq -1$ for adiabatic CDM on cluster scales).[^raw]
- **X-ray vs. optical clustering:** X-ray selected clusters are predicted to be less strongly clustered than optically selected clusters, subject to uncertainty in the slope of the X-ray luminosity function.[^raw]

## Key Equations & Formalism
- **Cluster-galaxy cross-correlation profile** (Seldner & Peebles 1977 fit):
  $$\xi_{\mathrm{cg}} = a r^{-1.7} + b r^{-2.5}$$
  with $a = 130$ and $b = 70$ (for $h = 1$), giving an effective logarithmic slope of $\approx 2$ around $R_{\mathrm{A}}$.[^raw]
- **Non-linear mass scale evolution** for a scale-free power spectrum of spectral index $n$ in an $\Omega = 1$ Universe:
  $$M_{\mathrm{NL}} \propto (1+z)^{-6/(n+3)}$$
  where $-3 < n < 1$ ensures hierarchical clustering and convergent binding energy from small scales.[^raw]
- **Temporal self-similarity of the density contrast field:**
  $$S[\Delta_1(\mathbf{r})] = S[\Delta_2(\alpha \mathbf{r})], \qquad \alpha = \left(\frac{t_2}{t_1}\right)^{4/(3n+9)}$$
  for any dimensionless statistic $S[\Delta]$ evaluated at epochs $t_1$ and $t_2$, with comoving distances scaling as $r \to r(1+z)^{-2/(n+3)}$.[^raw]
- **Peculiar velocity scaling** required by the continuity equation:
  $$\mathbf{v}(\mathbf{r}) \to \beta \mathbf{v}(\alpha \mathbf{r}), \qquad \beta = \left(\frac{t_2}{t_1}\right)^{(n-1)/(3n+9)}$$
  corresponding to $v \to v(1+z)^{(n-1)/(2n+6)}$ for cluster velocity dispersions $\sigma_0$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $h$ | Dimensionless Hubble constant | $H_0 / (100\,\mathrm{km\,s^{-1}\,Mpc^{-1}})$ |
| $N_{\mathrm{A}}$ | Abell galaxy count within $R_{\mathrm{A}}$ | dimensionless |
| $R_{\mathrm{A}}$ | Abell radius | $1.5 h^{-1}\,\mathrm{Mpc}$ |
| $\sigma_0$ | Central cluster velocity dispersion | $\mathrm{km\,s^{-1}}$ |
| $\varrho_{\mathrm{crit}}$ | Critical closure density | $3H^2 / (8\pi G)$ |
| $M_{\Delta}$ | Cluster mass within fixed density contrast | $M_{\odot}$ |
| $L_{\mathrm{X}}$ | Total cluster X-ray luminosity | $\mathrm{erg\,s^{-1}}$ |
| $T$ | Cluster virial / gas temperature | $\mathrm{K}$ or $\mathrm{keV}$ |
| $n$ | Primordial fluctuation spectral index | dimensionless ($-3 < n < 1$) |
| $M_{\mathrm{NL}}$ | Non-linear clustering mass scale | $M_{\odot}$ |
| $\Delta(\mathbf{r}, t)$ | Fractional density contrast | $(\varrho - \bar{\varrho}) / \bar{\varrho}$ |
| $\xi_{\mathrm{c}}, \xi_{\varrho}$ | Cluster and matter correlation functions | dimensionless |

## Data, Mocks & Tools Used
- **Abell Cluster Catalogue** (`entities/abell-catalogue`, candidate) — Optical richness counts, number density, and luminosity function estimates.[^raw]
- **Einstein Observatory** (`entities/einstein-observatory`, candidate) — X-ray cluster core radii, gas fractions, and $L_{\mathrm{X}}$–$T$ relations.[^raw]
- **$N$-body Simulations (Efstathiou et al. 1985)** (`entities/efstathiou-1985-nbody`, candidate) — Used to inspect hierarchical sub-structure erasure and the virialized vs. infall boundary at density contrast $\sim 200$.[^raw]

## Entities Mentioned
- **Abell Cluster Catalogue** (`entities/abell-catalogue`, candidate) — Primary statistical sample of optically selected rich clusters.[^raw]
- **Coma Cluster** (`entities/coma-cluster`, candidate) — Benchmark $R=2$ cluster for virial mass, $\sigma_0$, and $M/L$ estimates.[^raw]
- **Einstein Observatory** (`entities/einstein-observatory`, candidate) — Source of X-ray cluster observations and $L_{\mathrm{X}}$–$T$ scaling.[^raw]
- **$N$-body Simulations (Efstathiou et al. 1985)** (`entities/efstathiou-1985-nbody`, candidate) — Collisionless hierarchical clustering simulations.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Testing hierarchical structure formation and $\Omega = 1$ via cluster evolution and clustering.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Abell richness $N_{\mathrm{A}}$ and density-contrast mass proxy $M_{\Delta}$.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Steep cluster mass and temperature functions $N(M_{\Delta}) \propto M_{\Delta}^{-1.8}$ and $N(T) \propto T^{-2.7}$.[^raw]
- [Halo Model](../concepts/halo-model.md) — Spherical collapse, virialized interior ($\sim 200\,\bar{\varrho}$), and outer infall regime.[^raw]
- [Galaxy Bias](../concepts/galaxy-bias.md) — Spatial modulation of cluster formation enhancing $\xi_{\mathrm{c}} / \xi_{\varrho}$.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Mapping fixed-aperture $N_{\mathrm{A}}$ to fixed-overdensity mass $M_{\Delta}$.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Foreground/background contamination in Abell richness counts.[^raw]

## Limitations & Caveats
- **Scale-free and $\Omega = 1$ idealization:** The model assumes closure density ($\Omega = 1$) and a pure power-law initial spectrum with $-3 < n < 1$; realistic spectra such as CDM curve broadly around the horizon scale at $z_{\mathrm{eq}}$, limiting the approximation to a narrow range of cluster masses.[^raw]
- **Adiabatic gas assumption:** Neglecting radiative cooling and dissipation breaks down in dense inner cluster cores where $t_{\mathrm{cool}} \lesssim t_{\mathrm{Hubble}}$ and cooling flows develop.[^raw]
- **Fixed-aperture selection bias:** Selection criteria tied to a fixed physical scale (such as $R_{\mathrm{A}} = 1.5 h^{-1}\,\mathrm{Mpc}$) obscure the underlying self-similar scaling.[^raw]
- **Observational uncertainties:** Optical core radii from galaxy counts are discrepant across studies, Abell richness counts suffer from foreground/background contamination uncertainties, and the predicted X-ray cluster clustering strength is sensitive to the uncertain slope of the X-ray luminosity function.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Unknown (1986). "Evolution and clustering of rich clusters." 1986MNRAS.222..323K.
