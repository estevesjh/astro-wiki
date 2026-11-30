---
type: Source
title: "UNIVERSEMACHINE: The correlation between galaxy growth and dark matter halo assembly from z = 0-10"
description: "Introduces the UniverseMachine empirical model linking individual galaxy star formation rates to host dark matter halo potential well depth, assembly history, and redshift across 0 < z < 10."
tags: ["galaxy-evolution", "galaxy-halo-connection", "empirical-modeling"]
aliases: ["2019MNRAS.488.3143B", "1806.07893"]
bibcode: "2019MNRAS.488.3143B"
arxiv: "1806.07893"
doi: "10.48550/arXiv.1806.07893"
year: 2019
first_author: "Behroozi, Peter"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:16:16Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019MNRAS.488.3143B"
sources:
  - id: "raw"
    resource: "../../raw/2019MNRAS.488.3143B"
    title: "UNIVERSEMACHINE: The correlation between galaxy growth and dark matter halo assembly from z = 0-10"
    author: "human:behroozi"
    last_modified: "2019-01-01T00:00:00Z"
---

# Behroozi (2019): UNIVERSEMACHINE: The correlation between galaxy growth and dark matter halo assembly from z = 0-10

## Summary
Behroozi et al. (2019) present **UniverseMachine**, a flexible empirical modeling framework that self-consistently assigns individual galaxies' star formation rates (SFRs) from their host dark matter haloes' potential well depths ($v_\mathrm{Mpeak}$), assembly histories, and redshifts over $0 < z < 10$.[^raw] Rather than imposing an *a priori* correlation between galaxy growth and a chosen halo assembly proxy, the model applies a parameterized SFR ansatz to dark matter halo merger trees from the *Bolshoi-Planck* simulation, generates mock universes, and uses Markov Chain Monte Carlo (MCMC) sampling to constrain the SFR distribution against a broad compilation of observations.[^raw]

The observational constraints span stellar mass functions ($0 < z < 4$), cosmic and specific SFRs ($0 < z < 10.5$ and $0 < z < 8$), quenched fractions ($0 < z < 3.5$), UV luminosity functions ($4 < z < 10$), newly measured SDSS auto- and cross-correlation functions ($z \sim 0$) and PRIMUS correlation functions ($z \sim 0.5$), primary-galaxy quenched fractions as a function of neighbour density ($z \sim 0$), median UV--stellar mass relations ($4 < z < 8$), and IRX--UV dust relations ($4 < z < 7$).[^raw] At $z > 4$, the authors replace uncertain literature stellar mass functions with newly derived median UV--stellar mass relations from their SED-fitting tool **SEDition** combined with UV luminosity functions and ALMA dust constraints.[^raw]

The model reveals a strong but imperfect correlation between galaxy assembly and halo assembly, shows that quenching correlates strongly with halo mass and decreases with increasing redshift at fixed halo mass, and provides revised stellar mass--halo mass relations for all, quenched, star-forming, central, and satellite galaxies.[^raw] The public data release (DR1) provides the massively parallel ($>10^5$ cores) **UniverseMachine** code, remeasured and renormalized observational datasets, derived galaxy formation constraints, and mock catalogues including lightcones.[^raw]

