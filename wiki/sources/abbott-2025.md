---
type: Source
title: "Dark energy survey year 3 results: Cosmological constraints from cluster abundances, weak lensing, and galaxy clustering"
description: "Flagship DES Year 3 cluster cosmology analysis combining 16,491 redMaPPer cluster abundances, large-scale weak lensing, and galaxy clustering across 4,143 deg^2 to resolve the DES Y1 cluster tension and constrain S_8 = 0.811^{+0.022}_{-0.020} jointly with DES 3x2pt."
tags: ["cluster-cosmology", "des-y3", "weak-lensing", "author-selection"]
author_selection: true
aliases: ["DESCollab2025", "2025PhRvD.112h3535A", "2503.13632"]
bibcode: "2025PhRvD.112h3535A"
arxiv: "2503.13632"
doi: "10.1103/3dzh-d8f5"
year: 2025
first_author: "Abbott, T. M. C."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:24:05Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025PhRvD.112h3535A"
sources:
  - id: "raw"
    resource: "../../raw/2025PhRvD.112h3535A"
    title: "Dark energy survey year 3 results: Cosmological constraints from cluster abundances, weak lensing, and galaxy clustering"
    author: "human:abbott"
    last_modified: "2025-01-01T00:00:00Z"
---

# Abbott (2025): Dark energy survey year 3 results: Cosmological constraints from cluster abundances, weak lensing, and galaxy clustering

## Summary
This paper presents cosmological constraints from optically selected galaxy clusters using the first three years of observations from the Dark Energy Survey (DES-Y3) across an effective unmasked footprint of $4,143\,\mathrm{deg}^2$.[^raw] The analysis uses a volume-limited catalog of $16,491$ redMaPPer clusters ($\lambda \ge 20$, $0.20 \le z_\lambda \le 0.65$)—nearly tripling the DES-Y1 sample—and constructs a unified, blinded multi-probe likelihood combining cluster abundances ($N$), large-scale cluster lensing ($\gamma_c$), cluster autocorrelation ($w_{cc}$), cluster–galaxy cross-correlation ($w_{cg}$), and galaxy autocorrelation ($w_{gg}$).[^raw] To avoid small-scale optical selection and projection biases that drove the DES-Y1 cluster tension, the pipeline discards small-scale lensing ($R < 2\,h^{-1}\mathrm{Mpc}$) and calibrates cluster masses jointly through large-scale clustering and large-scale weak lensing within a framework homogenized with DES-Y3 $3\times2\mathrm{pt}$.[^raw]

From the cluster-based data vector (`CL+GC`), the authors obtain $S_8 = 0.864 \pm 0.035$ and $\Omega_{\mathrm{m}} = 0.265^{+0.019}_{-0.031}$ under $\Lambda\mathrm{CDM}$/$\nu\mathrm{CDM}$, achieving a $1.52\times$ figure-of-merit improvement over DES-Y1 `CL+GC` and demonstrating statistical consistency with DES-Y3 $3\times2\mathrm{pt}$ ($\mathrm{PPD} = 0.53$).[^raw] Combining clusters with DES-Y3 $3\times2\mathrm{pt}$ (`CL+3x2pt`) while accounting for full analytical cross-covariance yields $S_8 = 0.811^{+0.022}_{-0.020}$ and $\Omega_{\mathrm{m}} = 0.294^{+0.022}_{-0.033}$, a $24\%$ improvement in the $\Omega_{\mathrm{m}}\text{--}S_8$ figure of merit over $3\times2\mathrm{pt}$ alone.[^raw] The joint constraint is consistent with Planck CMB ($\mathrm{PTE} = 0.6$, $0.85\sigma$; $S_8$ is $0.58\sigma$ lower than Planck), substantially reducing prior $S_8$ tension claims, and when combined with Planck places a $95\%$ upper limit on the sum of neutrino masses of $\sum m_\nu < 0.26\,\mathrm{eV}$.[^raw]

