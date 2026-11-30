---
type: Source
title: "Galaxy cluster mass estimation from stacked spectroscopic analysis"
description: "Uses N-body lightcone simulations and membership-matched bipartite graphs to validate stacked pairwise spectroscopic mass estimation for redMaPPer clusters and calibrates the SDSS redMaPPer mass-richness relation at z=0.2."
tags: ["cluster-cosmology", "mass-richness-relation", "spectroscopic-mass"]
aliases: ["2016MNRAS.460.3900F", "1601.05773"]
bibcode: "2016MNRAS.460.3900F"
arxiv: "1601.05773"
doi: "10.48550/arXiv.1601.05773"
year: 2016
first_author: "Farahi, Arya"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:03:42Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016MNRAS.460.3900F"
sources:
  - id: "raw"
    resource: "../../raw/2016MNRAS.460.3900F"
    title: "Galaxy cluster mass estimation from stacked spectroscopic analysis"
    author: "human:farahi"
    last_modified: "2016-01-01T00:00:00Z"
---

# Farahi (2016): Galaxy cluster mass estimation from stacked spectroscopic analysis

## Summary

This paper investigates how optically selected galaxy clusters identified by the [redMaPPer](../entities/redmapper.md) algorithm map onto the underlying three-dimensional dark matter halo population, and evaluates the accuracy of mean dynamical cluster masses inferred from stacked central--satellite pairwise spectroscopy.[^raw] Using a $10,000\ \mathrm{deg}^2$ synthetic galaxy catalog from the **Aardvark** (`entities/aardvark`, candidate) N-body lightcone simulations populated with ADDGALS galaxies, the authors construct bipartite graphs linking clusters and halos weighted by fractional joint galaxy membership ("strength").[^raw]

Decomposing the stacked pairwise line-of-sight velocity probability density function (PDF) into individual halo contributions shows that the top-ranked matched halo accounts for roughly $60\%$ of the stacked signal, while secondary and projected halos contribute the remainder.[^raw] Converting the stacked velocity dispersion normalization to halo mass via the dark matter virial scaling relation of Evrard et al. (2008) recovers the log-mean membership-matched halo mass $M_{200c}$ to within a few percent (better than one percent in the direct calibration comparison).[^raw]

Applying this calibration along with corrections for cluster miscentering and galaxy velocity bias to the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) [redMaPPer](../entities/redmapper.md) stacked spectroscopic measurements of Rozo et al. (2015, RMIV), the authors infer the log-mean matched halo mass scaling at $z_p = 0.2$ for $\lambda > 20$ clusters.[^raw] The resulting mass error budget is overwhelmingly dominated by systematic uncertainty in the velocity bias of satellite galaxies.[^raw]

## Key Claims & Measurements