## Key Claims & Measurements
- Haloes near $M_h \sim 10^{12}\,\mathrm{M}_\odot$ are most efficient ($20\text{--}40\%$) at converting gas into stars at all redshifts.[^raw]
- The stellar mass--halo mass relation does not evolve significantly from $z=0$ to $z \sim 5$, but rises and evolves significantly at $z > 5$.[^raw]
- Adopting *Planck* cosmological parameters ($\Omega_m=0.307$, $\Omega_\Lambda=0.693$, $h=0.678$, $\sigma_8=0.823$, $n_s=0.96$) increases the abundance of low-mass haloes at high redshifts and lowers the inferred stellar mass--halo mass ratio by up to $0.3\,\mathrm{dex}$ at early times compared to *WMAP* cosmologies.[^raw]
- At $z=0$, massive quiescent galaxies reside in higher-mass haloes than massive star-forming galaxies; due to scatter in the stellar mass--halo mass relation, quiescent galaxies are also more massive at fixed halo mass than star-forming galaxies for $M_h > 10^{13}\,\mathrm{M}_\odot$ at $z=0$.[^raw]
- Galaxy quenching is strongly correlated with halo mass, with $\lesssim 1.5\,\mathrm{dex}$ in host halo mass separating largely star-forming populations from largely quenched ones; average quenched fractions at fixed halo mass robustly decrease with increasing redshift.[^raw]
- The correlation between galaxy assembly and halo assembly is strong but not perfect, with a correlation coefficient of $\sim 0.5\text{--}0.6$.[^raw]
- Except in cluster cores where satellites quench rapidly, the difference between the quenched fraction of satellites and centrals never exceeds $35\%$ at fixed stellar mass, and more massive satellites quench faster.[^raw]
- For haloes with $M_h \le 10^{12}\,\mathrm{M}_\odot$, most galaxy stellar mass forms in-situ; low-mass galaxies ($M_\ast < 10^9\,\mathrm{M}_\odot$) are predicted to exhibit $\gtrsim 1\,\mathrm{dex}$ scatter in intrahalo light.[^raw]
- Star-forming and quenched galaxies' star formation histories at fixed stellar mass differ most at $z < 0.5$, with $z=0$ quenched galaxies showing significantly different average histories out to $\sim 3\,\mathrm{Gyr}$ (subject to modeling assumptions).[^raw]

## Key Equations & Formalism
- **Cosmological and halo mass conventions:** The model assumes a flat $\Lambda$CDM cosmology ($\Omega_m = 0.307$, $\Omega_\Lambda = 0.693$, $h = 0.678$, $\sigma_8 = 0.823$, $n_s = 0.96$), a Chabrier (2003) initial mass function, the Bruzual & Charlot (2003) stellar population synthesis model, the Calzetti et al. (2000) dust law, and Bryan & Norman (1998) spherical overdensity halo masses evaluated at peak historical halo mass ($M_\mathrm{peak}$) unless otherwise specified.[^raw]
- **SFR--$v_\mathrm{Mpeak}$ parameterization:** Individual galaxy SFRs are parameterized as a function of host halo maximum circular velocity at peak mass ($v_\mathrm{Mpeak}$), halo assembly history, and redshift $z$, governed by redshift-dependent parameters including the star-forming SFR scatter $\sigma_\mathrm{SF}(z)$, characteristic velocity $V(z)$, characteristic SFR $\epsilon(z)$, faint-end slope $\alpha(z)$, and massive-end slope $\beta(z)$ (the explicit functional forms in Section 3 and Appendix E are not included in the truncated source excerpt).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_\ast$ | Galaxy stellar mass | $\mathrm{M}_\odot$ (Chabrier 2003 IMF) |
| $M_h$ | Host dark matter halo mass | $\mathrm{M}_\odot$ |
| $M_\mathrm{peak}$ | Peak historical halo mass along merger tree | $\mathrm{M}_\odot$ (Bryan & Norman 1998 virial definition) |
| $M_\mathrm{vir}$ | Virial halo mass | $\mathrm{M}_\odot$ |
| $v_\mathrm{max}$ | Maximum circular velocity of a halo | $\mathrm{km\,s^{-1}}$ |
| $v_\mathrm{Mpeak}$ | Halo $v_\mathrm{max}$ at the time of $M_\mathrm{peak}$ | $\mathrm{km\,s^{-1}}$ |
| $\mathrm{SFR}$ | Galaxy star formation rate | $\mathrm{M}_\odot\,\mathrm{yr^{-1}}$ |
| $\mathrm{SSFR}$ | Specific star formation rate ($\mathrm{SFR}/M_\ast$) | $\mathrm{yr^{-1}}$ |
| $f_\mathrm{Q}$ | Quenched galaxy fraction | dimensionless |
| $\sigma_\mathrm{SF}(z)$ | Scatter in SFR for star-forming galaxies | dex |
| $V(z)$ | Characteristic $v_\mathrm{Mpeak}$ in the $\mathrm{SFR}\text{--}v_\mathrm{Mpeak}$ relation | $\mathrm{km\,s^{-1}}$ |
| $\epsilon(z)$ | Characteristic SFR in the $\mathrm{SFR}\text{--}v_\mathrm{Mpeak}$ relation | $\mathrm{M}_\odot\,\mathrm{yr^{-1}}$ |
| $\alpha(z)$ | Faint-end slope of the $\mathrm{SFR}\text{--}v_\mathrm{Mpeak}$ relation | dimensionless |
| $\beta(z)$ | Massive-end slope of the $\mathrm{SFR}\text{--}v_\mathrm{Mpeak}$ relation | dimensionless |