## Key Claims & Measurements
- **Cluster sample & catalog:** $18,005$ redMaPPer (v6.4.22+2) clusters with $\lambda \ge 20$ ($>99\%$ purity) and $z_\lambda \in [0.20, 0.65]$ are detected in DES-Y3 `Gold` SOF photometry; applying the joint $3\times2\mathrm{pt}$ mask removes $1,514$ systems, leaving $16,491$ clusters ($2.5\times$ the DES-Y1 cosmological sample) over $4,143\,\mathrm{deg}^2$.[^raw]
- **Redshift & centering performance:** Cross-matching against $1,955$ spectroscopic central galaxies ($194$ at $z > 0.6$) gives unbiased photometric redshifts with scatter $\sigma(z_\lambda)/(1+z_\lambda) \simeq 0.006$; XMM-Newton and Chandra imaging yields a central fraction $f_{\mathrm{cen}} = 0.87 \pm 0.04$ and a Gamma miscentering offset scale of $0.23 \pm 0.05\,R_\lambda$.[^raw]
- **Multi-probe data vector S/N:** The `CL+GC` vector comprises cluster abundances $N$ ($12$ points, $\mathrm{S/N} = 94.5$), cluster tangential shear $\gamma_c$ ($404$ points, $\mathrm{S/N} = 31.8$), cluster autocorrelation $w_{cc}$ ($149$ points, $\mathrm{S/N} = 18.8$), cluster–galaxy cross-clustering $w_{cg}$ ($124$ points, $\mathrm{S/N} = 39.6$), and galaxy autocorrelation $w_{gg}$ ($31$ points, $\mathrm{S/N} = 52.5$).[^raw]
- **Cluster-only (`CL+GC`) cosmology:** $S_8 = 0.864 \pm 0.035$, $\Omega_{\mathrm{m}} = 0.265^{+0.019}_{-0.031}$, and $\sigma_8 = 0.922^{+0.063}_{-0.049}$, representing a $\sim 50\%$ parameter constraint improvement ($1.52\times$ FoM) over DES-Y1 `CL+GC`.[^raw]
- **Probe consistency (`CL+GC` vs. $3\times2\mathrm{pt}$):** Posterior Predictive Distribution (PPD) consistency test yields $\mathrm{PPD} = 0.53$ under $\Lambda\mathrm{CDM}$.[^raw]
- **Joint DES (`CL+3x2pt`) cosmology:** Marginalizing over $41$ nuisance parameters gives $S_8 = 0.811^{+0.022}_{-0.020}$, $\Omega_{\mathrm{m}} = 0.294^{+0.022}_{-0.033}$, and $\sigma_8 = 0.822 \pm 0.053$, a $24\%$ improvement in the $\Omega_{\mathrm{m}}\text{--}S_8$ figure of merit relative to DES-Y3 $3\times2\mathrm{pt}$ alone.[^raw]
- **Planck CMB concordance & neutrino mass:** `CL+3x2pt` agrees with Planck CMB at $\mathrm{PTE} = 0.6$ ($0.85\sigma$), with $S_8$ only $0.58\sigma$ lower than Planck; combining `CL+3x2pt+Planck` under $\nu\mathrm{CDM}$ yields $\sum m_\nu < 0.26\,\mathrm{eV}$ ($0.258\,\mathrm{eV}$ at $95\%$ CL), $\Omega_{\mathrm{m}} = 0.317^{+0.007}_{-0.011}$, and $S_8 = 0.812^{+0.012}_{-0.011}$.[^raw]
- **Comparison with SN & BAO:** The `CL+3x2pt` $\Omega_{\mathrm{m}}$ constraint is tighter than $3\times2\mathrm{pt}$, pulled toward DESI-Y1 BAO, and $2.04\sigma$ lower than DES-Y5 Type-Ia supernovae.[^raw]

## Key Equations & Formalism
- **Clustering amplitude parameter ($S_8$):**
  $$S_8 \equiv \sigma_8 \sqrt{\frac{\Omega_{\mathrm{m}}}{0.3}}$$
  where $\sigma_8$ is the linear matter fluctuation amplitude on $8\,h^{-1}\mathrm{Mpc}$ scales and $\Omega_{\mathrm{m}}$ is the present-day matter density parameter.[^raw]
- **Updated redMaPPer percolation radius:**
  $$R_{\mathrm{perc}} = 1.95 \left(\frac{\lambda}{100}\right)^{0.45} h^{-1}\mathrm{Mpc}$$
  where $\lambda$ is the cluster optical richness, updated from the DES-Y1 scaling to match the Tinker et al. (2008) halo exclusion boundary.[^raw]
