---
type: Entity
title: "Buzzard mock galaxy catalogs"
description: "A suite of 18 synthetic sky catalogs built with ADDGALS and calclens ray-tracing to support Dark Energy Survey weak-lensing, galaxy-clustering, and optical cluster cosmology analyses."
tags: ["simulation", "cluster-cosmology", "weak-lensing", "mock-catalogs"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:29:14Z }
sources:
  - id: "abbott-2020"
    resource: "../sources/abbott-2020.md"
    title: "Dark Energy Survey Year 1 Results: Cosmological constraints from cluster abundances and weak lensing"
    author: "human:abbott-t-m-c"
    last_modified: 2020-01-01T00:00:00Z
  - id: "cao-2025"
    resource: "../sources/cao-2025.md"
    title: "Association between optically identified galaxy clusters and the underlying dark matter halos"
    author: "human:cao-shulei"
    last_modified: 2025-01-01T00:00:00Z
  - id: "costanzi-2026"
    resource: "../sources/costanzi-2026.md"
    title: "Forward analytical model for the optical selection bias on galaxy cluster lensing profiles"
    author: "human:costanzi-m"
    last_modified: 2026-01-01T00:00:00Z
  - id: "derose-2019b"
    resource: "../sources/derose-2019b.md"
    title: "The Buzzard Flock: Dark Energy Survey Synthetic Sky Catalogs"
    author: "human:derose-joseph"
    last_modified: 2019-01-01T00:00:00Z
  - id: "esteves-2025"
    resource: "../sources/esteves-2025.md"
    title: "Copacabana: a probabilistic membership assignment method for galaxy clusters"
    author: "human:esteves-j-h"
    last_modified: 2025-01-01T00:00:00Z
  - id: "lee-2025"
    resource: "../sources/lee-2025.md"
    title: "Optical galaxy cluster mock catalogs with realistic projection effects: Validations with the SDSS clusters"
    author: "human:lee-andy"
    last_modified: 2025-01-01T00:00:00Z
  - id: "pereira-2020"
    resource: "../sources/pereira-2020.md"
    title: "μ<SUB>⋆</SUB> masses: weak-lensing calibration of the Dark Energy Survey Year 1 redMaPPer clusters using stellar masses"
    author: "human:pereira-m-e-s"
    last_modified: 2020-01-01T00:00:00Z
  - id: "salcedo-2024"
    resource: "../sources/salcedo-2024.md"
    title: "Consistency of Dark Energy Survey Year 1 Galaxy Clusters with Planck"
    author: "human:salcedo-andres-n"
    last_modified: 2024-01-01T00:00:00Z
  - id: "to-2021a"
    resource: "../sources/to-2021a.md"
    title: "Combination of cluster number counts and two-point correlations: validation on mock Dark Energy Survey"
    author: "human:to-chun-hao"
    last_modified: 2021-01-01T00:00:00Z
  - id: "to-2024a"
    resource: "../sources/to-2024a.md"
    title: "Buzzard to Cardinal: Improved Mock Catalogs for Large Galaxy Surveys"
    author: "human:to-chun-hao"
    last_modified: 2024-01-01T00:00:00Z
  - id: "varga-2019"
    resource: "../sources/varga-2019.md"
    title: "Dark Energy Survey Year 1 results: validation of weak lensing cluster member contamination estimates from P(z) decomposition"
    author: "human:varga-t-n"
    last_modified: 2019-01-01T00:00:00Z
  - id: "wu-2022"
    resource: "../sources/wu-2022.md"
    title: "Optical selection bias and projection effects in stacked galaxy cluster weak lensing"
    author: "human:wu-hao-yi"
    last_modified: 2022-01-01T00:00:00Z
  - id: "zeng-2023"
    resource: "../sources/zeng-2023.md"
    title: "Self-calibrating optical galaxy cluster selection bias using cluster, galaxy, and shear cross-correlations"
    author: "human:zeng-chenxiao"
    last_modified: 2023-01-01T00:00:00Z
  - id: "zhang-2023"
    resource: "../sources/zhang-2023.md"
    title: "Modelling galaxy cluster triaxiality in stacked cluster weak lensing analyses"
    author: "human:zhang-zhuowen"
    last_modified: 2023-01-01T00:00:00Z
  - id: "zhou-2024"
    resource: "../sources/zhou-2024.md"
    title: "Forecasting the constraints on optical selection bias and projection effects of galaxy cluster lensing with multiwavelength data"
    author: "human:zhou-conghao"
    last_modified: 2024-01-01T00:00:00Z
