---
type: Source
title: "The Dark Side of the Halo Occupation Distribution"
description: "Uses high-resolution dissipationless N-body simulations to show that the halo occupation distribution of dark matter halos and subhalos decomposes into a step-like central component and a Poisson satellite component with a power-law mean."
tags: ["cosmology", "halo-occupation-distribution", "large-scale-structure"]
aliases: ["2004ApJ...609...35K", "astro-ph/0308519"]
bibcode: "2004ApJ...609...35K"
arxiv: "astro-ph/0308519"
doi: "10.48550/arXiv.astro-ph/0308519"
year: 2004
first_author: "Kravtsov, Andrey V."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:57:20Z }
resource: "https://ui.adsabs.harvard.edu/abs/2004ApJ...609...35K"
sources:
  - id: "raw"
    resource: "../../raw/2004ApJ...609...35K"
    title: "The Dark Side of the Halo Occupation Distribution"
    author: "human:kravtsov"
    last_modified: "2004-01-01T00:00:00Z"
---

# Kravtsov (2004): The Dark Side of the Halo Occupation Distribution

## Summary

Kravtsov et al. (2004) investigate the halo occupation distribution (HOD) and two-point correlation function of galaxy-size dark matter halos—including both isolated host halos and gravitationally bound subhalos within larger virialized hosts—using two high-resolution dissipationless simulations of a flat concordance $\Lambda$CDM cosmology ($\Omega_0 = 0.3$, $\Omega_\Lambda = 0.7$, $h = 0.7$) with different box sizes and power-spectrum normalizations ($\sigma_8 = 1.0$ and $\sigma_8 = 0.75$).[^raw] Halos and subhalos are identified using a Bound Density Maxima (BDM) algorithm and selected at fixed comoving number densities via their maximum circular velocity $V_{\rm max}$, which is less susceptible to tidal stripping than subhalo mass.[^raw]

The authors demonstrate that the total HOD $P(N\mid M)$—which exhibits a step, a shoulder, and a high-mass power-law tail in its first moment, alongside sub-Poisson scatter for $\langle N \rangle_M \lesssim 4$—is naturally explained by separating the occupation into a central halo component and a satellite (subhalo) component.[^raw] The central occupation $P_{\rm c}(M)$ behaves as a step-like function above a threshold mass $M_{\rm min}$, while the satellite occupation $P_s(N_s\mid M)$ follows a Poisson distribution whose first moment is a simple power law $\langle N_s \rangle = (M/M_1)^{\beta}$ with $\beta \approx 1$ across number densities, redshifts ($z=0$ to $z=5$), and $\sigma_8$ values.[^raw]

Using these catalogs, the paper shows that the $z=0$ two-point correlation function of galactic halos is well described by a power law down to $\sim 100\,h^{-1}\ \mathrm{kpc}$, with a small-scale anti-bias driven by cluster halo disruption that is weaker in the $\sigma_8 = 0.75$ run due to later cluster formation.[^raw] At higher redshifts ($z \gtrsim 1$), the transition between the one-halo and two-halo terms becomes sharper, producing significant small-scale steepening above a single power law (e.g., at $r \sim 300\,h^{-1}$ comoving kpc at $z=3$) that can bias power-law fits to high-redshift galaxy clustering.[^raw]

## Key Claims & Measurements

