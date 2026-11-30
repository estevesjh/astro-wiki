---
type: Source
title: "The Effect of Merger Boosts on the Luminosity, Temperature, and Inferred Mass Functions of Clusters of Galaxies"
description: "Quantifies how temporary merger-driven boosts in X-ray luminosity and temperature distort cluster luminosity and temperature functions and bias inferred cosmological parameters."
tags: ["cluster-cosmology", "x-ray-clusters", "halo-mass-function"]
aliases: ["2002ApJ...577..579R", "astro-ph/0206161"]
bibcode: "2002ApJ...577..579R"
arxiv: "astro-ph/0206161"
doi: "10.48550/arXiv.astro-ph/0206161"
year: 2002
first_author: "Randall, Scott W."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:56:42Z }
resource: "https://ui.adsabs.harvard.edu/abs/2002ApJ...577..579R"
sources:
  - id: "raw"
    resource: "../../raw/2002ApJ...577..579R"
    title: "The Effect of Merger Boosts on the Luminosity, Temperature, and Inferred Mass Functions of Clusters of Galaxies"
    author: "human:randall"
    last_modified: "2002-01-01T00:00:00Z"
---

# Randall (2002): The Effect of Merger Boosts on the Luminosity, Temperature, and Inferred Mass Functions of Clusters of Galaxies

## Summary
In hierarchical Cold Dark Matter (CDM) structure formation, massive galaxy clusters assemble through mergers of smaller halos, and hydrodynamical simulations show that major mergers temporarily boost the cluster X-ray luminosity ($L_X$) and emission-weighted temperature ($T_X$) above virial equilibrium values.[^raw] Because cluster mass functions (MFs) are typically inferred from observed X-ray luminosity functions (XLFs) and temperature functions (TFs) assuming dynamical relaxation, merger boosts can inflate the apparent abundance of hot, luminous clusters—especially at high redshift and in flux-limited samples—and bias cosmological constraints on $\sigma_8$ and $\Omega_0$.[^raw]

To quantify this bias, the authors combine Extended Press-Schechter (EPS) Monte Carlo merger trees with analytic fits to the strength and duration of $L_X$ and $T_X$ boosts calibrated on binary $N$-body/hydrodynamical merger simulations across three cosmologies: open ($\Omega_0 = 0.3, \Omega_\Lambda = 0$), flat ($\Omega_0 = 0.3, \Omega_\Lambda = 0.7$), and Einstein-de Sitter ($\Omega_0 = 1, \Omega_\Lambda = 0$).[^raw] Comparing equilibrium Press-Schechter (PS) fits of the boosted and unboosted XLFs and TFs at $z = 0$, $0.5$, and $1$ demonstrates that merger boosts substantially increase the high-$T_X$ and high-$L_X$ tails and systematically bias $\sigma_8$ high by $\sim 20\%$, while potentially biasing $\Omega_0$ low by $\sim 20\%$ depending on the observable and redshift lever arm.[^raw]

