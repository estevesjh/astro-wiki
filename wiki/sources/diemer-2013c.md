---
type: Source
title: "On the Evolution of Cluster Scaling Relations"
description: "Demonstrates that pseudo-evolution of halo mass has a <10% effect on the cluster M-sigma and thermodynamic scaling relations due to Jeans-equilibrium profile relations, while substantially shaping the stellar-mass fraction relation below 10^14 M_sun."
tags: ["cluster-cosmology", "scaling-relations", "pseudo-evolution"]
aliases: ["2013ApJ...779..159D", "1306.3165"]
bibcode: "2013ApJ...779..159D"
arxiv: "1306.3165"
doi: "10.1088/0004-637X/779/2/159"
year: 2013
first_author: "Diemer, Benedikt"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:55:48Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013ApJ...779..159D"
sources:
  - id: "raw"
    resource: "../../raw/2013ApJ...779..159D"
    title: "On the Evolution of Cluster Scaling Relations"
    author: "human:diemer"
    last_modified: "2013-01-01T00:00:00Z"
---

# Diemer (2013): On the Evolution of Cluster Scaling Relations

## Summary

This paper investigates whether the evolution of galaxy cluster scaling relations is biased by "pseudo-evolution"—the spurious growth of spherical overdensity halo mass $M_{\Delta}$ and radius $R_{\Delta}$ caused solely by the decreasing cosmological reference density $\rho_{\rm ref}(z)$ rather than physical mass accretion.[^raw] Using a $1\,h^{-3}\,{\rm Gpc}^3$ dissipationless $\Lambda$CDM $N$-body simulation ($1024^3$ particles) and a sample of $\approx 13,400$ isolated cluster halos with $M_{\rm 200c} > 10^{14}\,h^{-1}\,M_{\odot}$ at $z = 0$, the authors use the mass–velocity dispersion ($M-\sigma$) relation as a test case.[^raw] Splitting halos by their minimum pseudo-evolution fraction $f_{\rm pe}$ between $z = 0.5$ and $z = 0$, they show that physically accreting and pseudo-evolving halos follow distinct evolutionary tracks on the $M-\sigma$ plane, yet exhibit nearly identical power-law scaling relations at $z = 0$ with deviations smaller than $10\%$ across a wide range of mass definitions.[^raw]

The authors demonstrate that this insensitivity arises from a tight, nearly constant relation between the enclosed velocity dispersion and circular velocity profiles, $\sigma(<r) \propto \sqrt{GM(<r)/r}$, across intermediate radii ($r \approx [R_{\rm 2500c} - R_{\rm 200m}]$), which is generically expected for halos in approximate Jeans equilibrium.[^raw] Consequently, as the outer boundary $R_{\Delta}$ expands due to pseudo-evolution, halos approximately preserve their $M-\sigma$ relation, with only few-percent deviations at very small ($r \lesssim R_{\rm 2500c}$) or very large ($r \gtrsim R_{\rm 200m}$) radii.[^raw] Extending these arguments to other cluster observables, the authors conclude that gas mass, X-ray temperature, and Sunyaev-Zel'dovich $Y$ scaling relations are similarly robust to pseudo-evolution, whereas the stellar mass–total mass ($M_{\ast}-M$) relation is significantly affected—decreasing $f_{\ast}$ by up to $\approx 30\%$ between $z = 1$ and $z = 0$—because stellar mass is much more centrally concentrated than total mass.[^raw]

## Key Claims & Measurements

