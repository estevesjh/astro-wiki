---
type: Source
title: "AMICO galaxy clusters in KiDS-DR3: Constraints on cosmological parameters and on the normalisation of the mass-richness relation from clustering"
description: "Cosmological constraints on Omega_m, sigma_8, S_8, and the mass-richness relation normalisation alpha from the redshift-space two-point correlation function of 4934 AMICO galaxy clusters in KiDS-DR3."
tags: ["cluster-cosmology", "cluster-clustering", "kids-dr3", "author-selection"]
author_selection: true
aliases: ["2022A&A...665A.100L", "2203.07398"]
bibcode: "2022A&A...665A.100L"
arxiv: "2203.07398"
doi: "10.1051/0004-6361/202243538"
year: 2022
first_author: "Lesci, G. F."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:19:48Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022A&A...665A.100L"
sources:
  - id: "raw"
    resource: "../../raw/2022A&A...665A.100L"
    title: "AMICO galaxy clusters in KiDS-DR3: Constraints on cosmological parameters and on the normalisation of the mass-richness relation from clustering"
    author: "human:lesci"
    last_modified: "2022-01-01T00:00:00Z"
---

# Lesci (2022): AMICO galaxy clusters in KiDS-DR3: Constraints on cosmological parameters and on the normalisation of the mass-richness relation from clustering

## Summary
This paper presents a cosmological analysis of the monopole of the redshift-space two-point correlation function (2PCF) measured from galaxy clusters detected with the Adaptive Matched Identifier of Clustered Objects (AMICO) algorithm in the Third Data Release of the Kilo-Degree Survey (KiDS-DR3), which covers an effective area of $377\text{ deg}^2$ (out of $438\text{ deg}^2$ total).[^raw] Focusing on 4934 clusters with intrinsic richness $\lambda^* > 15$ (purity $> 97\%$) across two independent photometric redshift bins, $z \in [0.10, 0.30]$ (1019 clusters) and $z \in [0.35, 0.60]$ (3915 clusters), the authors measure the 2PCF in the comoving separation range $r \in [5, 80]\,h^{-1}\text{Mpc}$ using the Landy-Szalay estimator and a random catalogue 30 times larger than the data sample.[^raw]

To compare the measurements against flat $\Lambda$CDM predictions, the 2D redshift-space power spectrum is modelled with linear Kaiser redshift-space distortions, an effective cluster bias derived from the mass-richness scaling relation, and an exponential Gaussian damping factor accounting for photometric redshift uncertainties $\sigma_z$.[^raw] Covariance matrices are estimated directly from the data via jackknife resampling over the survey tiles, and a Markov chain Monte Carlo (MCMC) analysis is performed with `CosmoBolognaLib` V5.3 using Gaussian priors on the mass-richness relation parameters from the joint cluster-counts and weak-lensing analysis of KiDS-DR3 by Lesci et al. (2020), as well as Planck 2018 priors on $\Omega_{\rm b}$, $n_{\rm s}$, and $h$.[^raw]

The resulting constraints on $\Omega_{\rm m}$, $\sigma_8$, and $S_8 \equiv \sigma_8(\Omega_{\rm m}/0.3)^{0.5}$ are consistent within $1\sigma$ with both WMAP and Planck CMB results, as well as with state-of-the-art cluster counts and cosmic shear probes.[^raw] Furthermore, by fixing the cosmological parameters to the Planck 2018 values, the authors demonstrate that cluster clustering alone constrains the normalisation $\alpha$ of the mass-richness scaling relation in agreement within $1\sigma$ with the joint counts and weak-lensing measurement.[^raw]