- **Simulation parameters ($\Lambda\mathrm{CDM}_{60}$ and $\Lambda\mathrm{CDM}_{80}$):** $\Lambda\mathrm{CDM}_{60}$ evolves $256^3$ particles in a $60\,h^{-1}\ \mathrm{Mpc}$ box with $\sigma_8 = 1.0$, particle mass $m_{\rm p} = 1.07 \times 10^9\,h^{-1}\ \mathrm{M}_\odot$, peak formal resolution $h_{\rm peak} = 1.9\,h^{-1}\ \mathrm{kpc}$, and completeness limit $M > 50 m_{\rm p} = 5.4 \times 10^{10}\,h^{-1}\ \mathrm{M}_\odot$.[^raw] $\Lambda\mathrm{CDM}_{80}$ evolves $512^3$ particles in an $80\,h^{-1}\ \mathrm{Mpc}$ box with $\sigma_8 = 0.75$, $m_{\rm p} = 3.16 \times 10^8\,h^{-1}\ \mathrm{M}_\odot$, $h_{\rm peak} = 1.2\,h^{-1}\ \mathrm{kpc}$, and completeness limit $M > 50 m_{\rm p} = 1.6 \times 10^9\,h^{-1}\ \mathrm{M}_\odot$.[^raw]
- **Sub-Poisson vs. Poisson HOD statistics:** The total halo occupation distribution $P(N\mid M)$ is well described by Poisson statistics at high host masses but becomes sub-Poisson when the mean occupation satisfies $\langle N \rangle_M \lesssim 4$.[^raw]
- **Central + satellite HOD decomposition:** Separating $P(N\mid M)$ into a step-like central probability ($\langle N_{\rm c}\rangle = 1$ for $M_{\rm h} > M_{\rm min}$) and a Poisson satellite distribution $P_s(N_s\mid M)$ yields a satellite first moment $\langle N_s \rangle = (M/M_1)^{\beta}$ with $\beta \approx 1$ for $M/M_{\rm min} \gtrsim 5$ across a wide range of number densities, redshifts, and $\sigma_8$ values.[^raw]
- **Redshift evolution of $M_1/M_{\rm min}$:** Fits to the simulations give $M_1 \approx 30\,M_{\rm min}$ at $z=0$, $M_1 \approx 20\,M_{\rm min}$ at $z=1$, and $M_1 \approx 10\,M_{\rm min}$ at $z=3$ and $z=5$, corresponding to a factor of three increase in the satellite HOD normalization from $z=0$ to $z=5$.[^raw]
- **Subhalo fraction in galactic mass range:** The subhalo fraction entering the host+subhalo mass function approximation is $f_{\rm sub} \approx 0.15\text{--}0.25$ for galactic-scale masses.[^raw]
- **Power-law clustering and scale dependence:** At $z=0$, the halo two-point correlation function is well fit by a power law down to $\approx 100\,h^{-1}\ \mathrm{kpc}$ (and $\gtrsim 300\,h^{-1}\ \mathrm{kpc}$ at all epochs).[^raw] Clustering strength depends weakly on circular velocity for $V_{\rm max} < 200\ \mathrm{km\ s^{-1}}$ and more strongly at higher $V_{\rm max}$, while the dependence of correlation length $r_0$ on number density agrees generally with SDSS galaxy clustering.[^raw]
- **High-redshift departure from power law and $\sigma_8$ anti-bias:** Small-scale anti-bias at $z=0$ is considerably smaller in the $\sigma_8 = 0.75$ simulation than in $\sigma_8 = 1.0$.[^raw] At $z=3$, the halo correlation function steepens relative to the large-scale power law at $r \sim 300\,h^{-1}$ comoving kpc due to a more prominent one-halo term.[^raw]

## Key Equations & Formalism

- **Satellite HOD first moment:**
  $$\langle N_s \rangle = \left(\frac{M}{M_1}\right)^{\beta}$$
  where $M$ is the host halo mass, $M_1$ is the host mass corresponding to an average of one satellite halo, and $\beta \approx 1$.[^raw]

- **Halo number density integral:**
  $$\bar{n}(>M_{\rm min}) = \int_{M_{\rm min}}^\infty \langle N(M, M_{\rm min}) \rangle\, n_{\rm h}(M)\, dM \approx \int_{M_{\rm min}}^\infty \left[1 + \left(\frac{M}{M_1}\right)^{\beta}\right] n_{\rm h}(M)\, dM$$
  where $n_{\rm h}(M)$ is the host halo mass function and $M_{\rm min}$ is the minimum host mass for the sample.[^raw]

- **Higher moments of the total HOD from central + Poisson satellite decomposition:**
  $$\langle N(N-1) \rangle = \langle N_s \rangle (\langle N_s \rangle + 2), \qquad \langle N(N-1)(N-2) \rangle = \langle N_s \rangle^2 (\langle N_s \rangle + 3)$$
  where $\langle N \rangle = \langle N_s \rangle + 1$ for $M > M_{\rm min}$.[^raw]

- **Subhalo velocity function scaling:**
  $$N_s(>V_{\rm sub}) = A \left(\frac{V_{\rm sub}}{V_{\rm h}}\right)^{-\eta}$$
  where $V_{\rm sub}$ and $V_{\rm h}$ are the maximum circular velocities of the subhalo and host halo, respectively, with $\eta \approx 3$ and $A \approx \mathrm{const}$; combined with $M_{\rm h} = C V_{\rm h}^a$ ($a \approx 3\text{--}3.3$), this gives $\beta = \eta / a \sim 1$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M$ / $M_{\rm h}$ | Host halo virial mass (within overdensity $180\bar{\rho}$) | $h^{-1}\ \mathrm{M}_\odot$ |
| $M_{\rm min}$ | Minimum host halo mass to host a central halo/galaxy in the sample | $h^{-1}\ \mathrm{M}_\odot$ |
| $M_1$ | Host halo mass hosting on average one satellite halo | $h^{-1}\ \mathrm{M}_\odot$ |
| $N$ | Total number of halos (central + satellites) in a host halo | dimensionless |
| $N_s$ | Number of satellite halos (subhalos) within a host halo | dimensionless |
| $P(N\mid M)$ | Halo occupation distribution probability for $N$ halos in mass $M$ | dimensionless |
| $\beta$ | Power-law slope of the mean satellite occupation $\langle N_s \rangle \propto M^\beta$ | dimensionless |
| $V_{\rm max}$ | Maximum circular velocity of a halo or subhalo | $\mathrm{km\ s^{-1}}$ |
| $V_{\rm sub}$, $V_{\rm h}$ | Maximum circular velocities of a subhalo and its host halo | $\mathrm{km\ s^{-1}}$ |
| $n_{\rm h}(M)$ | Differential host halo mass function | $h^3\ \mathrm{Mpc}^{-3}\ (h^{-1}\mathrm{M}_\odot)^{-1}$ |
| $f_{\rm sub}$ | Fraction of halos in a sample that are subhalos | dimensionless |
| $r_0$ | Two-point correlation function correlation length | $h^{-1}\ \mathrm{Mpc}$ |