- **Photometric redshift scatter:**
  $$\frac{\sigma(z_\lambda)}{1 + z_\lambda} \simeq 0.006$$
  where $z_\lambda$ is the redMaPPer photometric redshift evaluated against $1,955$ spectroscopic central galaxies.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | redMaPPer cluster optical richness | dimensionless ($\lambda \ge 20$) |
| $z_\lambda$ | Cluster photometric redshift | dimensionless ($0.20 \le z_\lambda \le 0.65$) |
| $R_{\mathrm{perc}}$ | Cluster deblending percolation radius | $h^{-1}\mathrm{Mpc}$ |
| $R_\lambda$ | redMaPPer cluster radius scale | $h^{-1}\mathrm{Mpc}$ |
| $S_8$ | Lensing/clustering amplitude $\sigma_8\sqrt{\Omega_{\mathrm{m}}/0.3}$ | dimensionless |
| $\Omega_{\mathrm{m}}$ | Present-day matter density parameter | dimensionless |
| $\sigma_8$ | RMS linear matter fluctuation at $8\,h^{-1}\mathrm{Mpc}$ | dimensionless |
| $\sum m_\nu$ | Sum of neutrino masses | $\mathrm{eV}$ |
| $N$ | Cluster abundance counts in $(\lambda, z)$ bins | dimensionless |
| $\gamma_c$ | Cluster tangential shear profile | dimensionless |
| $w_{cc}$ | Cluster angular autocorrelation function | dimensionless |
| $w_{cg}$ | Cluster–galaxy angular cross-correlation function | dimensionless |
| $w_{gg}$ | Galaxy angular autocorrelation function | dimensionless |
| $f_{\mathrm{cen}}$ | Fraction of correctly centered clusters | dimensionless ($0.87 \pm 0.04$) |