- **Robustness of the $M-\sigma$ relation:** Deviations from the $M-\sigma$ relation of cluster-sized halos caused by pseudo-evolution are smaller than $10\%$ across a wide range of spherical overdensity mass definitions.[^raw]
- **Full-sample $M_{\rm 200c}-\sigma_{\rm 200c}$ fit ($z = 0$):** For $N = 13,412$ isolated halos with $M_{\rm 200c} > 10^{14}\,h^{-1}\,M_{\odot}$, an MCMC fit in $\log_{10} M-\log_{10}\sigma$ yields a slope of $0.3436 \pm 0.0007$, normalization $\log_{10}\sigma(M=14.2) = 2.7610 \pm 0.0001$, and intrinsic scatter $0.0165 \pm 0.0001$ (consistent with the self-similar slope of $1/3$).[^raw]
- **Comparison of physically accreting vs. pseudo-evolving halos ($z = 0$):** Halos with $0.00 < f_{\rm pe} \leq 0.25$ ($N = 1,567$, $11.7\%$) have slope $0.3369 \pm 0.0022$, normalization $2.7671 \pm 0.0005$, and scatter $0.0216 \pm 0.0004$, whereas pseudo-evolution-dominated halos with $0.75 < f_{\rm pe} \leq 1.00$ ($N = 1,363$, $10.2\%$) have slope $0.3430 \pm 0.0018$, normalization $2.7583 \pm 0.0003$, and scatter $0.0111 \pm 0.0002$.[^raw]
- **Redshift evolution ($z = 0.5$):** For $N = 13,374$ progenitor halos ($99.7\%$) at $z = 0.5$, the best-fit slope is $0.3434 \pm 0.0006$ with intrinsic scatter $0.0184 \pm 0.0001$ and rescaled normalization $\log_{10}\sigma(M=14.2) = 2.7627 \pm 0.0002$ (raw $\log_{10}\sigma = 2.7996$).[^raw]
- **Radial regime of profile equilibrium:** The ratio $\sigma(<r)/\sqrt{GM(<r)/r}$ is approximately constant across $r \approx [R_{\rm 2500c} - R_{\rm 200m}]$, with few-percent deviations in the $M-\sigma$ redshift scaling appearing only at $r \lesssim R_{\rm 2500c}$ and $r \gtrsim R_{\rm 200m}$.[^raw]
- **Stellar mass fraction ($f_{\ast}-M_{\rm 500c}$) impact:** Modeling 12 observed clusters with $2.04 < c_{\rm 500c} < 2.59$ for total mass and $c_{\rm 500c} = 1.84$ ($c_{\rm 200c} = 2.9$) for stellar mass, pure pseudo-evolution reduces $f_{\ast} \equiv M_{\ast}(<R_{\rm 500c})/M_{\rm tot}(<R_{\rm 500c})$ by up to $\approx 30\%$ from $z = 1$ to $z = 0$, driving low-mass clusters along tracks $f_{\ast} \propto M_{\rm 500c}^{-0.5}$ (and $f_{\ast,\rm cen} \propto M_{\rm 500c}^{-1}$ for central galaxies) and largely shaping the $M_{\ast}-M$ relation at $M \lesssim 10^{14}\,M_{\odot}$.[^raw]

## Key Equations & Formalism

- **Spherical overdensity halo mass and threshold density:**
  $$\rho_{\rm t}(z) \equiv \Delta(z)\,\rho_{\rm ref}(z), \qquad M_{\Delta} = \frac{4\pi}{3}\,\rho_{\rm t}(z)\,R_{\Delta}^3$$
  where $\Delta(z)$ is the overdensity parameter (constant or redshift-dependent) and $\rho_{\rm ref}(z)$ is either the critical density $\rho_{\rm c}(z)$ or mean matter density $\rho_{\rm m}(z)$.[^raw]
- **Self-similar $M-\sigma$ scaling relation:**
  $$\sigma(<R_{\Delta}) \propto \sqrt{\frac{G\,M(<R_{\Delta})}{R_{\Delta}}} \propto \left[\rho_{\rm t}(z)^{1/2}\,M_{\Delta}(z)\right]^{1/3}$$
  where $\sigma(<R_{\Delta})$ is the averaged one-dimensional velocity dispersion enclosed within $R_{\Delta}$.[^raw]
- **One-dimensional enclosed velocity dispersion:**
  $$\sigma(<r) \equiv \left[\frac{1}{3 N_{\rm p}(r)} \sum_{i=1}^{N_{\rm p}(r)} \sum_{j=1}^{3} \left|v_{i,j} - \bar{v}_j\right|^2\right]^{1/2}$$
  where $N_{\rm p}(<r)$ is the number of particles inside radius $r$, $v_{i,j}$ is the $j$th velocity component of particle $i$, and $\bar{v}_j$ is the mean $j$th velocity component within $r$.[^raw]
- **Self-similar temperature–mass and SZ $Y$ scaling:**
  $$T(<r) \propto \frac{M(<r)}{r} \propto \left[\rho_{\rm t}^{1/2}\,M\right]^{2/3}, \qquad Y(<r) \propto M_{\rm g}(<r)\,T(<r)$$
  where $M_{\rm g}(<r)$ is the enclosed gas mass and $T(<r)$ is the cluster gas temperature.[^raw]