## Data, Mocks & Tools Used
- [Bolshoi](../entities/bolshoi.md) (*Bolshoi-Planck*) — $250\,h^{-1}\,\mathrm{Mpc}$ comoving box with $2048^3$ particles, $1.6 \times 10^8\,h^{-1}\,\mathrm{M}_\odot$ mass resolution, $1\,h^{-1}\,\mathrm{kpc}$ force resolution, and 180 snapshots providing halo properties and merger trees.[^raw]
- [MultiDark](../entities/multidark.md) (*MDPL2*) — $1\,h^{-3}\,\mathrm{Gpc}^3$ simulation with $3840^3$ particles ($2.2 \times 10^9\,\mathrm{M}_\odot$ mass resolution, $5\,h^{-1}\,\mathrm{kpc}$ force resolution) used to compute correlation-function covariance matrices.[^raw]
- [ART](../entities/art.md) — N-body code used to run *Bolshoi-Planck*.[^raw]
- [Rockstar](../entities/rockstar.md) and [Consistent Trees](../entities/consistent-trees.md) — Halo finder and merger tree builder applied to *Bolshoi-Planck* and *MDPL2*.[^raw]
- **UniverseMachine** (`entities/universemachine`, candidate) — Massively parallel ($>10^5$ cores) empirical galaxy-halo modeling code introduced in this paper.[^raw]
- **SEDition** (`entities/sedition`, candidate) — New SED-fitting tool developed to remeasure median UV--stellar mass relations at $z=4\text{--}8$.[^raw]
- [SDSS](../entities/sdss.md) — Source of $z \sim 0$ stellar mass functions, SSFRs, newly measured auto- and cross-correlation functions, and primary-galaxy environmental quenching measurements.[^raw]
- [PRIMUS](../entities/primus.md) — Source of $0 < z < 4$ stellar mass functions and $z \sim 0.5$ quenched/star-forming correlation functions.[^raw]
- **CANDELS** (`entities/candels`, candidate), **UltraVISTA** (`entities/ultravista`, candidate), **ZFOURGE** (`entities/zfourge`, candidate), **3D-HST** (`entities/3d-hst`, candidate), [GAMA](../entities/gama.md), [COSMOS](../entities/cosmos.md) (G10/COSMOS), and **ALMA** (`entities/alma`, candidate) — Observational datasets providing SMFs, CSFRs, SSFRs, quenched fractions, UVLFs, UVSM relations, redshift-error calibrations, and IRX--UV dust constraints.[^raw]

