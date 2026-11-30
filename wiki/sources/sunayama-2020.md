---
type: Source
title: "The impact of projection effects on cluster observables: stacked lensing and projected clustering"
description: "Quantifies optical projection effects in mock cluster catalogs, discovering an anisotropic 2-halo boost in stacked weak lensing (up to 1.2x) and projected clustering (up to 1.4x) driven by a ~30% subsample of clusters aligned with line-of-sight filaments."
tags: ["cluster-cosmology", "projection-effects", "weak-lensing", "author-selection"]
author_selection: true
aliases: ["Sunayama2020", "2020MNRAS.496.4468S", "2002.03867"]
bibcode: "2020MNRAS.496.4468S"
arxiv: "2002.03867"
doi: "10.48550/arXiv.2002.03867"
year: 2020
first_author: "Sunayama, Tomomi"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T13:28:04Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020MNRAS.496.4468S"
sources:
  - id: "raw"
    resource: "../../raw/2020MNRAS.496.4468S"
    title: "The impact of projection effects on cluster observables: stacked lensing and projected clustering"
    author: "human:sunayama"
    last_modified: "2020-01-01T00:00:00Z"
---

# Sunayama (2020): The impact of projection effects on cluster observables: stacked lensing and projected clustering

## Summary
Optical galaxy cluster finders identify clusters as overdensities of red-sequence galaxies in photometric surveys, where line-of-sight resolution is limited by photometric redshift uncertainties ($\Delta z \sim 0.02$). As a result, galaxies in unassociated halos along the line of sight are projected onto primary halos and mistaken for true members, an effect known as projection effects. Using mock red-sequence galaxy catalogs constructed from cosmological $N$-body simulations ($2048^3$ particles in $1$ and $2\,h^{-1}\mathrm{Gpc}$ boxes) at $z \approx 0.25$, this paper quantifies how projection effects impact cluster abundance, stacked weak lensing $\Delta\Sigma(R)$, and projected cluster clustering $w_{\rm p}(R)$ across four richness bins ($\lambda \in [20, 30), [30, 40), [40, 55), [55, 200)$).[^raw]

By comparing "observed" clusters identified with a `redMaPPer`-like cylindrical percolation finder ($d_{\rm cyl}^{\max} = 60\,h^{-1}\mathrm{Mpc}$) against "true" halo-matched samples and statistically isotropic predictions from the **Dark Emulator** evaluated with the exact underlying halo mass distribution $P(M)$, the authors isolate selection biases beyond richness scatter. While stacked lensing and clustering agree with isotropic halo-model expectations on small (1-halo) scales ($R \lesssim 1$–$2\,h^{-1}\mathrm{Mpc}$), both observables exhibit unexpected large-scale (2-halo) boosts: up to a factor of $\sim 1.2$ ($\approx 20\%$) in $\Delta\Sigma(R)$ and $\sim 1.4$ ($\approx 40\%$) in $w_{\rm p}(R)$.[^raw]

The authors demonstrate that this large-scale excess arises from an inherent orientation selection bias: optical cluster finders preferentially select clusters embedded within cosmic filaments aligned along the line of sight. Separating the observed sample by true member fraction $f_{\rm true}$ reveals that a minority subsample ($\sim 30\%$) of heavily projected clusters is responsible for the entire large-scale boost, whereas halo triaxiality and halo shapes play only a secondary, correlated role rather than driving the effect.[^raw]