---

# Buzzard mock galaxy catalogs

## Overview
The Buzzard Flock is a suite of 18 $\Lambda$CDM synthetic sky catalogs originally built to support cosmological and systematic-error analyses for **DES Year 1** (`entities/des-y1`, candidate), and subsequently extended to **DES Year 3** (`entities/des-y3`, candidate) studies.[^derose-2019b][^wu-2022] Rather than relying on a single ultra-high-resolution $N$-body run, Buzzard embeds galaxies into light-cone outputs of three modest-resolution dark matter-only simulations using the empirical `ADDGALS` algorithm, resolving dark matter halos above $\sim 5 \times 10^{12}\,h^{-1}\,M_\odot$ at $z \le 0.32$ and $10^{13}\,h^{-1}\,M_\odot$ at $z \sim 2$ with no galaxies placed beyond $z = 2.3$.[^derose-2019b]

Galaxy luminosities are tuned to match observed counts and clustering with a redshift-dependent shift $\Delta M_*(z)$ in $g, r, i, z$ bands calibrated against DES-COSMOS overlap, while spectral energy distributions (SEDs) are assigned from **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) VAGC galaxies using $M_r$ and projected 5th-nearest-neighbor density rank $\mathcal{R}_{\Sigma_5}$, reweighted by PRIMUS red fractions and represented with 5-template `kcorrect` coefficients.[^derose-2019b] Gravitational lensing (shear, magnification, and multiple images) is computed via full ray-tracing with `calclens` at $0.42\ \mathrm{arcmin}$ resolution, paired with empirical galaxy shapes, sizes, and **DES Year 1** (`entities/des-y1`, candidate) Multi-Object Fitting (MOF) photometric noise so that the catalogs reproduce weak-lensing shear, `redMaGiC`, and **redMaPPer cluster finder** (`entities/redmapper`, candidate) observables.[^derose-2019b] Subsequent versions (`v1.9.2`, `v1.9.2+2`, `v1.9.8`, and `v2.0`) have been widely used to validate optical cluster cosmology pipelines and diagnose selection and projection systematics, before being succeeded by **Cardinal mock galaxy catalogs** (`entities/cardinal`, candidate) to address Buzzard's small-scale clustering and cluster-abundance deficits.[^to-2021a][^to-2024a]

## Key Facts
- **Subtype:** simulation[^derose-2019b]
- **Domain:** cluster-cosmology, weak-lensing, mock-catalogs[^derose-2019b][^to-2021a]
- **Key Specifications:**
  - **Suite size & footprint:** 18 $\Lambda$CDM realizations, each averaging $820$ million galaxies over $1120\ \mathrm{deg}^2$ (with $1321\,\mathrm{deg}^2$ $g,r,i,z,Y$ DES Y1-like configurations in `v1.9.2`, `v1.9.2+2`, and `v1.9.8`); total simulation and post-processing cost is $\sim 150\mathrm{K}$ CPU hours per $10,313\ \mathrm{deg}^2$ of unique contiguous sky.[^derose-2019b][^to-2021a]
  - **Mass & redshift coverage:** Resolves halos above $\sim 5 \times 10^{12}\,h^{-1}\,M_\odot$ ($z \le 0.32$) and $10^{13}\,h^{-1}\,M_\odot$ ($z \sim 2$); galaxy catalogs extend to $z \le 2.3$.[^derose-2019b]
  - **Galaxy & SED assignment:** Empirical `ADDGALS` luminosity–density model tuned to DES-COSMOS ($\sim 1.5\ \mathrm{deg}^2$, magnitude ranges $\{18.6, 17.8, 17.4, 17.1\}$ to $\{24.38, 24.25, 23.71, 23.26\}$ in $g, r, i, z$); SEDs drawn from $570{,}000$ SDSS VAGC galaxies ($0.005 < z < 0.2$) using `kcorrect` templates.[^derose-2019b]
  - **Lensing & observational realism:** Full ray-tracing with `calclens` at $0.42\ \mathrm{arcmin}$ resolution; intrinsic ellipticities and `FLUX_RADIUS` sizes sampled from a 20-component Gaussian mixture model fit to DES Y1 `metacalibration` and `SExtractor` data; photometric errors from DES Y1 MOF $10\sigma$ limiting magnitude maps.[^derose-2019b]
  - **Known limitations (v2.0):** Small-scale galaxy clustering ($< 1\,h^{-1}\mathrm{Mpc}$) is up to $50\%$ lower than SDSS measurements, and **redMaPPer cluster finder** (`entities/redmapper`, candidate) cluster counts at fixed richness $\lambda$ are a factor of $3\text{--}4$ lower than in **DES Year 1** (`entities/des-y1`, candidate) data, alongside `kcorrect` red-sequence SED template biases and Gaussian (rather than Poisson) flux noise.[^to-2024a]