- **Stellar mass–halo mass parameterization:**
  $$M_{\ast}(<R_{\rm 500c}) \propto M_{\rm 500c}^{\alpha}\,(1+z)^{\beta}$$
  where observational fits yield $\alpha = 0.71 \pm 0.04$ and $\beta \approx -0.06 \pm 0.22$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\Delta}$ | Spherical overdensity halo mass within $R_{\Delta}$ | $h^{-1}\,M_{\odot}$ or $M_{\odot}$ |
| $R_{\Delta}$ | Spherical overdensity halo radius | $h^{-1}\,{\rm kpc}$ or physical radius |
| $\rho_{\rm t}(z)$ | Threshold overdensity $\Delta(z)\rho_{\rm ref}(z)$ | mass density |
| $\rho_{\rm c}, \rho_{\rm m}$ | Critical and mean matter density of the universe | mass density |
| $\Delta_{\rm vir}$ | Virial overdensity ($\approx 358$ at $z=0$, $\approx 180$ at $z>2$) | dimensionless (wrt $\rho_{\rm m}$) |
| $\sigma(<r)$ | Averaged 1D velocity dispersion within radius $r$ | ${\rm km\,s^{-1}}$ |
| $f_{\rm pe}$ | Minimum fraction of mass growth due to pseudo-evolution | dimensionless |
| $c_{\rm 500c}, c_{\rm 200c}$ | NFW halo concentration at $\Delta = 500\rho_{\rm c}$ or $200\rho_{\rm c}$ | dimensionless |
| $M_{\ast}(<r)$ | Enclosed stellar mass within radius $r$ | $M_{\odot}$ |
| $f_{\ast}$ | Cluster stellar mass fraction $M_{\ast}(<R_{\rm 500c})/M_{\rm tot}(<R_{\rm 500c})$ | dimensionless |
| $M_{\rm g}(<r)$ | Enclosed intracluster gas mass within radius $r$ | $M_{\odot}$ |
| $T(<r), Y(<r)$ | Enclosed gas temperature and SZ $Y$ parameter | keV / integrated pressure |

## Data, Mocks & Tools Used

- [2LPTic](../entities/2lptic.md) — Generated simulation initial conditions at $z = 49$ using second-order Lagrangian perturbation theory.[^raw]
- [Gadget2](../entities/gadget2.md) — Ran the $1\,h^{-3}\,{\rm Gpc}^3$ dissipationless $\Lambda$CDM $N$-body simulation with $1024^3$ particles.[^raw]
- [Rockstar](../entities/rockstar.md) — Extracted isolated halos and subhalos across 100 simulation snapshots.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Source of X-ray observations for the 12 galaxy clusters used to model $M_{\ast}(<r)$ profiles and $f_{\ast}$ pseudo-evolution.[^raw]

## Entities Mentioned