## Key Claims & Measurements
- **Large-scale anisotropic boost in lensing and clustering:** Observed optical clusters show a large-scale (2-halo) boost relative to statistically isotropic Dark Emulator predictions of up to a factor of $\sim 1.2$ ($\approx 20\%$) in stacked lensing $\Delta\Sigma(R)$ and up to a factor of $\sim 1.4$ ($\approx 40\%$) in projected cluster clustering $w_{\rm p}(R)$, while agreeing with isotropic expectations on small 1-halo scales ($R \lesssim 1$–$2\,h^{-1}\mathrm{Mpc}$).[^raw]
- **Scaling of clustering vs. lensing boost:** The fractional boost in projected clustering $w_{\rm p}(R)$ is approximately twice the boost in stacked lensing $\Delta\Sigma(R)$, consistent with an effective boost to the large-scale cluster bias $b_{\rm obs} \approx b_{\rm true}(1 + \delta b)$.[^raw]
- **Minority projected population drives the boost:** Approximately $30\%$ of the observed cluster sample consists of heavily projected systems (identified via true member fraction $f_{\rm true}$), and this minority population is responsible for the observed large-scale boost in both lensing and clustering.[^raw]
- **Simulation & mock parameters:** Simulations use $2048^3$ particles in $1$ and $2\,h^{-1}\mathrm{Gpc}$ boxes (particle mass $1.02$ or $8.16 \times 10^{10}\,h^{-1}M_\odot$) under a flat *Planck* 2015 $\Lambda$CDM cosmology ($\Omega_{\rm m} = 0.3156$, $\sigma_8 = 0.831$, $h = 0.672$, $n_{\rm s} = 0.9645$, $\omega_{\rm b} = 0.02225$, $\omega_{\rm c} = 0.1198$, $\omega_\nu = 0.00064$) at snapshot $z = 0.251$ (close to the SDSS `redMaPPer` mean redshift $z = 0.24$).[^raw]
- **Cluster finder cylinder & richness bins:** The `redMaPPer`-like finder uses a line-of-sight cylinder half-length $d_{\rm cyl}^{\max} = 60\,h^{-1}\mathrm{Mpc}$ (corresponding to $\Delta z = \pm 0.023$ at $z = 0.24$) and radial aperture $R_c(\lambda) = 1.0\,(\lambda/100)^{0.2}\,h^{-1}\mathrm{Mpc}$, evaluated across richness bins $\lambda \in [20, 30), [30, 40), [40, 55), [55, 200)$.[^raw]
- **Secondary role of halo triaxiality:** Comparing fiducial spherical NFW mocks ("NFW") against particle-sampled triaxial mocks ("shape") shows that halo shapes slightly reduce low-richness cluster abundances (by scattering richnesses below $\lambda = 20$ for halos oriented perpendicular to the line of sight), while leaving the underlying primary halo mass distributions, lensing ratios (consistent with unity), and large-scale lensing boost amplitudes nearly identical.[^raw]

## Key Equations & Formalism
- **Cluster number density in observed richness bin $i$:**
  $$\bar{n}_{{\rm c},i} = \int_{\lambda_{{\rm obs},i}}\mathrm{d}\lambda_{\rm obs} \int\mathrm{d}\lambda_{\rm true}\, P(\lambda_{\rm obs}|\lambda_{\rm true}) \int\mathrm{d}M\,\frac{\mathrm{d}n_{\rm h}}{\mathrm{d}M} P(\lambda_{\rm true}|M)$$
  where $\mathrm{d}n_{\rm h}/\mathrm{d}M$ is the halo mass function, $P(\lambda_{\rm true}|M)$ is the true richness-mass relation, and $P(\lambda_{\rm obs}|\lambda_{\rm true})$ encodes projection and measurement scatter.[^raw]