- **Simulation & spectroscopic sample size:** The Aardvark [redMaPPer](../entities/redmapper.md) catalog ($\lambda > 20$, $0.1 \le z \le 0.3$ over $10,400\ \mathrm{deg}^2$) contains $3927$ clusters, $134,464$ spectroscopic galaxies ($m_i < 19$), and $130,537$ central--satellite pairs (`ALL`), with a correctly centered subsample (`CEN`) of $2294$ clusters, $78,794$ galaxies, and $76,500$ pairs.[^raw]
- **Cluster counts vs. SDSS:** The number of $\lambda > 20$ clusters in Aardvark is $\sim 24\%$ lower than the $4522$ clusters in the SDSS DR8 [redMaPPer](../entities/redmapper.md) v5.10 catalog, attributed to lower central galaxy density inside $\sim 150\ \mathrm{kpc}$ of massive Aardvark halos and Aardvark's lower $\Omega_m = 0.23$.[^raw]
- **Halo membership decomposition:** In the main Gaussian velocity component, the top-ranked matched halo contributes an average of $62\%$ of pairs in the `CEN` sample ($58\%$ in `ALL`), the second-ranked halo contributes $\sim 10\%$, the third $\sim 5\%$, and remaining halos $\sim 20\%$.[^raw]
- **Exclusive vs. shared halo matching:** Out of $3927$ Aardvark [redMaPPer](../entities/redmapper.md) clusters, only $38$ clusters share a top-ranked halo (mapping to $19$ halos).[^raw]
- **Miscentering correction for SDSS:** Assuming a correctly centered fraction $f_{\mathrm{cen}} = 0.85 \pm 0.05$ for SDSS [redMaPPer](../entities/redmapper.md) clusters ($\lambda > 20$) yields a $\sim 3\%$ correction to the RMIV pairwise velocity normalization, giving $\sigma_{p,{\rm RMIV,CEN}} = 582 \pm 8\ \mathrm{km\,s^{-1}}$ (while the miscentering correction to the richness slope $\alpha$ is $< 0.01$).[^raw]
- **Velocity bias correction:** Adopting Guo et al. (2015) velocity bias factors $\alpha_{\mathrm{c}} = 0.30 \pm 0.05$ (centrals) and $\alpha_{\mathrm{s}} = 1.05 \pm 0.08$ (satellites) yields $(\alpha_{\mathrm{s}}^2 + \alpha_{\mathrm{c}}^2)^{-1/2} = 0.92 \pm 0.07$ and a dark matter velocity dispersion $\sigma_{p,{\rm RMIV,DM}} = 535 \pm 41\ \mathrm{km\,s^{-1}}$ at $\lambda_p = 30, z_p = 0.2$.[^raw]
- **SDSS redMaPPer mass-richness constraint:** Assuming $\Omega_m = 0.3$, $\Omega_\Lambda = 0.7$, $h = 0.7$, the log-mean matched halo mass at $\lambda_p = 30, z_p = 0.2$ is $M_\sigma(\lambda_p=30, z_p=0.2) = (1.56 \pm 0.35) \times 10^{14}\,M_\odot$, corresponding to $\pi = 0.44 \pm 0.22$ and slope $\alpha_m = 1.31 \pm 0.06_{\mathrm{stat}} \pm 0.13_{\mathrm{sys}}$ (including a $0.10$ systematic difference between the richness slopes of $M_\sigma(\lambda)$ and log-mean matched mass).[^raw]
- **Error budget:** Of the $22\%$ total uncertainty on the mass normalization, $21.5\%$ comes from galaxy velocity bias systematics (predominantly $\alpha_{\mathrm{s}}$), $2.6\%$ from miscentering, and $3.2\%$ from statistical uncertainties in stacked pairwise velocities and virial calibration; variance in halo velocity dispersion at fixed richness is negligible up to $\sigma_{\ln\sigma} = 0.5$ ($1.5$ scatter in $\ln M$).[^raw]

## Key Equations & Formalism

- **Optical richness** as the sum of [redMaPPer](../entities/redmapper.md) membership probabilities over cluster member galaxies $G_\alpha$:
  $$\lambda_{\alpha} = \sum_{n \in G_{\alpha}} P_{\mathrm{mem},\alpha}(n)$$
  where $P_{\mathrm{mem},\alpha}(n)$ is the photometric probability that galaxy $n$ belongs to cluster $\alpha$.[^raw]
- **Cluster--halo membership strength** defining bipartite graph edge weights between cluster $\alpha$ and halo $i$:
  $$S_{\alpha,i} = \frac{1}{\lambda_{\alpha}} \sum_{n \in G_{\alpha}} P_{\mathrm{mem},\alpha}(n)\,P_{\mathrm{halo},i}(n)$$
  where $P_{\mathrm{halo},i}(n) \in \{0,1\}$ indicates whether galaxy $n$ belongs to halo $i$ within $R_{200c}$ (with $S_{\alpha,i} \in [0,1]$).[^raw]
- **Dark matter velocity dispersion** recovered from the miscentering-corrected central--satellite pairwise velocity dispersion:
  $$\sigma_{p,{\rm RMIV,DM}} = \frac{\sigma_{p,{\rm RMIV,CEN}}}{(\alpha_{\rm s}^2 + \alpha_{\rm c}^2)^{1/2}}$$
  where $\alpha_{\mathrm{s}}$ and $\alpha_{\mathrm{c}}$ are the satellite and central galaxy velocity bias factors, respectively.[^raw]
- **Log-mean matched halo mass--richness relation** at pivot richness $\lambda_p = 30$ and redshift $z_p = 0.2$:
  $$\langle \ln(M_{200c} / 10^{14}\,M_\odot) \mid \lambda, z_p=0.2 \rangle = \pi + \alpha_m \ln(\lambda / 30)$$
  with $\pi = 0.44 \pm 0.22$ and $\alpha_m = 1.31 \pm 0.06_{\mathrm{stat}} \pm 0.13_{\mathrm{sys}}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Cluster optical richness (sum of membership probabilities) | dimensionless |
