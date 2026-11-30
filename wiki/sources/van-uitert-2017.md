---
type: Source
title: "Intrinsic alignment of redMaPPer clusters: cluster shape-matter density correlation"
description: "Measures the intrinsic alignment of SDSS-DR8 redMaPPer galaxy cluster shapes with the matter density field across nine redshift and richness bins, establishing a smooth mass-dependent continuation from luminous red galaxies."
tags: ["cluster-cosmology", "intrinsic-alignments", "large-scale-structure"]
aliases: ["2017MNRAS.468.4502V", "1701.02307"]
bibcode: "2017MNRAS.468.4502V"
arxiv: "1701.02307"
doi: "10.1093/mnras/stx756"
year: 2017
first_author: "van Uitert, Edo"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:05:07Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017MNRAS.468.4502V"
sources:
  - id: "raw"
    resource: "../../raw/2017MNRAS.468.4502V"
    title: "Intrinsic alignment of redMaPPer clusters: cluster shape-matter density correlation"
    author: "human:van-uitert"
    last_modified: "2017-01-01T00:00:00Z"
---

# van Uitert (2017): Intrinsic alignment of redMaPPer clusters: cluster shape-matter density correlation

## Summary

This paper measures the intrinsic alignment (IA) between the shapes of galaxy clusters—traced by the projected spatial distribution of their member galaxies—and the large-scale matter density field—traced by the spatial distribution of the clusters themselves.[^raw] Using the public v6.3 [redMaPPer](../entities/redmapper.md) catalogue from [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR8 containing $26\,111$ clusters (and over $1.7$ million candidate members) up to $z \sim 0.6$, the authors split the sample into three redshift slices and three richness bins per slice.[^raw] A positive projected shape–density correlation $w_{\rm g+}(R_{\rm p})$ is detected in all nine subsamples, demonstrating that galaxy clusters preferentially point toward neighbouring density peaks.[^raw]

To break the degeneracy between the IA amplitude and cluster bias $b_{\rm g}$, the authors fit the projected cluster auto-correlation $w_{\rm gg}(R_{\rm p})$ in each redshift slice with a model including redshift-space distortions, then jointly fit $w_{\rm g+}(R_{\rm p})$ with a generalized linear alignment model parameterized in redshift and richness.[^raw] The results agree with earlier [maxBCG](../entities/maxbcg.md) measurements and resolve a previously reported tension with dark-matter-only $N$-body simulations as a misidentified projection effect.[^raw] Combining the cluster constraints with literature measurements of luminous red galaxies (LRGs) reveals a single, tight log-linear relation between IA amplitude and halo mass $M_{200m}$ spanning more than an order of magnitude in mass, suggesting a shared tidal alignment mechanism despite radial ellipticity gradients and central-to-halo misalignments.[^raw]

## Key Claims & Measurements

- **Sample & Clustering Bias:** Across $26\,111$ [redMaPPer](../entities/redmapper.md) v6.3 clusters in [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR8 ($0.08 < z \leq 0.60$, $\lambda > 19.8$), the effective linear cluster bias constrained from $w_{\rm gg}(R_{\rm p})$ is $b_{\rm g} = 4.22 \pm 0.35$ ($0.08 < z \leq 0.16$), $b_{\rm g} = 4.25_{-0.16}^{+0.15}$ ($0.16 < z \leq 0.35$), and $b_{\rm g} = 4.61 \pm 0.27$ ($0.35 < z \leq 0.60$, measured on the SGC patch only due to large-scale systematics in the NGC).[^raw]
- **Generalized Linear Alignment Fit:** Fitting all nine richness–redshift subsamples simultaneously at pivot redshift $z_0 = 0.3$ and pivot richness $\lambda_0 = 30$ yields $A_{\rm IA}^{\rm gen} = 12.6_{-1.2}^{+1.5}$, redshift slope $\eta = -3.20_{-1.40}^{+1.31}$, and richness slope $\beta = 0.60_{-0.27}^{+0.20}$, providing tentative evidence that cluster IA increases with richness and decreases with redshift.[^raw]
- **Subsample IA Amplitudes ($A_{\rm IA}$):** Individual fits yield $A_{\rm IA} = 16.2 \pm 11.8$, $48.0 \pm 22.0$, and $36.9 \pm 11.2$ at $0.08 < z \leq 0.16$; $10.4 \pm 2.6$, $15.6 \pm 3.0$, and $19.1 \pm 3.2$ at $0.16 < z \leq 0.35$; and $11.0 \pm 3.1$, $10.9 \pm 2.4$, and $15.1 \pm 2.4$ at $0.35 < z \leq 0.60$ (in order of increasing richness bins $19.8<\lambda\le28$, $28<\lambda\le40.5$, $\lambda>40.5$).[^raw]
- **Cluster Ellipticities:** Mean cluster ellipticities measured from $p_{\rm mem} > 0.2$ satellite moments range from $\langle \epsilon_{\rm clus} \rangle = 0.112$ to $0.164$ ($\sim 0.12$ overall), roughly a factor of $\sim 2$ rounder than typical BCGs.[^raw]
- **Continuous Mass–IA Scaling:** Fitting $A_{\rm IA} = B_{\rm IA} \log_{10}(M_{200m}/M_{\rm piv}) + C_{\rm IA}$ with $M_{\rm piv} = 10^{13.8}\,M_\odot/h$ across redMaPPer clusters and LOWZ/SDSS/MegaZ LRGs yields $B_{\rm IA} = 11.5 \pm 1.1$ and $C_{\rm IA} = 6.3 \pm 0.3$ with reduced $\chi^2 = 26.4/(21-2) = 1.4$ ($\chi^2_{\rm red} = 1.2$ when excluding $0.08 < z \leq 0.16$); propagating correlated mass-scaling errors increases parameter uncertainties by $\sim 20\%$.[^raw]
- **Simulation Tension Resolved:** Previous tension between [maxBCG](../entities/maxbcg.md) cluster IA and $N$-body simulations is traced to a misidentified projection effect; once accounted for, observations and dark-matter-only simulations agree.[^raw]

## Key Equations & Formalism

- **Shape–Density Correlation Estimator:**
  $$\widehat{\xi}_{\rm g+}(R_{\rm p},\Pi)=\frac{S_+ D_{\rm d}}{D_{\rm s} D_{\rm d}} - \frac{S_+ R}{D_{\rm s} R}$$
  where $S_+ D_{\rm d}$ and $S_+ R$ are the summed tangential shape–density and shape–random correlations, $D_{\rm s} D_{\rm d}$ and $D_{\rm s} R$ are the corresponding pair counts, $R_{\rm p}$ is the comoving transverse separation, and $\Pi$ is the comoving line-of-sight separation.[^raw]

- **Projected IA Signal & Linear Alignment Model:**
  $$w_{\rm g+}(R_{\rm p}) = -b_{\rm g} \int {\rm d}z \; W(z) \int_0^\infty \frac{{\rm d} k_\perp \; k_\perp}{2\pi} J_2 (k_\perp R_{\rm p}) P_{\delta I}(k_\perp,z)$$
  where $b_{\rm g}$ is the effective linear cluster bias, $W(z)$ is the pair-weighted redshift kernel, $J_2$ is the second-order Bessel function of the first kind, and $P_{\delta I}$ is the matter–IA cross-power spectrum.[^raw]

- **Generalized Richness- and Redshift-Dependent IA Power Spectrum:**
  $$P_{\delta I}(k,z) = -A_{\rm IA}^{\rm gen} C_1 \rho_{\rm crit} \frac{\Omega_{\rm M}}{D(z)} P_\delta(k,z) \left ( \frac{1+z}{1+z_0} \right )^\eta \left ( \frac{\lambda}{\lambda_0} \right )^\beta$$
  where $C_1 \rho_{\rm crit} \approx 0.0134$, $D(z)$ is the growth factor normalized to $D(0)=1$, $P_\delta(k,z)$ is the non-linear matter power spectrum, and $(z_0, \lambda_0) = (0.3, 30)$.[^raw]

- **Satellite-Weighted Cluster Quadrupole Moments & Ellipticity:**
  $$Q_{ij} =\frac{\sum_k (\theta_{i,k}-\theta_{i}^{\rm BCG})(\theta_{j,k}-\theta_{j}^{\rm BCG}) p_{{\rm mem},k}}{\sum_k p_{{\rm mem},k}}, \quad \epsilon_{\rm clus}=\frac{Q_{11}-Q_{22}+2{\rm i}Q_{12}}{Q_{11}+Q_{22}+2\sqrt{Q_{11}Q_{22}-Q_{12}^2}}$$
  where the sum runs over candidate members with $p_{\rm mem} > 0.2$ relative to the most likely BCG position $\theta^{\rm BCG}$.[^raw]

- **Halo Mass–IA Amplitude Scaling:**
  $$A_{\rm IA} = B_{\rm IA} \log_{10}(M_{200m}/M_{\rm piv}) + C_{\rm IA}$$
  where $M_{200m}$ is the halo mass defined at $200$ times the mean matter density and $M_{\rm piv} = 10^{13.8}\,M_\odot/h$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $R_{\rm p}$ | Comoving transverse separation | $\mathrm{Mpc}/h$ |
| $\Pi$ | Comoving line-of-sight separation | $\mathrm{Mpc}/h$ |
| $\widehat{\xi}_{\rm g+}$ | Cluster shape–density 3D correlation estimator | dimensionless |
| $w_{\rm g+}(R_{\rm p})$ | Projected cluster shape–density correlation function | $\mathrm{Mpc}/h$ |
| $w_{\rm gg}(R_{\rm p})$ | Projected cluster auto-correlation function | $\mathrm{Mpc}/h$ |
| $b_{\rm g}$ | Effective linear bias of the cluster density sample | dimensionless |
| $P_{\delta I}(k,z)$ | Matter–intrinsic alignment cross-power spectrum | $(\mathrm{Mpc}/h)^3$ |
| $A_{\rm IA}, A_{\rm IA}^{\rm gen}$ | Linear alignment model amplitude (single-bin / generalized) | dimensionless |
| $\eta$ | Redshift power-law slope of $A_{\rm IA}^{\rm gen}$ around $z_0=0.3$ | dimensionless |
| $\beta$ | Richness power-law slope of $A_{\rm IA}^{\rm gen}$ around $\lambda_0=30$ | dimensionless |
| $\lambda$ | redMaPPer optical cluster richness ($\sum p_{\rm mem}$) | dimensionless |
| $p_{\rm mem}$ | Cluster membership probability of a candidate galaxy | dimensionless |
| $\epsilon_{\rm clus}$ | Complex cluster ellipticity from satellite quadrupole moments | dimensionless |
| $M_{200m}$ | Halo mass within $200\times$ mean matter density | $M_\odot/h$ |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 photometric imaging underlying the cluster and member catalogues.[^raw]
- [redMaPPer](../entities/redmapper.md) — Public v6.3 cluster catalogue ($26\,111$ clusters, $>1.7$ million candidate members) and downsampled random catalogue ($\sim 5\times$ overdensity) with detection-probability weights.[^raw]
- [WMAP](../entities/wmap.md) — WMAP9-consistent fiducial $\Lambda$CDM cosmology ($\Omega_\Lambda=0.73$, $\Omega_{\rm M}=0.27$, $\sigma_8=0.8$, $n_s=1.0$, $h=0.7$).[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary survey dataset (DR8) and SDSS LRG comparison sample.[^raw]
- [redMaPPer](../entities/redmapper.md) — Cluster finder and v6.3 catalogue analysed in this study.[^raw]
- [maxBCG](../entities/maxbcg.md) — Earlier SDSS optical cluster catalogue compared against redMaPPer IA measurements.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — Source of LOWZ and CMASS LRG samples used in the mass–IA comparison.[^raw]
- [WMAP](../entities/wmap.md) — Source of the fiducial WMAP9 cosmological parameters.[^raw]
- [Euclid Mission](../entities/euclid.md) — Upcoming lensing survey motivated by the need for accurate IA models.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming lensing survey motivated by IA mitigation.[^raw]
- [WFIRST](../entities/wfirst.md) — Upcoming lensing survey cited in the IA context.[^raw]

## Concepts Covered

- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Core physical observable: cluster shape–density correlation $w_{\rm g+}$ modeled via the linear alignment model.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — $\lambda$ used to bin the cluster sample and parameterize the IA richness scaling $\beta$.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Used to convert cluster richness (and LRG luminosity) into $M_{200m}$ for the unified $A_{\rm IA}(M_{200m})$ fit.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Accounted for in the $w_{\rm gg}(R_{\rm p})$ clustering model via multipoles $\xi_{\delta\delta,2l}$ and growth rate $f(z)$.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary cosmological probe contaminated by galaxy intrinsic alignments.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Misidentified projection effect shown to explain earlier tension between cluster IA observations and $N$-body simulations.[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Used as cluster centers for satellite quadrupole moments and compared to satellites regarding ellipticity and misalignment.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — 45-patch jackknife covariance matrix with Kaufmann–Hartlap inverse-covariance bias correction.[^raw]

## Limitations & Caveats

- **High-Redshift Incompleteness & NGC Systematics:** The highest redshift bin ($0.35 < z \leq 0.60$) is incomplete at low richness, and its NGC clustering signal $w_{\rm gg}$ exhibits an excess at large scales indicative of systematics, requiring the bias fit to rely solely on the SGC.[^raw]
- **Subsample Averages & Fixed Bias:** Equation (8) uses the mean redshift and mean richness of each subsample rather than integrating over higher-order moments, and $b_{\rm g}$ is held fixed at its best-fitting value during the IA fit (justified because $b_{\rm g}$ errors are subdominant).[^raw]
- **Jackknife Scale Limits & Excluded Area:** Approximately $5\%$ of redMaPPer clusters fall outside the 45 rectangular $16\times16\,\mathrm{deg}$ jackknife patches, and fits are restricted to $6 < R_{\rm p} \leq 30, 60, 120\,\mathrm{Mpc}/h$ (low, intermediate, high $z$) where jackknife errors remain reliable.[^raw]
- **Potential Cluster-Finder Selection Biases:** Because redMaPPer detects clusters in circular apertures and includes interlopers, measured satellite ellipticities could be biased low; hydrodynamical simulations are needed to separate physical halo-shape gradients from measurement and selection systematics.[^raw]
- **Legacy Cosmology & Power Spectrum:** The analysis adopts WMAP9-era cosmological parameters and the Eisenstein & Hu (1998) + Smith et al. (2003) matter power spectrum prescription to ease comparison with earlier literature.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: van Uitert, Edo (2017). "Intrinsic alignment of redMaPPer clusters: cluster shape-matter density correlation." 2017MNRAS.468.4502V.
