---
type: Source
title: "Splashback in accreting dark matter halos"
description: "Presents a parameter-free spherical collapse model that predicts the location of the outer density profile steepening (splashback radius) of dark matter halos as a function of mass accretion rate and redshift."
tags: ["cosmology", "splashback-radius", "dark-matter-halos"]
aliases: ["2014JCAP...11..019A", "1409.4482"]
bibcode: "2014JCAP...11..019A"
arxiv: "1409.4482"
doi: "10.48550/arXiv.1409.4482"
year: 2014
first_author: "Adhikari, Susmita"
journal: "JCAP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:01:56Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014JCAP...11..019A"
sources:
  - id: "raw"
    resource: "../../raw/2014JCAP...11..019A"
    title: "Splashback in accreting dark matter halos"
    author: "human:adhikari"
    last_modified: "2014-01-01T00:00:00Z"
---

# Adhikari (2014): Splashback in accreting dark matter halos

## Summary

Adhikari, Dalal, and Chamberlain (2014) construct a parameter-free analytical toy model based on spherical collapse to explain and predict the steepening feature in the outer density profiles of dark matter halos discovered in simulations.[^raw] This steepening corresponds to a radial caustic at the splashback radius—the first apocentric passage ($\dot r = 0$) of recently accreted matter following its infall into the halo.[^raw] By extending the standard spherical collapse equation of motion with a time-dependent NFW interior mass profile whose growth is governed by the halo mass accretion rate $s = d(\log M_{\rm tot})/d(\log a)$, the model predicts the enclosed overdensity $\Delta_s$ inside the splashback radius solely from $s$ and the cosmological parameters $\Omega_M$ and $\Omega_\Lambda$ at the observation epoch.[^raw]

The authors validate their model against self-similar collapse solutions, 1-D spherical N-body simulations, and cosmological N-body halos from the Bolshoi and MultiDark (MDR1) simulations across wide ranges of halo mass, redshift, and accretion rate.[^raw] Accounting for pseudo-evolution between the virial mass growth rate $\Gamma = d(\log M_{\rm vir})/d(\log a)$ and the true collapsed mass accretion rate $s$, the model accurately reproduces the splashback radius for $0.5 < \Gamma < 3.5$ at both $z=0$ and $z=1$.[^raw] They further show that while the splashback location is independent of halo mass or peak height $\nu$, the depth of the density steepening increases with $\nu$ (consistent with higher-$\nu$ peaks being more spherical), and that slowly accreting halos ($\Gamma \approx 0.5$) produce a distinct splashback stream extending to $\sim 2-3\,R_{\rm vir}$.[^raw]

## Key Claims & Measurements

- **Parameter-free prediction of splashback overdensity:** The enclosed overdensity $\Delta_s$ (defined relative to the mean matter density $\bar\rho_m$) depends only on the mass accretion rate $s = d(\log M)/d(\log a)$ and background cosmology ($\Omega_M, \Omega_\Lambda$); replacing the interior NFW profile with an isothermal profile alters the results by only $\sim 10\%$.[^raw]
- **Dependence on accretion rate and redshift:** Higher accretion rates $s$ deepen the gravitational potential more rapidly, causing splashback to occur at smaller radii (larger $\Delta_s$), while lower $\Omega_M$ (lower redshift) increases $\Delta_s$ because $\bar\rho_m$ drops more between turnaround and splashback.[^raw]
- **Analytic fitting formula accuracy:** The provided approximation for $\Delta_s(s, \Omega_M)$ achieves $\sim 5\%$ accuracy over $0.5 < s < 4$ and $0.1 < \Omega_M < 1$.[^raw]
- **Pseudo-evolution relation:** For halos with $\Gamma \gtrsim 0.5$, the difference between the virial mass growth rate $\Gamma = d(\log M_{\rm vir})/d(\log a)$ and the true collapsed accretion rate $s$ is small ($\Gamma - s \sim 0.1$), making $\Gamma$ a valid proxy for $s$ across $0.5 < \Gamma < 3.5$.[^raw]
- **Mass independence and peak-height ($\nu$) depth:** Across three mass bins at $z=0$ and $\Gamma = 2$ ($M_{\rm vir} = 1-3\times 10^{12}\,h^{-1}M_\odot$ with $\nu \sim 0.9$, $3-5\times 10^{13}\,h^{-1}M_\odot$ with $\nu \sim 1.5$, and $3-4\times 10^{14}\,h^{-1}M_\odot$ with $\nu \sim 2.5$), the splashback radius location is independent of $M$ and $\nu$, whereas the caustic depth increases systematically with $\nu$.[^raw]
- **Multiple caustics and outgoing material at low $\Gamma$:** At low accretion rates ($\Gamma \approx 0.5$), the splashback stream separates from the virialized halo, creating multiple minima in the density slope; at $z=0$ for $M_{\rm vir} = 1-2\times 10^{14}\,h^{-1}M_\odot$ ($R_{\rm vir} \approx 1\,h^{-1}{\rm Mpc}$), outgoing material ($v_r > 0$) at $r \sim 2\,h^{-1}{\rm Mpc}$ ($\approx 2\,R_{\rm vir}$) is predominantly associated with $\Gamma \approx 0.5$ halos.[^raw]
- **Observability in stacked cluster lensing:** Wide mass stacking (e.g., a factor of 4 in $M_{\rm vir}$) does not wash out the splashback steepening feature, indicating that galaxy clusters—despite uncertainties in mass-observable relations—are promising targets for detecting splashback in stacked weak lensing profiles.[^raw]