| $P_{\mathrm{mem},\alpha}(n)$ | Photometric probability that galaxy $n$ is a member of cluster $\alpha$ | dimensionless ($[0,1]$) |
| $P_{\mathrm{halo},i}(n)$ | Boolean halo membership indicator for galaxy $n$ in halo $i$ | dimensionless ($\{0,1\}$) |
| $S_{\alpha,i}$ | Membership strength (fraction of cluster $\alpha$ richness from halo $i$) | dimensionless ($[0,1]$) |
| $M_{200c}$ | Halo mass within a sphere of mean density $200\rho_c(z)$ | $M_\odot$ (or $h^{-1}M_\odot$) |
| $R_{200c}$ | Halo spherical overdensity radius enclosing $200\rho_c(z)$ | $\mathrm{Mpc}$ (or $h^{-1}\mathrm{Mpc}$) |
| $M_\sigma(\lambda, z)$ | Mean dynamical cluster mass from stacked pairwise spectroscopy | $M_\odot$ |
| $\sigma_p(\lambda, z)$ | Stacked central--satellite pairwise line-of-sight velocity dispersion | $\mathrm{km\,s^{-1}}$ |
| $f_{\mathrm{cen}}$ | Fraction of correctly centered clusters | dimensionless |
| $\alpha_{\mathrm{c}}$ | Central galaxy velocity bias factor | dimensionless |
| $\alpha_{\mathrm{s}}$ | Satellite galaxy velocity bias factor | dimensionless |
| $\pi$ | Log-mean mass normalization at $\lambda_p=30, z_p=0.2$ | dimensionless |
| $\alpha_m$ | Power-law slope of log-mean halo mass with richness $\lambda$ | dimensionless |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS DR8 [redMaPPer](../entities/redmapper.md) v5.10 cluster catalog ($4522$ clusters) and RMIV stacked spectroscopic measurements.[^raw]
- [GAMA](../entities/gama.md) — Referenced for magnitude-limit context ($m_i < 19$ lies between SDSS and GAMA spectroscopic limits used by RMIV).[^raw]
- **Aardvark** (`entities/aardvark`, candidate) — Suite of three Gadget N-body volumes ($1.05, 2.6, 4.0\ h^{-1}\mathrm{Gpc}$) concatenated into a $10,000\ \mathrm{deg}^2$ lightcone ($\Omega_m=0.23, \Omega_\Lambda=0.77, \sigma_8=0.83, h=0.73$) populated with ADDGALS galaxies.[^raw]
- [Bolshoi](../entities/bolshoi.md) — Higher-resolution N-body simulation with Hearin & Watson (2013) galaxy catalogs used in Appendix A to test robustness to intrinsic HOD slope and scatter.[^raw]
- [Rockstar](../entities/rockstar.md) — Halo finder used to identify dark matter halos in the Aardvark simulations.[^raw]
- [redMaPPer](../entities/redmapper.md) — Red-sequence matched-filter cluster finder (v6.3.3 run on Aardvark; v5.10 on SDSS DR8).[^raw]
- [emcee](../entities/emcee.md) — Affine-invariant MCMC sampler used for parameter estimation.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary observational cluster and spectroscopic dataset.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Target multi-color photometric survey motivating [redMaPPer](../entities/redmapper.md) methodology.[^raw]
- [Planck](../entities/planck.md) — Referenced for multiwavelength Sunyaev--Zel'dovich comparisons with SDSS [redMaPPer](../entities/redmapper.md).[^raw]
- [GAMA](../entities/gama.md) — Spectroscopic survey setting the bright end of RMIV magnitude limits.[^raw]
- [redMaPPer](../entities/redmapper.md) — Photometric cluster finding algorithm evaluated in this study.[^raw]
- [Rockstar](../entities/rockstar.md) — 6D phase-space halo finder used on Aardvark.[^raw]
- [emcee](../entities/emcee.md) — MCMC inference package used in the analysis.[^raw]
- **Aardvark** (`entities/aardvark`, candidate) — Primary simulated lightcone galaxy catalog.[^raw]
- [Millennium](../entities/millennium.md) — Simulation for which the lightweight Gadget code used in Aardvark was developed.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivates accurate halo mass calibration for cluster count cosmology.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Probabilistic [redMaPPer](../entities/redmapper.md) richness $\lambda$ decomposed into halo contributions.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Calibrates $\langle\ln M_{200c}\mid\lambda\rangle$ at $z_p=0.2$ for SDSS [redMaPPer](../entities/redmapper.md) clusters.[^raw]
- [Miscentering](../concepts/miscentering.md) — Quantifies how miscentered fractions $f_{\mathrm{cen}}$ bias pairwise velocity dispersion normalization and corrects SDSS RMIV.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Quantifies line-of-sight halo blending and non-top-ranked halo contributions to stacked velocity PDFs.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Required ingredient convolved with mass-observable likelihoods for cluster counts.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Compares ADDGALS effective HOD slope ($\alpha \sim 0.8$) against Bolshoi ($\alpha \sim 1.0$).[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Peculiar velocities blending halos in redshift space and Guo et al. (2015) redshift-space clustering velocity bias constraints.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Contrasted with color-based red-sequence cluster finding in the introduction.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Proposed in the conclusion as a complementary mass calibration probe to invert and constrain galaxy velocity bias.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC parameter fitting performed with [emcee](../entities/emcee.md).[^raw]

## Limitations & Caveats

- **Dominant velocity bias systematic:** Uncertainty in satellite galaxy velocity bias ($\alpha_{\mathrm{s}} = 1.05 \pm 0.08$) accounts for $21.5\%$ of the $22\%$ uncertainty on the mass normalization, since $\delta\ln M \approx 3\,\delta\ln\alpha_{\mathrm{s}}$; achieving $10\%$ mass precision requires knowing $\alpha_{\mathrm{s}}$ to $\sim 3\%$.[^raw]
- **Aardvark inner-halo galaxy deficit and cosmology:** ADDGALS smoothing underpopulates the inner $\sim 100$--$150\ \mathrm{kpc}$ of massive halos, increasing miscentering in Aardvark relative to SDSS, and Aardvark uses a lower matter density ($\Omega_m = 0.23$) than current observational constraints.[^raw]
- **Fixed-redshift pivot:** Due to weak constraints on redshift evolution in the SDSS spectroscopic sample, the mass--richness scaling is evaluated only at the pivot redshift $z_p = 0.2$.[^raw]
- **Slope mismatch systematic:** The richness slope of $M_\sigma(\lambda)$ differs by $0.10$ from the slope of the log-mean membership-matched mass, which is folded into the quoted systematic error on $\alpha_m$.[^raw]
- **Non-exclusive halo mapping:** Two clusters can map to the same top-ranked halo ($38$ of $3927$ clusters in Aardvark), and $13\%$ of $m_i < 19$ ADDGALS galaxies reside outside $R_{200c}$ of any resolved halo.[^raw]

## Key Figures

- `colMag-diag-Aardvark.pdf` — Color--magnitude diagram ($g-r$ vs. $m_r$) for Aardvark galaxies in halos with $M_{200c} > 10^{14}\ h^{-1}M_\odot$ at $0.19 < z < 0.21$, showing the red-sequence ridge-line.[^raw]
- `N-z-lam-Aardvark-SDSS.pdf` — Differential sky number counts $\mathrm{d}n/\mathrm{d}z$ per $10,000\ \mathrm{deg}^2$ for $\lambda > 20$ and $\lambda > 80$ comparing Aardvark (RMv6.3.3) and SDSS DR8 (RMv5.10).[^raw]
- `fcen_issue.pdf` — Dependence of stacked pairwise velocity PDF parameters on the correctly centered cluster fraction $f_{\mathrm{cen}}$.[^raw]
- `contour-scaling.pdf` — Mass--richness scaling contour comparison from the calibration analysis (file present in `raw/`).[^raw]
- `lam-M200-calib.pdf` — Richness--$M_{200c}$ calibration plot (file present in `raw/`).[^raw]
- `fig_2.pdf` — Additional analysis figure (file present in `raw/`).[^raw]
- `velocity-dis-best-fit-Aardvark-CS1.pdf` — Best-fit pairwise velocity distribution for the Aardvark sample (file present in `raw/`).[^raw]
- `velocity-dis-best-fit-Aardvark-CS1-h1.pdf` — Top-ranked halo (`h1`) pairwise velocity contribution in Aardvark (file present in `raw/`).[^raw]
- `velocity-dis-best-fit-Aardvark-CS1-projected.pdf` — Projected (non-top-ranked) halo pairwise velocity contribution in Aardvark (file present in `raw/`).[^raw]
- `velocity-dis-best-fit-bolshoi.pdf` — Best-fit pairwise velocity distribution for the Bolshoi robustness test (file present in `raw/`).[^raw]
- `velocity-dis-best-fit-h1-bolshoi.pdf` — Top-ranked halo (`h1`) pairwise velocity contribution in the Bolshoi robustness test (file present in `raw/`).[^raw]

[^raw]: Farahi, Arya (2016). "Galaxy cluster mass estimation from stacked spectroscopic analysis." 2016MNRAS.460.3900F.