## Key Claims & Measurements
- **High-redshift boost in flat $\Lambda$CDM ($\Omega_0 = 0.3, \Omega_\Lambda = 0.7$):** At $z = 1$, merger boosts increase the number of clusters with $T > 10\text{ keV}$ by a factor of $9.49$ ($9.5$ in abstract) and those with $L_X > 5 \times 10^{44}\,h^{-2}\text{ erg s}^{-1}$ by a factor of $8.90$ ($8.9$ in abstract).[^raw]
- **Low- and intermediate-redshift boosts (flat model):** At $z = 0$, cluster counts increase by factors of $2.10$ ($T > 7\text{ keV}$), $2.24$ ($T > 10\text{ keV}$), $2.01$ ($L_X > 7 \times 10^{43}\,h^{-2}\text{ erg s}^{-1}$), and $4.37$ ($L_X > 5 \times 10^{44}\,h^{-2}\text{ erg s}^{-1}$); at $z = 0.5$, the corresponding factors are $2.56$, $3.54$, $2.04$, and $8.11$.[^raw]
- **Open and EdS model boosts:** In the open model ($\Omega_0 = 0.3, \Omega_\Lambda = 0$), $T > 10\text{ keV}$ counts rise by factors of $2.35$ ($z=0$), $4.64$ ($z=0.5$), and $3.30$ ($z=1.0$); in the EdS model ($\Omega_0 = 1, \Omega_\Lambda = 0$), $T > 10\text{ keV}$ counts rise by $5.62$ ($z=0$) and $37.7$ ($z=0.5$), while $L_X > 5 \times 10^{44}\,h^{-2}\text{ erg s}^{-1}$ counts rise by $20.7$ ($z=0$) and $24.1$ ($z=0.5$).[^raw]
- **Cosmological normalization of baseline models:** Matching the local $T = 5\text{ keV}$ cluster abundance ($9 \times 10^{-7}\,h^3\text{ Mpc}^{-3}\text{ keV}^{-1}$) yields baseline values $\sigma_8 = 0.8274$ (open), $0.8339$ (flat), and $0.5138$ (EdS).[^raw]
- **Bias in $\sigma_8$ and $\Omega_0$ from TFs:** Fitting equilibrium PS models to boosted TFs at $z = (0, 0.5)$ and $z = (0, 1.0)$ overestimates $\sigma_8$ by $\sim 20\%$ (e.g., flat model $\sigma_{8,\text{b}} = 1.096$ and $1.095$ vs. $\sigma_{8,\text{a}} = 0.8339$, and unboosted $\sigma_{8,\text{nb}} = 0.919$ and $0.905$) and underestimates $\Omega_0$ (flat model $\Omega_{0,\text{b}} = 0.20$ vs. $\Omega_{0,\text{a}} = 0.3$ and $\Omega_{0,\text{nb}} = 0.25$–$0.26$; open model $\Omega_{0,\text{b}} = 0.13$ at $z=0,0.5$ and $0.21$ at $z=0,1.0$).[^raw]
- **Bias from XLFs:** Boosted XLFs also overestimate $\sigma_8$ (e.g., flat model $\sigma_{8,\text{b}} = 1.037$ at $z=0,0.5$ and $1.000$ at $z=0,1.0$ vs. $\sigma_{8,\text{a}} = 0.8339$), whereas the impact on $\Omega_0$ is less clear ($\Omega_{0,\text{b}} = 0.37$ and $0.23$ for the flat model).[^raw]
- **Accuracy of analytic boost parameterization:** The hyperbolic boost-duration fits reproduce $T_X / T_X(0)$ to better than $2\%$ on average (and $< 1\%$ for the strongest boosts) and $L_X / L_X(0)$ to better than $7\%$ on average for boosts $> 1.5$.[^raw]

## Key Equations & Formalism
- **Press-Schechter mass function:**
  $$n_{\rm PS} (M,z) \, dM = \sqrt{\frac{2}{\pi}} \, \frac{\overline{\rho}}{M} \, \frac{\delta_{c}(z)}{\sigma^2 (M)} \, \left| \frac{d \, \sigma (M)}{d \, M} \right| \, \exp \left[- \frac{\delta_{c}^{2}(z)}{2\sigma^{2} (M)} \right] \, dM$$
  where $\overline{\rho}$ is the current mean matter density, $\sigma(M)$ is the current rms density fluctuation within a sphere of mass $M$, and $\delta_c(z)$ is the critical linear collapse overdensity at redshift $z$.[^raw]
- **Power-law fluctuation spectrum:**
  $$\sigma (M) = \sigma_{8} \, \left( \frac{M}{M_8} \right)^{-\alpha}$$
  where $M_8 = (4\pi/3)(8\,h^{-1}\text{ Mpc})^3 \overline{\rho}$ and $\alpha = (n+3)/6 = 4/15$ for $n = -7/5$.[^raw]