## Key Equations & Formalism

- **Spherical shell equation of motion** (constant interior mass $M$ prior to virialization at $r_i = r_{\rm ta}/2$, and time-dependent $M(r,t)$ thereafter):
  $$\ddot r = -\frac{GM}{r^2} + \frac{\Lambda\,c^2}{3} r$$
  where $r$ is the physical shell radius, $M$ is the enclosed mass, and $\Lambda$ is the cosmological constant.[^raw]
- **Interior NFW mass profile** (for $r > r_{\rm ta}/2$, with $M_{\rm tot} \propto a^s$ and halo radius $R \propto a^{1+s/3}$):
  $$M(r) = M_{\rm tot} \frac{f_{\rm NFW}(r/r_s)}{f_{\rm NFW}(R/r_s)}$$
  where $f_{\rm NFW}(x) = \log(1+x) - x/(1+x)$, and the concentration $c \equiv R/r_s$ is set such that $d\log M/d\log r = 3s/(3+s)$ at $r=R$.[^raw]
- **Fitting function for splashback enclosed overdensity** (accurate to $\sim 5\%$ for $0.5 < s < 4$ and $0.1 < \Omega_M < 1$):
  $$\Delta_s \approx A\,\Omega_M^{-b-c\, s} e^{d\Omega_M+e\,s^{3/4}}$$
  with fitted parameters $A=38$, $b=0.57$, $c=0.02$, $d=0.2$, and $e=0.52$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $r_{\rm sp}$ | Splashback radius (first apocentric passage where $\dot r = 0$) | $h^{-1}\,{\rm Mpc}$ or $r/r_{200m}$ |
| $\Delta_s$ | Mean enclosed overdensity within $r_{\rm sp}$ | Relative to mean matter density $\bar\rho_m$ |
| $s$ | True collapsed mass accretion rate, $d(\log M_{\rm tot})/d(\log a)$ | dimensionless |
| $\Gamma$ | Virial mass growth rate, $d(\log M_{\rm vir})/d(\log a)$ | dimensionless |
| $M_{\rm vir}$ | Virial halo mass within $\Delta_{\rm vir}$ | $h^{-1}\,M_\odot$ |
| $R_{\rm vir}$ | Virial halo radius | $h^{-1}\,{\rm Mpc}$ |
| $r_{\rm ta}$ | Turnaround radius of a collapsing spherical shell | $h^{-1}\,{\rm Mpc}$ |
| $r_s$ | NFW scale radius (also denotes splashback radius in Section 2) | $h^{-1}\,{\rm Mpc}$ |
| $c$ | NFW concentration parameter, $R/r_s$ | dimensionless |
| $\Omega_M, \Omega_\Lambda$ | Matter and dark energy density parameters at observation | dimensionless |
| $\nu$ | Peak height, $\delta_c / \sigma(M)$ | dimensionless |
| $v_r, v_{\rm circ}$ | Radial velocity and circular velocity | ${\rm km\,s^{-1}}$ |

## Data, Mocks & Tools Used

- [MultiDark Simulation (MDR1)](../entities/multidark.md) — cosmological N-body simulation ($2048^3$ particles, $L=1\,h^{-1}{\rm Gpc}$, $M_p = 8.7\times 10^9\,h^{-1}M_\odot$) used for halos with $M \gtrsim 10^{14}\,h^{-1}M_\odot$.[^raw]
- [Bolshoi Simulation](../entities/bolshoi.md) — cosmological N-body simulation ($2048^3$ particles, $L=250\,h^{-1}{\rm Mpc}$, $M_p = 1.3\times 10^8\,h^{-1}M_\odot$) used for halos with $M_{\rm vir} \lesssim 10^{14}\,h^{-1}M_\odot$.[^raw]
- [Rockstar](../entities/rockstar.md) — halo catalogs and merger trees used to walk main branches over $(0.67-1)\times a_{\rm obs}$ and measure $\Gamma$.[^raw]
- Custom 1-D spherical N-body simulations — evolved spherical shells with force softening near $r=0$ to test $\Omega_M = 0.3$ vs. $\Omega_M = 1$ predictions.[^raw]

## Entities Mentioned

- [MultiDark Simulation (MDR1)](../entities/multidark.md) — source of high-mass ($M \gtrsim 10^{14}\,h^{-1}M_\odot$) cosmological N-body halos and phase-space diagrams.
- [Bolshoi Simulation](../entities/bolshoi.md) — source of lower-mass ($M_{\rm vir} \lesssim 10^{14}\,h^{-1}M_\odot$) cosmological N-body halos.
- [Rockstar](../entities/rockstar.md) — halo finder and merger tree catalog used to compute halo mass accretion histories.

## Concepts Covered