## Data, Mocks & Tools Used
- [DES Year 3](../entities/des-y3.md) — Source of the `Gold` SOF photometric catalog, `MagLim` lens galaxies ($5.46$M galaxies in bins 1–3), and `Metacalibration` source galaxies ($>100$M galaxies in 4 tomographic bins).[^raw]
- [redMaPPer](../entities/redmapper.md) — Cluster finder (v6.4.22+2) used to detect $16,491$ clusters ($\lambda \ge 20$, $0.20 \le z_\lambda \le 0.65$) and generate $1,000$ spatial random realizations.[^raw]
- [Cardinal](../entities/cardinal.md) — Mock galaxy catalogs used to validate the updated analytic selection-bias and scale-cut modeling framework.[^raw]
- [TreeCorr](../entities/treecorr.md) — Used to measure the two-point angular correlation functions across clusters, lens galaxies, and source shears.[^raw]
- **LINNA** (`entities/linna`, candidate) — Machine-learning-based likelihood inference tool providing a $10\times$ speedup for cosmological MCMC sampling.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Parent wide-field optical imaging survey.[^raw]
- [DES Year 1](../entities/des-y1.md) — Baseline analysis (`4x2pt+N` / `6x2pt+N`) whose small-scale cluster tension is resolved here.[^raw]
- [DES Year 3](../entities/des-y3.md) — Primary dataset for cluster cosmology and $3\times2\mathrm{pt}$ joint analysis.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster finding algorithm (v6.4.22+2).[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS DR14 spectroscopic redshifts used to calibrate the red-sequence model.[^raw]
- [Chandra](../entities/chandra.md) — X-ray imaging used in companion centering and temperature–richness studies.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray imaging used in companion centering and temperature–richness studies.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZ cluster detections cross-matched to quantify optical richness projection bias.[^raw]
- [Planck](../entities/planck.md) — CMB dataset compared and combined with `CL+3x2pt` for $\Lambda\mathrm{CDM}$ and $\sum m_\nu$ constraints.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming Stage-IV survey motivated by this multiprobe pipeline.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Joint cosmological inference from cluster counts, clustering, and weak lensing.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ as mass proxy with updated SOF photometry and percolation.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Modeled analytically and mitigated via large-scale lensing cuts ($R > 2\,h^{-1}\mathrm{Mpc}$).[^raw]
- [Projection Effects](../concepts/projection-effects.md) — $\sim 20\text{--}40\%$ richness bias from line-of-sight projections identified as driver of Y1 tension.[^raw]
- [Percolation](../concepts/percolation.md) — Updated $R_{\mathrm{perc}}$ scaling aligned with Tinker et al. (2008) halo exclusion.[^raw]
- [Miscentering](../concepts/miscentering.md) — Gamma-distributed offset model calibrated by X-ray observations ($f_{\mathrm{cen}} = 0.87 \pm 0.04$).[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Self-calibrated jointly by cluster abundances, large-scale clustering bias, and weak lensing.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Theoretical abundance model anchored by Tinker et al. (2008) exclusion criteria.[^raw]
- [S_8 Tension](../concepts/s8-tension.md) — Reduced to $0.58\sigma$ between DES `CL+3x2pt` ($S_8 = 0.811^{+0.022}_{-0.020}$) and Planck CMB.[^raw]

## Limitations & Caveats
- **Small-scale lensing excluded:** Small-scale cluster lensing ($R < 2\,h^{-1}\mathrm{Mpc}$) is discarded from the cosmological likelihood to avoid unmodeled projection and selection biases, leaving small-scale extraction to companion studies.[^raw]
- **Model validation scope:** The theoretical and selection-bias framework is validated for flat $\Lambda\mathrm{CDM}$ and $\nu\mathrm{CDM}$, but is not validated for evolving dark energy ($w_0\text{--}w_a$) models.[^raw]
- **Redshift floor and ceiling:** The sample is restricted to $0.20 \le z_\lambda \le 0.65$ due to the lack of $u$-band imaging at low redshift and footprint/lens-overlap uniformity at high redshift.[^raw]
- **Percolation and photometry sensitivity:** Transitioning from MOF CM (Y1) to SOF photometry and updating $R_{\mathrm{perc}}$ introduces an asymmetric, positively skewed scatter in the Y3-to-Y1 richness ratio.[^raw]

## Key Figures
- `redmapper_redshift_performance.pdf` — Photometric redshift bias and scatter of DES-Y3 redMaPPer clusters evaluated against $1,955$ spectroscopic central galaxies.[^raw]
- `clusterN.pdf` — Cluster abundance counts across tomographic redshift and richness bins.[^raw]
- `clusterlensing.pdf` — Cluster tangential shear weak-lensing data vector and best-fit model.[^raw]
- `clustercompare.pdf` — Comparison of cluster cosmology constraints with X-ray and SZ cluster surveys.[^raw]
- `optical_cluster_compare.pdf` — Comparison of DES-Y3 optical cluster constraints with other optical cluster analyses.[^raw]
- `optical_cluster_compare_old.pdf` — Comparison including earlier optical cluster results.[^raw]
- `LCDMS8_DES.pdf` — Marginalized $\Omega_{\mathrm{m}}\text{--}S_8$ constraints comparing DES `CL+GC`, `3x2pt`, and `CL+3x2pt`.[^raw]
- `LCDMS8_Planck.pdf` — Comparison of DES `CL+3x2pt` and Planck CMB constraints in the $\Omega_{\mathrm{m}}\text{--}S_8$ plane.[^raw]
- `LCDMnu.pdf` — Marginalized constraints on $\sum m_\nu$ and $\Omega_{\mathrm{m}}$ in $\nu\mathrm{CDM}$ for DES `3x2pt`, `CL+3x2pt`, Planck, and `CL+3x2pt+Planck`.[^raw]
- `omegam_SN.pdf` — Marginalized $\Omega_{\mathrm{m}}$ posteriors comparing DES `3x2pt`, `CL+3x2pt`, DESI-Y1 BAO, DES-Y6 BAO, and DES-Y5 SN.[^raw]
- `MOR.pdf` — Inferred mass–richness relation constraints from the `CL+3x2pt` analysis.[^raw]
- `nz.pdf` — Redshift distributions of the DES-Y3 cluster, lens, and source samples.[^raw]
- `oldnew3x2pt.pdf` — Impact of updated `Metacalibration` tomographic binning on $3\times2\mathrm{pt}$ constraints.[^raw]
- `cosmolike_cosmosis.pdf` — Cross-validation comparison between CosmoLike and CosmoSIS pipelines.[^raw]
- `allparam.pdf` — Full posterior constraints across cosmological and nuisance parameters.[^raw]

[^raw]: Abbott, T. M. C. (2025). "Dark energy survey year 3 results: Cosmological constraints from cluster abundances, weak lensing, and galaxy clustering." 2025PhRvD.112h3535A.