- **Extended Press-Schechter conditional progenitor probability:**
  $$K(\Delta S, \Delta \omega) \, d \Delta S = \frac{1}{\sqrt{2 \pi}} \frac{\Delta \omega}{(\Delta S)^{3/2}} \exp \left[- \frac{(\Delta \omega)^2}{2 \Delta S} \right] d \Delta S$$
  where $S \equiv \sigma^2(M)$, $\omega \equiv \delta_c(t)$, $\Delta S = \sigma_1^2 - \sigma_2^2$, and $\Delta \omega = \delta_{c1} - \delta_{c2}$.[^raw]
- **Cumulative progenitor mass distribution:**
  $$P( <\Delta S, \Delta \omega ) = \int_{0}^{\Delta S} K (\Delta S^{\prime}, \Delta \omega) \, d\Delta S^{\prime} = {\rm erfc} \left( \frac{\Delta \omega}{\sqrt{2 \Delta S}} \right)$$
  used to sample progenitor masses via Monte Carlo inversion down to a minimum resolved subcluster mass $\Delta M_c = 10^{12}\,h^{-1}\,M_\odot$.[^raw]
- **Merger boost duration scaling:**
  $$t_{\rm boost} \sim \frac{d^{3/2}}{(M_< + M_>)^{1/2}} \sim \frac{(M_<^{1/3}+M_>^{1/3})^{3/2}}{(M_<+M_>)^{1/2}}$$
  where $M_<$ and $M_>$ are the smaller and larger merging subcluster masses and $d \sim M_<^{1/3} + M_>^{1/3}$ is the subcluster separation at peak boost.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M$ | Cluster total mass | $h^{-1}\,M_\odot$ or $M_\odot$ |
| $M^0$ | Initial ($z=0$) parent cluster mass in a merger tree | $h^{-1}\,M_\odot$ |
| $\Delta M_c$ | Minimum resolved subcluster mass in merger trees | $10^{12}\,h^{-1}\,M_\odot$ |
| $n_{\rm PS}(M,z)$ | Press-Schechter differential cluster mass function | comoving $\text{Mpc}^{-3}\,M_\odot^{-1}$ |
| $\sigma_8$ | Present-day rms mass fluctuation on $8\,h^{-1}\text{ Mpc}$ scale | dimensionless |
| $\Omega_0$ | Present-day matter density parameter ($\overline{\rho}/\rho_c$) | dimensionless |
| $\Omega_\Lambda$ | Cosmological constant density parameter ($\Lambda / 3H_0^2$) | dimensionless |
| $\delta_c(z)$ | Critical linear overdensity for spherical collapse at $z$ | dimensionless |
| $S, \omega$ | Variance $\sigma^2(M)$ and collapse threshold $\delta_c(t)$ | dimensionless |
| $T_X, T_X(0)$ | Emission-weighted X-ray temperature and pre-merger value | keV |
| $L_X, L_X(0)$ | Bolometric X-ray luminosity and pre-merger value | $h^{-2}\text{ erg s}^{-1}$ |
| $t_{\rm sc}, t_{\rm boost}$ | Pre-merger sound-crossing time and merger boost timescale | time |
| $b, r_s$ | Merger impact parameter and NFW scale radius | length |
| $f_M$ | Merging subcluster mass fraction | dimensionless |

## Data, Mocks & Tools Used
- Semi-analytic Extended Press-Schechter (EPS) Monte Carlo binary merger trees (Lacey & Cole 1993) with adaptive $\Delta\omega$ stepping.[^raw]
- Binary $N$-body/hydrodynamical cluster merger simulations (Ricker & Sarazin 2001) used to calibrate $L_X$ and $T_X$ boost histories as functions of mass ratio and impact parameter.[^raw]
- Linear-theory dimensionless spin-parameter ($\lambda$) distribution compared against $N$-body simulation results (Bullock et al. 2001) to assign merger impact parameters.[^raw]

## Entities Mentioned
- No canonical surveys, telescopes, catalogs, or named simulation suites from the controlled vocabulary are referenced in this paper.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — constraining $\sigma_8$ and $\Omega_0$ from cluster X-ray luminosity and temperature functions and quantifying merger-boost bias.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Press-Schechter mass function $n_{\rm PS}(M,z)$ and Extended Press-Schechter merger trees.
- [NFW Profile](../concepts/nfw-profile.md) — scale radius $r_s$ used to normalize merger impact parameters ($b = 0, 2r_s, 5r_s$) in the hydrodynamical runs.