## Key Claims & Measurements
- **Sample selection and purity:** From the full AMICO KiDS-DR3 catalogue of 7988 clusters down to $S/N = 3.5$ over $z \in [0.10, 0.80]$, restricting to $\lambda^* > 15$ ensures $> 97\%$ purity and yields 4934 clusters in two bins: 1019 in $z \in [0.10, 0.30]$ and 3915 in $z \in [0.35, 0.60]$ (excluding $z \sim 0.32$ where $g$- and $r$-band filter transitions degrade photo-$z$ accuracy).[^raw]
- **Photo-$z$ bias correction:** Cluster photometric redshifts are corrected for the systematic offset $z_{\rm corr} = z - 0.02\,(1 + z)$ calibrated against GAMA spectroscopic redshifts.[^raw]
- **Cosmological parameter constraints:** Assuming flat priors $\Omega_{\rm m} \in [0.09, 1]$ and $\sigma_8 \in [0.4, 1.5]$ and Gaussian priors on the mass-richness relation ($\alpha \sim \mathcal{N}(0.04, 0.04)$, $\beta \sim \mathcal{N}(1.72, 0.08)$, $\gamma \sim \mathcal{N}(-2.37, 0.40)$, $\sigma_{\rm intr,0} \sim \mathcal{N}(0.18, 0.09)$, $\sigma_{\rm intr,\lambda^*} \sim \mathcal{N}(0.11, 0.20)$) and $\sigma_{z,0} \sim \mathcal{N}(0.02, 2\times 10^{-4})$, the MCMC analysis constrains $\Omega_{\rm m}$, $\sigma_8$, and $S_8$ (exact median and $1\sigma$ percentiles are encoded via unexpanded LaTeX macros `\omegam`, `\seight`, `\Seight` in the raw source text).[^raw]
- **Consistency across probes and halo bias models:** The $S_8$ constraint agrees within $1\sigma$ with Planck 2018, WMAP 9-year, KiDS-DR3 counts + weak lensing, SDSS-DR8 (Costanzi et al.), SPT-SZ (Bocquet et al. 2019), DES-Y3 cosmic shear, HSC-Y1, KiDS-DR4, and X-ray CODEX clustering ($S_8 = 0.85^{+0.10}_{-0.08}$).[^raw] Repeating the analysis with the Sheth, Mo & Tormen (SMT) halo bias model yields $S_8 = 0.79^{+0.08}_{-0.08}$, consistent with the fiducial result.[^raw]
- **Mass-richness normalisation from clustering:** Fixing cosmological parameters to Planck 2018 (TT, TE, EE+lowE) and adopting a flat prior on $\alpha$ yields a constraint on $\alpha$ (encoded via `\ascal` in the raw source text) that agrees within $1\sigma$ with the joint cluster-counts and weak-lensing measurement.[^raw]

## Key Equations & Formalism
- **Intrinsic richness $\lambda^*$:**
  $$\lambda^*_j=\sum\limits_{i=1}^{N_{\rm gal}} P_i(j)\;\;\;\;\text{with}\;\;\;\;\begin{cases}m_i<m^*(z_j)+1.5 \\ R_i(j)<{R_{\rm max}(z_j)}\end{cases}$$
  where $P_i(j)$ is the AMICO membership probability of galaxy $i$ in detection $j$, $m^*(z_j)$ is the Schechter characteristic magnitude at cluster redshift $z_j$, and $R_{\rm max}(z_j)$ is the radius enclosing $M_{200} = 10^{14}\,h^{-1}M_\odot$ relative to the critical density.[^raw]
- **Landy-Szalay 2PCF estimator:**
  $$\xi_{LS}(r) = \frac{N_{RR}}{N_{DD}}\frac{DD(r)}{RR(r)} - 2\frac{N_{RR}}{N_{DR}}\frac{DR(r)}{RR(r)}+1$$
  where $DD(r)$, $RR(r)$, and $DR(r)$ are data-data, random-random, and data-random pair counts in separation bin $r \pm \Delta r$, normalised by total pair counts $N_{DD}$, $N_{RR}$, and $N_{DR}$.[^raw]
- **Redshift-space 2D power spectrum with photo-$z$ damping:**
  $$P(k,\mu)=P_{\rm DM}(k)\left( b_{\rm eff}+ f \mu^2\right)^2 \, \exp \left( -k^2\, \mu^2 \, \sigma^2\right)$$
  where $P_{\rm DM}(k)$ is the dark matter power spectrum, $b_{\rm eff}$ is the effective cluster bias, $f$ is the linear growth rate, $\mu$ is the cosine of the angle to the line of sight, and $\sigma$ parameterises the photo-$z$ damping scale controlled by $\sigma_{z,0}$.[^raw]