## Relevance
Buzzard serves as a primary synthetic testbed for **Dark Energy Survey (DES)** (`entities/des`, candidate) optical **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate), enabling catalog-level validation of weak-lensing mass calibration, **Optical Selection Bias** (`concepts/optical-selection-bias`, candidate), **Projection Effects** (`concepts/projection-effects`, candidate), and combined-probe pipelines.[^abbott-2020][^to-2021a][^wu-2022]

- **Discovery and characterization of optical selection bias:** Post-unblinding studies of the **DES Year 1** (`entities/des-y1`, candidate) cluster tension ($S_8 = 0.650 \pm 0.037$, $4.0\sigma$ in $S_8$ with **Planck Collaboration / CMB** (`entities/planck`, candidate)) revealed in Buzzard that `redMaPPer` selection boosts stacked surface mass density profiles $\bar{\Sigma}(R)$ by $\approx 10\text{--}25\%$, biasing inferred weak-lensing masses low by $\sim 20\text{--}30\%$.[^abbott-2020] Subsequent particle-level measurements on Buzzard DES Y1/Y3 mocks showed a $10\text{--}20\%$ bias in $\Sigma(r_p)$ peaking near $r_p \approx 1\,\mathrm{pMpc}$ (propagating to a $20\text{--}60\%$ bias in $\Delta\Sigma(r_p)$ at $r_p > 10\,\mathrm{pMpc}$) driven predominantly by correlated line-of-sight structures within $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$ rather than concentration or halo orientation.[^wu-2022]
- **Triaxiality and orientation bias:** Across 18 Buzzard catalogs ($23,658$ matched `redMaPPer` clusters out of $24,243$ candidates), Buzzard enabled direct quantification of halo triaxiality orientation bias ($\cos i$), showing a $14\sigma$ boost in richness amplitude $\ln(A)$ and a $1\text{--}5\%$ positive lensing mass bias that is uncorrelated with **Miscentering** (`concepts/miscentering`, candidate) and **Projection Effects** (`concepts/projection-effects`, candidate).[^zhang-2023]
- **Pipeline, boost-factor, and analytical-model validation:** Buzzard provided the benchmark for validating DES Y1 $P(z)$ decomposition member-contamination boost factors ($\sim 2\%$ global systematic uncertainty),[^varga-2019] the first end-to-end catalog-level combined-probe cluster abundance plus two-point correlation ($w_{gg}$, $w_{cg}$, $w_{cc}$, $\gamma_{t,c}$) likelihood and covariance validation across `v1.9.2`, `v1.9.2+2`, and `v1.9.8`,[^to-2021a] the Copacabana Bayesian membership and stellar-mass proxy $\mu_\star$ validation on DES Y3 mocks ($0.19\ {\rm dex}$ scatter for DES-like photo-$z$ and $0.06\ {\rm dex}$ accuracy for LSST-like photo-$z$),[^esteves-2025] and a parameter-free forward analytical model for optical selection bias on lensing profiles on DES Y3-like Buzzard mocks.[^costanzi-2026]
- **Evolution to Cardinal:** Diagnosing Buzzard's underabundance of `redMaPPer` clusters and suppressed $< 1\,h^{-1}\mathrm{Mpc}$ clustering directly motivated the **Cardinal mock galaxy catalogs** (`entities/cardinal`, candidate), which add orphan-augmented subhalo abundance matching, environmentally dependent color assignment, Poisson noise, and DES Y3 conditional abundance matching.[^to-2024a]