- **Excess surface mass density (stacked weak lensing):**
  $$\Delta\Sigma_i(R) \equiv \langle \Sigma_i \rangle(<R) - \Sigma_i(R) = \frac{2}{R^2}\int_0^R \mathrm{d}R'\,R'\Sigma_i(R') - \Sigma_i(R) = \bar{\rho}_{{\rm m}0}\int\frac{k\,\mathrm{d}k}{2\pi}\,P_{{\rm cm},i}(k)\,J_2(kR)$$
  where $\Sigma_i(R)$ is the projected surface mass density, $\bar{\rho}_{{\rm m}0}$ is the present-day mean matter density, $P_{{\rm cm},i}(k)$ is the cluster-matter power spectrum, and $J_2$ is the second-order Bessel function.[^raw]
- **Projected cluster two-point correlation function:**
  $$w_{{\rm p},ij}(R) = 2\int_0^{\pi_{\rm max}}\mathrm{d}\pi\,\xi_{{\rm cc},ij}\!\left(\sqrt{R^2 + \pi^2}\right)$$
  where $\xi_{{\rm cc},ij}(r)$ is the 3D cluster auto-correlation function between richness bins $i$ and $j$, and $\pi_{\rm max}$ is the line-of-sight integration limit (evaluated at $50, 100, 500\,h^{-1}\mathrm{Mpc}$).[^raw]
- **Iterative optical richness with percolation:**
  $$\lambda = \sum_{j \in \text{galaxies}} p_{{\rm free},j}\,p_{{\rm mem},j}(R_j \mid \lambda)$$
  where $p_{{\rm mem},j}$ is the membership probability within $R_c(\lambda) = 1.0\,(\lambda/100)^{0.2}\,h^{-1}\mathrm{Mpc}$ and $p_{{\rm free},j}$ is the probability that galaxy $j$ has not already been assigned to a higher-ranked cluster.[^raw]
- **Halo inertia tensor for orientation tests:**
  $$I_{ij} = \sum_{p=1}^{N} r_{p,i} r_{p,j}$$
  where $r_p$ is the ellipsoidal coordinate separation of the $p$-th member dark matter particle from the halo center, used to define the halo major axis and $\mu = \cos i$ relative to the line of sight.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda_{\rm obs}$ | Observed optical richness from cylindrical percolation | dimensionless |
| $\lambda_{\rm true}$ | True optical richness from primary host halo members only | dimensionless |
| $M_{200{\rm m}}$ | Spherical overdensity halo mass enclosing $200\bar{\rho}_{{\rm m}0}$ | $h^{-1}M_\odot$ |
| $\Delta\Sigma(R)$ | Excess surface mass density profile | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $\Sigma(R)$ | Projected surface mass density profile | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $w_{\rm p}(R)$ | Projected cluster two-point auto-correlation function | $h^{-1}\mathrm{Mpc}$ |
| $\xi_{\rm cm}(r), \xi_{\rm hm}(r)$ | 3D cluster-matter and halo-matter correlation functions | dimensionless |
| $\xi_{\rm cc}(r), \xi_{\rm hh}(r)$ | 3D cluster-cluster and halo-halo correlation functions | dimensionless |
| $\mathrm{d}n_{\rm h}/\mathrm{d}M$ | Halo mass function | $h^4\,\mathrm{Mpc}^{-3}\,M_\odot^{-1}$ |
| $d_{\rm cyl}^{\max}$ | Line-of-sight cylinder half-length for member selection | $60\,h^{-1}\mathrm{Mpc}$ |
| $R_c(\lambda)$ | Richness-dependent projected cluster aperture radius | $h^{-1}\mathrm{Mpc}$ |
| $\mu = \cos i$ | Cosine of angle between halo major axis and line of sight | dimensionless |

## Data, Mocks & Tools Used
- [Dark Emulator](../entities/dark-emulator.md) — Used to compute statistically isotropic predictions for $\Delta\Sigma(R)$ and $w_{\rm p}(R)$ from the exact underlying halo mass distributions $P(M)$ of the mock cluster samples.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Modeled via a `redMaPPer`-like cylindrical percolation algorithm ($d_{\rm cyl}^{\max} = 60\,h^{-1}\mathrm{Mpc}$) to construct observed cluster catalogs; SDSS DR8 `redMaPPer` serves as the observational benchmark.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — *Planck* 2015 flat $\Lambda$CDM cosmological parameters adopted for the $N$-body simulation suite.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS DR8 red-sequence galaxy clustering/abundance and `redMaPPer` redshift ($z \approx 0.24$–$0.251$) used to calibrate the 5-parameter HOD and mock setup.[^raw]
- Additional simulation/analysis codes used directly in the paper: `Gadget2` (`L-GADGET2`) for $N$-body evolution, `Rockstar` for 6D phase-space halo finding ($M_{200{\rm m}}$), and `CAMB` for the linear matter power spectrum.[^raw]

## Entities Mentioned
- [Dark Emulator](../entities/dark-emulator.md) — Isotropic halo-model emulator benchmark for $\mathrm{d}n/\mathrm{d}M$, $\xi_{\rm hm}$, and $\xi_{\rm hh}$.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Reference optical cluster finder whose cylindrical projection and percolation mechanics are emulated.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Reference DR8 survey for `redMaPPer` redshift, HOD tuning, and prior observational anomalies.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Source of the fiducial flat $\Lambda$CDM cosmological parameters.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Photometric survey cited as a major near-term cluster cosmology experiment.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future wide-field photometric survey cited for cluster cosmology.[^raw]

## Concepts Covered
- [Line-of-sight projection effects](../concepts/projection-effects.md) — Central focus: foreground/background interlopers within $\pm 60\,h^{-1}\mathrm{Mpc}$ up-scatter richness and induce large-scale selection biases.[^raw]
- [Optical cluster selection bias](../concepts/optical-selection-bias.md) — Discovery of the anisotropic 2-halo boost ($\sim 1.2\times$ in $\Delta\Sigma$, $\sim 1.4\times$ in $w_{\rm p}$) caused by preferential selection of clusters in line-of-sight-aligned filaments.[^raw]
- [Stacked cluster weak lensing excess surface mass density (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — Primary lensing observable measured in mocks and compared to isotropic Dark Emulator predictions.[^raw]
- [Optical richness estimator (lambda)](../concepts/cluster-richness.md) — True ($\lambda_{\rm true}$) versus observed ($\lambda_{\rm obs}$) richness definitions and binning.[^raw]
- [Mass-observable / richness-mass scaling relation P(lambda|M,z)](../concepts/mass-richness-relation.md) — Formulated via $P(\lambda_{\rm obs}|\lambda_{\rm true})$ and $P(\lambda_{\rm true}|M)$ and tested for bias/selection effects.[^raw]
- [1-halo + 2-halo + halo-matter correlation model](../concepts/halo-model.md) — Standard isotropic halo-model framework tested against mock observables.[^raw]
- [Halo mass function dn/dM](../concepts/halo-mass-function.md) — Ingredient for modeling cluster number counts $\bar{n}_{{\rm c},i}$ and mass-weighted observables.[^raw]
- [Cluster finder percolation / masking and blending](../concepts/percolation.md) — Iterative $p_{\rm free}$ and $p_{\rm mem}$ assignment in the `redMaPPer`-like finder.[^raw]
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Motivates controlling projection-induced biases in joint abundance, lensing, and clustering analyses.[^raw]
- [Splashback radius](../concepts/splashback-radius.md) — Cited in the introduction as an observable previously shifted in optical cluster samples due to projection effects.[^raw]
- [Halo assembly bias](../concepts/assembly-bias.md) — Discussed in relation to apparent large-scale bias signals in optical clusters and standard isotropic modeling assumptions.[^raw]

## Limitations & Caveats
- **Color-free cylindrical approximation:** The mock cluster finder replaces multi-band red-sequence color modeling with a top-hat line-of-sight cylinder of half-length $d_{\rm cyl}^{\max} = 60\,h^{-1}\mathrm{Mpc}$ at fixed redshift $z = 0.251$, omitting redshift evolution, survey masks, and realistic photometric-redshift tails.[^raw]
- **Simplified galaxy population:** Fiducial mocks populate red-sequence galaxies using a 5-parameter HOD with spherical NFW profiles (and no central miscentering); while Appendix A tests halo triaxiality via dark matter particle sampling, baryonic effects and color-dependent galaxy radial/velocity biases are not modeled.[^raw]
- **Single-species $N$-body treatment:** Simulations evolve a single dark matter particle species (including $\omega_\nu = 0.00064$ only in the initial transfer function) without distinct massive-neutrino particle evolution or hydrodynamical feedback.[^raw]

## Key Figures
- `abundance_shape.pdf` — Compares cluster richness functions and primary halo mass distributions between the fiducial spherical "NFW" mock and the triaxial "shape" mock.[^raw]
- `frac_diff_ratio_shape_nfw.pdf` — Compares fractional differences between measured lensing profiles and Dark Emulator predictions for the "NFW" and "shape" catalogs, showing nearly identical large-scale boosts.[^raw]
- `auto_2D_l20to30.pdf`, `auto_2D_l30to40.pdf`, `auto_2D_l40to55.pdf`, `auto_2D_l55to200.pdf` — 2D cluster clustering measurements across the four richness bins $\lambda \in [20, 30), [30, 40), [40, 55), [55, 200)$.[^raw]
- `Mh_dist.pdf` — Halo mass distributions of the mock cluster samples.[^raw]
- `frac_oriented.pdf`, `frac_oriented_all.pdf` — Distributions/fractions of halo orientation relative to the line of sight.[^raw]

[^raw]: Sunayama, Tomomi (2020). "The impact of projection effects on cluster observables: stacked lensing and projected clustering." 2020MNRAS.496.4468S.