- **Gaussian likelihood and jackknife covariance:**
  $$\mathscr{L} \propto \exp(-\chi^2/2), \qquad C_{i,\,j}= \frac{N_{\rm sub}-1}{N_{\rm sub}}\sum_{k=1}^{N}\left( \xi_i^k - \bar{\xi}_i \right)\left( \xi_j^k - \bar{\xi}_j \right)$$
  where $\xi_i^k$ is the 2PCF in separation bin $i$ for jackknife subsample $k$ (defined by survey tiles) and $N_{\rm sub}$ is the number of resamplings.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda^*$ | AMICO intrinsic cluster richness | dimensionless |
| $P_i(j)$ | Membership probability of galaxy $i$ in cluster $j$ | dimensionless |
| $R_{\rm max}(z_j)$ | Radius enclosing $M_{200} = 10^{14}\,h^{-1}M_\odot$ | comoving/physical length |
| $z_{\rm corr}$ | Bias-corrected photometric redshift, $z - 0.02(1+z)$ | dimensionless |
| $\xi_{LS}(r)$ | Landy-Szalay two-point correlation function monopole | dimensionless |
| $P(k,\mu)$ | Redshift-space 2D cluster power spectrum | $(h^{-1}\text{Mpc})^3$ |
| $b_{\rm eff}$ | Effective linear bias of the cluster sample | dimensionless |
| $f$ | Linear growth rate | dimensionless |
| $\sigma_{z,0}$ | Photo-$z$ error parameter entering power-spectrum damping | dimensionless |
| $\Omega_{\rm m}$ | Total matter density parameter | dimensionless |
| $\sigma_8$ | RMS matter density fluctuation amplitude at $8\,h^{-1}\text{Mpc}$ | dimensionless |
| $S_8$ | Cluster normalisation parameter, $\sigma_8(\Omega_{\rm m}/0.3)^{0.5}$ | dimensionless |
| $\alpha, \beta, \gamma$ | Normalisation, slope, and redshift evolution of mass-richness relation | dimensionless |
| $\sigma_{\rm intr,0}, \sigma_{\rm intr,\lambda^*}$ | Normalisation and $\lambda^*$ evolution of intrinsic scatter | dimensionless |

## Data, Mocks & Tools Used
- [KiDS-DR3](../entities/kids-dr3.md) — Primary $u, g, r, i$ photometric galaxy survey ($377\text{ deg}^2$ effective area) from which the cluster catalogue is constructed.[^raw]
- [AMICO](../entities/amico.md) — Optimal matched-filter cluster finder used to detect 7988 galaxy clusters and compute intrinsic richness $\lambda^*$.[^raw]
- **CosmoBolognaLib** (`entities/cosmobolognalib`, candidate) — C++/Python numerical library (`V5.3`) used for both 2PCF measurements and MCMC Bayesian inference.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Reference flat $\Lambda$CDM cosmology (Planck 2018 TT, TE, EE+lowE) for coordinate conversion, priors on $\Omega_{\rm b}$, $n_{\rm s}$, $h$, and fixed-cosmology $\alpha$ inference.[^raw]