- [Bolshoi](../entities/bolshoi.md) — Reference simulation whose flat $\Lambda$CDM cosmological parameters ($\Omega_{\rm m}=0.27$, $\sigma_8=0.82$, $h=0.7$) are adopted.[^raw]
- [WMAP](../entities/wmap.md) — WMAP5 and WMAP7 cosmological constraints compatible with the adopted simulation cosmology.[^raw]
- [REXCESS](../entities/rexcess.md) — X-ray cluster survey referenced in the context of cluster mass proxy scaling relations.[^raw]
- [2LPTic](../entities/2lptic.md) — Initial conditions generator.[^raw]
- [Gadget2](../entities/gadget2.md) — $N$-body simulation code.[^raw]
- [Rockstar](../entities/rockstar.md) — Phase-space halo finder.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory providing the 12-cluster sample for stellar-fraction modeling.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivated by using cluster abundance and mass–observable scaling relations to constrain cosmological parameters.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Exponential high-mass end probed by galaxy cluster counts.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Used to model both total mass and stellar mass radial profiles of observed clusters.[^raw]
- [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — Previously shown to be strongly shaped by pseudo-evolution at late times and used to assign $c_{\rm 500c}$ to observed clusters.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Referenced as a direct observational probe of total cluster halo mass.[^raw]
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Referenced as an observable mass proxy whose $Y-M$ relation is expected to be minimally affected by pseudo-evolution.[^raw]
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — Modeled as a central point mass whose concentration drives strong pseudo-evolution in $f_{\ast,\rm cen} \propto M_{\rm 500c}^{-1}$.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Hydrostatic equilibrium equation invoked by analogy to Jeans equilibrium for the $T-M$ relation.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — 30,000-sample MCMC likelihood analysis used to fit slope, offset, and intrinsic scatter in $\log M - \log\sigma$.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Mentioned alongside WMAP5 and Type Ia supernovae in cosmological parameter constraints.[^raw]

## Limitations & Caveats

- The $M-\sigma$ analysis uses a dissipationless dark-matter-only $N$-body simulation and therefore does not include baryonic physics, radiative cooling, or feedback directly in the simulated halo sample.[^raw]
- The minimum pseudo-evolution estimator $f_{\rm pe}$ only provides a lower bound on true pseudo-evolution when physical accretion occurs simultaneously between $z_{\rm i} = 0.5$ and $z_{\rm f} = 0$, because additional matter can accrete into the shell between $R(z_{\rm i})$ and $R(z_{\rm f})$.[^raw]
- The stellar fraction tracks computed for the 12 observed clusters assume static physical stellar and total mass profiles and therefore represent upper limits on the real pseudo-evolution of $f_{\ast}$.[^raw]
- Progenitors were truncated below $M = 10^{13}\,h^{-1}\,M_{\odot}$ ($\approx 140$ particles) to avoid resolution artifacts, and satellite halos whose $R_{\rm 200c}$ overlapped larger halos were excluded from the $M-\sigma$ fits.[^raw]

## Key Figures

- `MSigmaEvo_200c_PEmin_z05_000_025.pdf` — Evolution of cluster-sized halos ($M_{\rm 200c} > 10^{14}\,h^{-1}\,M_{\odot}$) on the $M_{\rm 200c}-\sigma_{\rm 200c}$ plane from $z=0.5$ to $z=0$ for the lowest pseudo-evolution quartile ($0.00 < f_{\rm pe} \leq 0.25$).[^raw]
- `MSigmaEvo_200c_PEmin_z05_025_050.pdf` — Same $M_{\rm 200c}-\sigma_{\rm 200c}$ evolution for halos with $0.25 < f_{\rm pe} \leq 0.50$.[^raw]
- `MSigmaEvo_200c_PEmin_z05_050_075.pdf` — Same $M_{\rm 200c}-\sigma_{\rm 200c}$ evolution for halos with $0.50 < f_{\rm pe} \leq 0.75$.[^raw]
- `MSigmaEvo_200c_PEmin_z05_075_100.pdf` — Same $M_{\rm 200c}-\sigma_{\rm 200c}$ evolution for pseudo-evolution-dominated halos ($0.75 < f_{\rm pe} \leq 1.00$), showing nearly horizontal tracks.[^raw]
- `MSigmaEvo_200m_PEmin_z05_075_100.pdf` — Evolution on the $M-\sigma$ plane for $0.75 < f_{\rm pe} \leq 1.00$ under the $M_{\rm 200m}$ mass definition.[^raw]
- `MSigmaEvo_2500c_PEmin_z05_075_100.pdf` — Evolution on the $M-\sigma$ plane for $0.75 < f_{\rm pe} \leq 1.00$ under the $M_{\rm 2500c}$ mass definition.[^raw]
- `MSigmaEvo_Samples.pdf` — Comparison of normalization, slope, and intrinsic scatter of the $M_{\rm 200c}-\sigma_{\rm 200c}$ relation across the $f_{\rm pe}$ sub-samples listed in Table 1.[^raw]
- `Profile_MR.pdf` — Radial mass profile $M(<r)$ used in interpreting the $M-\sigma$ scaling relation.[^raw]
- `Profile_Sigma.pdf` — Radial velocity dispersion profile $\sigma(<r)$ across cluster radii.[^raw]
- `Profile_SigmaRootRMG.pdf` — Radial profile of the ratio $\sigma(<r)/\sqrt{GM(<r)/r}$ demonstrating near-constancy at intermediate radii.[^raw]
- `SigmaEvo_200c.pdf`, `SigmaEvo_200m.pdf`, `SigmaEvo_2500c.pdf`, `SigmaEvo_vir.pdf` — Evolution of $\sigma$ under the `200c`, `200m`, `2500c`, and `vir` spherical overdensity definitions.[^raw]

[^raw]: Diemer, Benedikt (2013). "On the Evolution of Cluster Scaling Relations." 2013ApJ...779..159D.