## Entities Mentioned
- [Bolshoi](../entities/bolshoi.md) — Primary dark matter simulation (*Bolshoi-Planck*) for merger trees.[^raw]
- [MultiDark](../entities/multidark.md) — Large-volume simulation (*MDPL2*) for clustering covariance matrices.[^raw]
- [Rockstar](../entities/rockstar.md) — Phase-space halo finder.[^raw]
- [Consistent Trees](../entities/consistent-trees.md) — Merger tree construction code.[^raw]
- [Planck](../entities/planck.md) — Source of the adopted flat $\Lambda$CDM cosmological parameters (*Planck*15).[^raw]
- [WMAP](../entities/wmap.md) — Earlier CMB cosmology compared against *Planck* for high-redshift stellar mass--halo mass ratios.[^raw]
- [SDSS](../entities/sdss.md) — Low-redshift galaxy survey for SMFs, SFRs, clustering, and environmental quenching.[^raw]
- [GAMA](../entities/gama.md) — Spectroscopic and multiwavelength survey used in SFR constraints.[^raw]
- [COSMOS](../entities/cosmos.md) — G10/COSMOS redshift catalogue used to recalibrate PRIMUS redshift errors.[^raw]
- [HSC](../entities/hsc.md) — Hyper Suprime-Cam Subaru Strategic Program noted for future high-redshift clustering and weak lensing tests.[^raw]
- [PRIMUS](../entities/primus.md), **CANDELS** (`entities/candels`, candidate), **UltraVISTA** (`entities/ultravista`, candidate), **ZFOURGE** (`entities/zfourge`, candidate), **3D-HST** (`entities/3d-hst`, candidate), **ALMA** (`entities/alma`, candidate), **HBT+** (`entities/hbt`, candidate) — Surveys and temporal halo finder discussed in constraints and systematics.[^raw]

## Concepts Covered
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Primary $0 < z < 4$ abundance constraint after homogenizing photometry and SPS assumptions.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Halo-mass dependence, redshift evolution of $f_\mathrm{Q}$, central environmental quenching, satellite delay times ($3\text{--}5\,\mathrm{Gyr}$), and rejuvenation.[^raw]
- [Assembly Bias](../concepts/assembly-bias.md) — Correlation between galaxy assembly/quenching and dark matter halo assembly history ($\sim 0.5\text{--}0.6$).[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC sampling of the mock-universe likelihood against multi-epoch observations.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Mock-catalogue covariance matrices for SDSS and PRIMUS clustering.[^raw]
- [Splashback Radius](../concepts/splashback-radius.md) — Noted as a promising future observable to connect with dark matter accretion rates in isolated centrals.[^raw]
- [Intracluster Light](../concepts/intracluster-light.md) — Predicted $\gtrsim 1\,\mathrm{dex}$ scatter in intrahalo light for $M_\ast < 10^9\,\mathrm{M}_\odot$ galaxies.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Unmodeled baryonic effects on halo potential wells and subhalo disruption discussed as a simulation caveat.[^raw]

## Limitations & Caveats
- Subhalo finding introduces orbit-dependent biases in recovered halo properties, and satellite disruption / orphan-galaxy modeling remains a critical uncertainty in dark-matter-only simulations.[^raw]
- Baryonic effects on halo potential wells (such as making haloes less triaxial) are not directly captured in dark-matter-only simulations and may require higher-order statistics such as three-point functions.[^raw]
- Several conclusions depend on modeling assumptions: the broad ($3\text{--}5\,\mathrm{Gyr}$) satellite quenching delay-time distribution, common rejuvenation in $M_\ast \sim 10^{11}\,\mathrm{M}_\odot$ ($M_h \sim 10^{12.5}\,\mathrm{M}_\odot$) centrals if isolated centrals share strong galaxy--halo assembly correlations, and the extent of star formation history differences out to $\sim 3\,\mathrm{Gyr}$ due to large individual galaxy scatter.[^raw]
- High-redshift ($z > 1$) clustering and weak lensing constraints are still limited, leaving the strength of the galaxy--halo assembly correlation at $z > 1$ to be tested by future surveys.[^raw]

## Key Figures
- `sfr_method.pdf` — Visual summary of the method for linking galaxy growth to halo growth (Section 3).[^raw]

[^raw]: Behroozi, Peter (2019). "UNIVERSEMACHINE: The correlation between galaxy growth and dark matter halo assembly from z = 0-10." 2019MNRAS.488.3143B.