- [Splashback Radius](../concepts/splashback-radius.md) — primary subject: first-principles spherical collapse model and N-body validation of $r_{\rm sp}$ and $\Delta_s$.
- [Navarro-Frenk-White (NFW) Density Profile](../concepts/nfw-profile.md) — used as the interior halo mass profile in the toy model and contrasted with the steep outer splashback slope.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — discussed as a promising observational probe for detecting the stacked cluster splashback feature.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — noted in the context of wide mass-bin averaging when stacking clusters by observables.
- [Cluster Richness](../concepts/cluster-richness.md) — cited as an optical observable proxy for stacking cluster profiles.
- [Halo Model](../concepts/halo-model.md) — referenced regarding the 2-halo regime where low-mass galaxy splashback features may be obscured.

## Limitations & Caveats

- **Pseudo-evolution at low $\Gamma$:** Because $M_{\rm vir}$ suffers from pseudo-evolution, $\Gamma \neq s$ in general; using $\Gamma$ as a proxy for $s$ is only valid for $\Gamma \gtrsim 0.5$ (where $\Gamma - s \sim 0.1$).[^raw]
- **Spherical symmetry and smearing of caustics:** The toy model assumes spherical symmetry, whereas triaxiality and small-scale substructure smear out caustics in spherically averaged profiles (reducing caustic depth without shifting the mean splashback radius).[^raw]
- **Instabilities in 1-D N-body tests:** 1-D spherical N-body simulations suffer from radial instabilities not present in exact similarity solutions, requiring force softening near $r=0$ that introduces slight discrepancies with self-similar profiles.[^raw]
- **Baryonic physics:** Gas is collisional and may not share the dark matter splashback radius, while stars in galaxies—though effectively collisionless—may be slowed relative to unbound dark matter by dynamical friction.[^raw]

## Key Figures

- `phspace.eps` — Phase-space diagram and local density slope $d(\log\rho)/d(\log r)$ for MDR1 halos ($M = 1-4\times 10^{14}\,h^{-1}M_\odot$), showing the outer caustic at $r_{\rm sp}$ for all particles and $|v_r| < 0.4\,v_{\rm circ}$.[^raw]
- `Deltas.eps` — Toy model prediction for enclosed overdensity $\Delta_s$ at splashback as a function of accretion rate $s$ and $\Omega_m$.[^raw]
- `ssm.eps` — Phase-space diagram and density profile for self-similar collapse ($s=3$) in spherical symmetry and 3D triaxiality ($e=0.05$) compared to the toy model prediction.[^raw]
- `1ds.eps` — Comparison of 1-D spherical N-body halo profiles ($s=3$) for $\Omega_M=1$ and $\Omega_M=0.3$ against the similarity solution and toy model $r_{\rm sp}$ predictions.[^raw]
- `acc.eps` — Dependence of the stacked local density slope and splashback location on growth rate $\Gamma$ at $z=0$ ($\Omega_M=0.27$) for $M_{\rm vir} = 1-4\times 10^{14}\,h^{-1}M_\odot$.[^raw]
- `zdep.eps` — Redshift dependence of the splashback feature comparing $z=1$ ($M_{\rm vir} = 3-6\times 10^{13}\,h^{-1}M_\odot$) and $z=0$ ($M_{\rm vir} = 1-4\times 10^{14}\,h^{-1}M_\odot$) at fixed $\Gamma=2.5$.[^raw]
- `z0z1.eps` — Local density slope versus $r/r_{\rm sp}$ across accretion rates at $z=1$ (left) and $z=0$ (right), showing alignment with the predicted $r_{\rm sp}$.[^raw]
- `mass2.eps` — Local density slope at $\Gamma=2$, $z=0$ for three mass bins ($\nu \sim 0.9, 1.5, 2.5$), demonstrating mass-independent $r_{\rm sp}$ and $\nu$-dependent caustic depth.[^raw]
- `z0_3.eps` — Phase-space diagram and density slope at $z=0$ for high accretion rate ($\Gamma \approx 3$, $M_{\rm vir} = 1-4\times 10^{14}\,h^{-1}M_\odot$).[^raw]
- `z0_lw.eps` — Phase-space diagram and density slope at $z=0$ for low accretion rate ($\Gamma \approx 0.5$, $M_{\rm vir} = 1-4\times 10^{14}\,h^{-1}M_\odot$), showing a separated splashback stream and multiple slope minima.[^raw]
- `z1_low.eps` — Phase-space diagram and density slope at $z=1$ for low accretion rate ($\Gamma \approx 0.5$, $M_{\rm vir} = 3-6\times 10^{13}\,h^{-1}M_\odot$).[^raw]
- `accretion.eps` — Map of average accretion rate $\Gamma$ in $(r, v_r)$ phase space at $z=0$ ($M_{\rm vir} = 1-2\times 10^{14}\,h^{-1}M_\odot$), showing outgoing material at $r \sim 2\,R_{\rm vir}$ originates in $\Gamma \approx 0.5$ halos.[^raw]

[^raw]: Adhikari, Susmita (2014). "Splashback in accreting dark matter halos." 2014JCAP...11..019A.