## Data, Mocks & Tools Used

- **Adaptive Refinement Tree (ART)** (`entities/art`, candidate) — $N$-body cosmological simulation code used to run the $\Lambda\mathrm{CDM}_{60}$ and $\Lambda\mathrm{CDM}_{80}$ dissipationless simulations.[^raw]
- **Bound Density Maxima (BDM)** (`entities/bdm`, candidate) — Halo and subhalo identification algorithm used with the `smooth` SPH 24-particle density estimator and iterative unbinding.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Observational galaxy clustering measurements ($r_0$ vs. number density) compared against the simulated halo correlation functions.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Observational benchmark for the dependence of correlation length $r_0$ on sample number density.[^raw]
- **Adaptive Refinement Tree (ART)** (`entities/art`, candidate) — $N$-body simulation code used for both $\Lambda$CDM runs.[^raw]
- **Bound Density Maxima (BDM)** (`entities/bdm`, candidate) — Substructure-resolving halo finder.[^raw]
- **APM Galaxy Survey** (`entities/apm`, candidate) — Cited for earlier $z=0$ halo vs. galaxy correlation function comparisons.[^raw]
- **PSCz Survey** (`entities/pscz`, candidate) — Cited for subhalo clustering comparisons.[^raw]

## Concepts Covered

- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Central-plus-satellite decomposition of $P(N\mid M)$, sub-Poisson regime, and redshift evolution.[^raw]
- [Halo Model](../concepts/halo-model.md) — One-halo and two-halo decomposition of the two-point correlation function and higher HOD moments.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Used to relate $M_{\rm min}$ and the HOD to the total comoving halo number density $\bar{n}(>M_{\rm min})$.[^raw]
- **Two-Point Correlation Function** (`concepts/two-point-correlation-function`, candidate) — Scale-dependent power-law behavior at $z=0$ and high-redshift small-scale steepening.[^raw]
- **Subhalo Abundance and Substructure** (`concepts/subhalo-abundance`, candidate) — Subhalo velocity function $N_s(>V_{\rm sub})$ and tidal stripping motivation for selecting on $V_{\rm max}$.[^raw]
- [Galaxy Bias](../concepts/galaxy-bias.md) — Small-scale anti-bias from cluster halo disruption and dependence on $\sigma_8$.[^raw]

## Limitations & Caveats

- **Dissipationless dark-matter-only physics:** The simulations omit baryonic processes (gas cooling, star formation, feedback, and central-galaxy survival enhancement), so associating halos with galaxies assumes that gravitational dynamics dominates the HOD.[^raw]
- **Tidal stripping and mass ambiguity for subhalos:** Subhalo outer layers are tidally stripped inside hosts, making subhalo mass and virial radius ill-defined; the analysis therefore relies on $V_{\rm max}$, which still undergoes slow secular decrease.[^raw]
- **Box size and mass resolution bounds:** Finite simulation volumes ($60$ and $80\,h^{-1}\ \mathrm{Mpc}$) restrict the lowest number densities probed, while the $50 m_{\rm p}$ completeness limit sets the upper number density bound.[^raw]
- **Luminosity-mass scatter:** Selecting halos strictly by $V_{\rm max}$ yields a sharp step-like central occupation $P_{\rm c}(M)$, whereas observational luminosity-selected samples exhibit scatter between luminosity and halo mass that smooths the transition around $M_{\rm min}$.[^raw]

## Key Figures

- `f2.eps` — Extracted manuscript figure in `raw/2004ApJ...609...35K`.
- `f3a.eps` — Extracted manuscript figure in `raw/2004ApJ...609...35K`.
- `f3b.eps` — Extracted manuscript figure in `raw/2004ApJ...609...35K`.
- `f4.eps` — Extracted manuscript figure in `raw/2004ApJ...609...35K`.
- `f5.eps` — Extracted manuscript figure in `raw/2004ApJ...609...35K`.
- `f6.eps` — Extracted manuscript figure in `raw/2004ApJ...609...35K`.
- `f7.eps` — Extracted manuscript figure in `raw/2004ApJ...609...35K`.
- `f8.eps` — Extracted manuscript figure in `raw/2004ApJ...609...35K`.
- `f9.eps` — Extracted manuscript figure in `raw/2004ApJ...609...35K`.
- `f10.eps` — Extracted manuscript figure in `raw/2004ApJ...609...35K`.
- `f11.eps` — Extracted manuscript figure in `raw/2004ApJ...609...35K`.
- `f12a.eps` — Extracted manuscript figure in `raw/2004ApJ...609...35K`.
- `f12b.eps` — Extracted manuscript figure in `raw/2004ApJ...609...35K`.

[^raw]: Kravtsov, Andrey V. (2004). "The Dark Side of the Halo Occupation Distribution." 2004ApJ...609...35K.