## Limitations & Caveats
- **Binary merger tree approximation:** The Lacey & Cole (1993) binary merger tree method neglects simultaneous multiple mergers and introduces mild mass-function distortions relative to analytic PS, though the authors note multiple mergers mainly affect lower-mass halos at $z \gg 1$ rather than massive clusters at $z \lesssim 2$.[^raw]
- **Neglected baryonic physics:** Non-gravitational preheating (mainly important for lower-mass clusters and groups) and central cooling flows (whose disruption by mergers may enhance $T_X$ boosts while reducing $L_X$ boosts) are omitted.[^raw]
- **Extrapolation from binary simulations:** Boost amplitudes and durations for arbitrary mass ratios and impact parameters rely on analytic interpolations/extrapolations of a limited set of binary merger simulations, assuming beta-model gas profiles for the $b'$ dependence.[^raw]
- **Self-derived fluctuation spectrum:** When fluctuation spectrum parameters are derived directly from a local observed XLF or TF, much of the merger-boost bias on $\Omega_0$ is absorbed, whereas larger discrepancies arise when comparing cluster counts to external probes (e.g., CMB or Type Ia supernovae).[^raw]

## Key Figures
- `f1.eps` — Sample merger tree for an open Universe ($\Omega_0 = 0.3, \Omega_\Lambda = 0$) with $M^0 = 10^{15}\,h^{-1}\,M_\odot$, showing mass scaled by $M^0$ versus cosmic time scaled by $t_0$.[^raw]
- `f2.eps` — Comparison of the merger-tree mass function (histograms) against the analytic Press-Schechter prediction at $z = 0, 0.5, 1$ in an EdS Universe.[^raw]
- `f3a.eps` — Emission-weighted X-ray temperature $T_X$ versus scaled time $(t - t_{\rm max})/t_{\rm sc}$ from equal-mass hydrodynamical merger simulations at impact parameters $b = 0, 2r_s, 5r_s$.[^raw]
- `f3b.eps` — Total bolometric X-ray luminosity $L_X$ versus scaled time $(t - t_{\rm max})/t_{\rm sc}$ from the same equal-mass hydrodynamical merger simulations.[^raw]
- `f4a.eps` — Cumulative time $t / t_{\rm sc}$ spent above a given temperature boost $T_X / T_X(0)$ for equal-mass mergers ($M = 1.99 \times 10^{14}\,M_\odot$) at $b = 0, 2r_s, 5r_s$.[^raw]
- `f4b.eps` — Cumulative time $t / t_{\rm sc}$ spent above a given bolometric luminosity boost $L_X / L_X(0)$ for the same merger runs.[^raw]
- `f5.eps` — Distribution of the dimensionless spin parameter $\lambda$ compared to the simulation histogram of Bullock et al. (2001).[^raw]
- `f6.eps` — Comparison of the unboosted equilibrium merger-tree temperature function to the analytic PS prediction at $z = 0, 0.5, 1$ in an EdS Universe.[^raw]
- `f7.eps` — Boosted versus unboosted merger-tree temperature functions at $z = 0, 0.5, 1$ across the EdS (left), flat (middle), and open (right) models.[^raw]
- `f8.eps` — Boosted versus unboosted merger-tree X-ray luminosity functions at $z = 0, 0.5, 1$ across the EdS, flat, and open models.[^raw]
- `f9.eps` — Boosted merger-tree temperature functions compared with best-fit equilibrium PS curves from joint $z=(0, 0.5)$ and $z=(0, 1)$ fits.[^raw]
- `f10.eps` — Boosted merger-tree X-ray luminosity functions compared with best-fit equilibrium PS curves from joint $z=(0, 0.5)$ and $z=(0, 1)$ fits.[^raw]

[^raw]: Randall, Scott W. (2002). "The Effect of Merger Boosts on the Luminosity, Temperature, and Inferred Mass Functions of Clusters of Galaxies." 2002ApJ...577..579R.