## Related
- **Cardinal mock galaxy catalogs** (`entities/cardinal`, candidate) — direct successor resolving Buzzard's $< 1\,h^{-1}\mathrm{Mpc}$ clustering deficit and $3\text{--}4\times$ `redMaPPer` cluster underabundance[^to-2024a]
- **Dark Energy Survey (DES)** (`entities/des`, candidate), **DES Year 1** (`entities/des-y1`, candidate), and **DES Year 3** (`entities/des-y3`, candidate) — primary survey footprints and observational specifications emulated by Buzzard[^derose-2019b][^wu-2022]
- **redMaPPer cluster finder** (`entities/redmapper`, candidate) — optical cluster finder routinely run on Buzzard to quantify selection, projection, and triaxiality biases[^to-2021a][^wu-2022][^zhang-2023]
- **Optical Selection Bias** (`concepts/optical-selection-bias`, candidate) and [Optical Selection Bias Validates on Buzzard](../relationships/optical-selection-bias-validates-on-buzzard.md) — Buzzard served as the primary mock laboratory establishing and validating optical lensing selection bias[^abbott-2020][^wu-2022][^costanzi-2026]
- **Projection Effects** (`concepts/projection-effects`, candidate) — identified on Buzzard as the dominant driver of large-scale `redMaPPer` selection bias and lensing profile boosts[^to-2021a][^wu-2022]
- **Weak Lensing DeltaSigma** (`concepts/weak-lensing-deltasigma`, candidate) — stacked lensing profiles measured on Buzzard to test boost factors, selection bias, and triaxiality[^varga-2019][^wu-2022][^zhang-2023]
- **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate) and **Cluster Richness** (`concepts/cluster-richness`, candidate) — calibrated and stress-tested against selection and orientation biases in Buzzard[^abbott-2020][^zhang-2023]

## Source History
- [derose-2019b](../sources/derose-2019b.md) — introduces the 18-catalog Buzzard suite (`ADDGALS`, `calclens`, DES Y1 MOF noise) and validates weak-lensing, `redMaGiC`, and `redMaPPer` observables.[^derose-2019b]
- [varga-2019](../sources/varga-2019.md) — validates $P(z)$ decomposition cluster member contamination ($f_{\mathrm{cl}}$) and boost-factor recovery on Buzzard DES Y1 mocks.[^varga-2019]
- [abbott-2020](../sources/abbott-2020.md) — uses Buzzard post-unblinding to uncover the $10\text{--}25\%$ `redMaPPer` boost in $\bar{\Sigma}(R)$ and $\sim 20\text{--}30\%$ weak-lensing mass bias.[^abbott-2020]
- [to-2021a](../sources/to-2021a.md) — validates combined-probe cluster counts and two-point correlations across `Buzzard v1.9.2`, `v1.9.2+2`, and `v1.9.8`, identifying large-scale selection bias.[^to-2021a]
- [wu-2022](../sources/wu-2022.md) — uses Buzzard DES Y1/Y3 `redMaPPer` mocks to isolate correlated $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$ line-of-sight projections as the dominant driver of optical lensing selection bias.[^wu-2022]
- [zhang-2023](../sources/zhang-2023.md) — measures halo triaxiality, line-of-sight orientation bias, and $1\text{--}5\%$ lensing mass bias across 18 Buzzard catalogs.[^zhang-2023]
- [to-2024a](../sources/to-2024a.md) — quantifies Buzzard v2.0's small-scale clustering and `redMaPPer` abundance deficits and upgrades the pipeline to Cardinal.[^to-2024a]
- [esteves-2025](../sources/esteves-2025.md) — validates the Copacabana probabilistic membership method and stellar-mass proxy $\mu_\star$ on Buzzard DES Y3 simulations.[^esteves-2025]
- [costanzi-2026](../sources/costanzi-2026.md) — validates a parameter-free forward analytical model for optical lensing selection bias against a DES Y3-like Buzzard cluster catalog.[^costanzi-2026]

[^abbott-2020]: Dark Energy Survey Year 1 Results: Cosmological constraints from cluster abundances and weak lensing. Abbott, T. M. C. 2020.
[^costanzi-2026]: Forward analytical model for the optical selection bias on galaxy cluster lensing profiles. Costanzi, M. 2026.
[^derose-2019b]: The Buzzard Flock: Dark Energy Survey Synthetic Sky Catalogs. DeRose, Joseph. 2019.
[^esteves-2025]: Copacabana: a probabilistic membership assignment method for galaxy clusters. Esteves, J. H. 2025.
[^to-2021a]: Combination of cluster number counts and two-point correlations: validation on mock Dark Energy Survey. To, Chun-Hao. 2021.
[^to-2024a]: Buzzard to Cardinal: Improved Mock Catalogs for Large Galaxy Surveys. To, Chun-Hao. 2024.
[^varga-2019]: Dark Energy Survey Year 1 results: validation of weak lensing cluster member contamination estimates from P(z) decomposition. Varga, T. N. 2019.
[^wu-2022]: Optical selection bias and projection effects in stacked galaxy cluster weak lensing. Wu, Hao-Yi. 2022.
[^zhang-2023]: Modelling galaxy cluster triaxiality in stacked cluster weak lensing analyses. Zhang, Zhuowen. 2023.