## Entities Mentioned
- [KiDS-DR3](../entities/kids-dr3.md) — Survey providing the photometric galaxy and cluster sample.[^raw]
- [AMICO](../entities/amico.md) — Matched-filter cluster detection algorithm.[^raw]
- **CosmoBolognaLib** (`entities/cosmobolognalib`, candidate) — Software library used for clustering measurements and MCMC sampling.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Reference CMB cosmology and comparison $S_8$ posterior.[^raw]
- [WMAP](../entities/wmap.md) — Nine-year CMB results used for $S_8$ and $\Omega_{\rm m}$–$\sigma_8$ comparison.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Ongoing optical survey and [DES Year 3](../entities/des-y3.md) cosmic shear comparison.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS-DR8 cluster counts comparison.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — $2500\text{ deg}^2$ SZ cluster counts comparison.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Forthcoming wide-field optical survey.[^raw]
- [Euclid](../entities/euclid.md) — Space mission that officially adopted AMICO for cluster identification.[^raw]
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — Forthcoming X-ray cluster survey.[^raw]
- **HSC-Y1** (`entities/hsc-y1`, candidate) — Cosmic shear $S_8$ comparison.[^raw]
- **CODEX** (`entities/codex`, candidate) — X-ray cluster autocorrelation $S_8$ comparison.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Constraining $\Omega_{\rm m}$, $\sigma_8$, and $S_8$ from cluster clustering.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — AMICO intrinsic richness $\lambda^*$ defined as the sum of membership probabilities.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Scaling relation linking $\lambda^*$ to halo mass, used to compute $b_{\rm eff}$ and constrain $\alpha$.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Underlies the theoretical abundance and effective bias predictions.[^raw]
- **Halo Bias** (`concepts/halo-bias`, candidate) — Effective linear cluster bias $b_{\rm eff}$ (including Sheth-Mo-Tormen cross-check).[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Linear Kaiser $f\mu^2$ term combined with photo-$z$ damping in $P(k,\mu)$.[^raw]
- **Photometric Redshift Errors** (`concepts/photometric-redshift-errors`, candidate) — Damping of the 2PCF along the line of sight parameterised by $\sigma_{z,0}$, plus $z_{\rm corr}$ bias correction.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Comparison of $S_8$ with Planck, WMAP, cosmic shear, and cluster counts.[^raw]
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Source of the Gaussian priors on the mass-richness relation from KiDS-DR3 counts + weak lensing.[^raw]

## Limitations & Caveats
- **Photo-$z$ degradation near $z \sim 0.32$:** Filter transmission shapes in $g$ and $r$ cause larger, harder-to-model photo-$z$ errors around $z \sim 0.32$, requiring the exclusion of $z \in (0.30, 0.35)$ and splitting into two separate redshift bins.[^raw]
- **Radial scale bounds:** The 2PCF is restricted to $r \in [5, 80]\,h^{-1}\text{Mpc}$ because cluster finite size suppresses smaller scales and large statistical errors dominate beyond $80\,h^{-1}\text{Mpc}$.[^raw]
- **Dependence on external mass-richness priors:** Clustering alone does not break the degeneracy between cosmology and the scaling relation; informative Gaussian priors from weak lensing and counts (or fixed Planck cosmology when fitting $\alpha$) are required, and nuisance parameters ($\alpha, \beta, \gamma, \sigma_{\rm intr,0}, \sigma_{\rm intr,\lambda^*}, \sigma_{z,0}, \Omega_{\rm b}, n_{\rm s}, h$) are not individually constrained in the joint cosmological fit.[^raw]
- **Survey area:** The $377\text{ deg}^2$ effective area of KiDS-DR3 limits statistical precision compared to KiDS-DR4 ($\sim 1000\text{ deg}^2$ with VIKING near-IR photometry).[^raw]

## Key Figures
- `Nz.pdf` — Redshift distribution of $\lambda^* > 15$ AMICO KiDS-DR3 clusters after photo-$z$ bias correction, showing excluded redshift ranges.[^raw]
- `Nlambda.pdf` — Intrinsic richness $\lambda^*$ distributions in the two analysis bins, $z \in [0.10, 0.30]$ and $z \in [0.35, 0.60]$.[^raw]
- `measure.pdf` — Measured redshift-space 2PCF monopole over $s \in [5, 80]\,h^{-1}\text{Mpc}$ in both redshift bins compared to the 68% posterior band, Planck 2018, and WMAP models.[^raw]
- `S8_cmb.pdf` — Marginalised $S_8$ posterior from AMICO KiDS-DR3 cluster clustering compared to WMAP and Planck 2018.[^raw]
- `2Dposterior_cosmo.pdf` — 2D cosmological parameter constraints in the $\Omega_{\rm m}$–$\sigma_8$ plane compared to WMAP and Planck 2018 (present in raw figure set).[^raw]
- `S8_all.pdf` — Comparison of the $S_8$ constraint against KiDS-DR3 counts + weak lensing, Planck, WMAP, SDSS-DR8, SPT-SZ, DES-Y3, HSC-Y1, and KiDS-DR4.[^raw]
- `alpha.pdf` — Posterior on the mass-richness relation normalisation $\alpha$ at fixed Planck cosmology compared to the joint counts + weak-lensing constraint.[^raw]

[^raw]: Lesci, G. F. (2022). "AMICO galaxy clusters in KiDS-DR3: Constraints on cosmological parameters and on the normalisation of the mass-richness relation from clustering." 2022A&A...665A.100L.
