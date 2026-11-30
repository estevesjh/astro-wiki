---
type: Entity
title: "Hyper Suprime-Cam Year 3 (HSC-Y3)"
description: "Three-year (S19A) weak-lensing galaxy shape catalog and Stage-III survey dataset from the Hyper Suprime-Cam Subaru Strategic Program."
tags: ["survey", "weak-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:32:37Z }
sources:
  - id: "anbajagane-2025b"
    resource: "../sources/anbajagane-2025b.md"
    title: "The DECADE cosmic shear project II: photometric redshift calibration of the source galaxy sample"
    author: "human:anbajagane-d"
    last_modified: 2025-01-01T00:00:00Z
  - id: "anbajagane-2025d"
    resource: "../sources/anbajagane-2025d.md"
    title: "The DECADE cosmic shear project IV: cosmological constraints from 107 million galaxies across 5,400 deg 2 of the sky"
    author: "human:anbajagane-d"
    last_modified: 2025-01-01T00:00:00Z
  - id: "chiu-2022"
    resource: "../sources/chiu-2022.md"
    title: "The eROSITA Final Equatorial-Depth Survey (eFEDS). X-ray observable-to-mass-and-redshift relations of galaxy clusters and groups with weak-lensing mass calibration from the Hyper Suprime-Cam Subaru Strategic Program survey"
    author: "human:chiu-i-non"
    last_modified: 2022-01-01T00:00:00Z
  - id: "fumagalli-2024"
    resource: "../sources/fumagalli-2024.md"
    title: "Cosmological constraints from the abundance, weak lensing, and clustering of galaxy clusters: Application to the SDSS"
    author: "human:fumagalli-a"
    last_modified: 2024-01-01T00:00:00Z
  - id: "ghirardini-2024"
    resource: "../sources/ghirardini-2024.md"
    title: "The SRG/eROSITA all-sky survey: Cosmology constraints from cluster abundances in the western Galactic hemisphere"
    author: "human:ghirardini-v"
    last_modified: 2024-01-01T00:00:00Z
  - id: "grandis-2021b"
    resource: "../sources/grandis-2021b.md"
    title: "Calibration of bias and scatter involved in cluster mass measurements using optical weak gravitational lensing"
    author: "human:grandis-sebastian"
    last_modified: 2021-01-01T00:00:00Z
  - id: "gruen-2019"
    resource: "../sources/gruen-2019.md"
    title: "Dark Energy Survey Year 1 results: the effect of intracluster light on photometric redshifts for weak gravitational lensing"
    author: "human:gruen-d"
    last_modified: 2019-01-01T00:00:00Z
  - id: "kleinebreil-2025"
    resource: "../sources/kleinebreil-2025.md"
    title: "The SRG/eROSITA All-Sky Survey: Weak lensing of eRASS1 galaxy clusters in KiDS-1000 and consistency checks with DES Y3 and HSC-Y3"
    author: "human:kleinebreil-f"
    last_modified: 2025-01-01T00:00:00Z
  - id: "liu-2026b"
    resource: "../sources/liu-2026b.md"
    title: "Model-Independent Measurement of Baryon Gas Fractions through Galaxy-Galaxy Lensing and the Kinematic Sunyaev-Zel'dovich Effect"
    author: "human:liu-r-henry"
    last_modified: 2026-01-01T00:00:00Z
  - id: "miyatake-2022"
    resource: "../sources/miyatake-2022.md"
    title: "Cosmological inference from an emulator based halo model. II. Joint analysis of galaxy-galaxy weak lensing and galaxy clustering from HSC-Y1 and SDSS"
    author: "human:miyatake-hironao"
    last_modified: 2022-01-01T00:00:00Z
  - id: "miyatake-2023"
    resource: "../sources/miyatake-2023.md"
    title: "Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the emulator based halo model"
    author: "human:miyatake-hironao"
    last_modified: 2023-01-01T00:00:00Z
  - id: "park-2023"
    resource: "../sources/park-2023.md"
    title: "Cluster cosmology with anisotropic boosts: validation of a novel forward modelling analysis and application on SDSS redMaPPer clusters"
    author: "human:park-youngsoo"
    last_modified: 2023-01-01T00:00:00Z
  - id: "salcedo-2025"
    resource: "../sources/salcedo-2025.md"
    title: "Cosmological Constraints from Dark Energy Survey Year 1 Cluster Lensing and Abundances with Simulation-based Forward-Modeling"
    author: "human:salcedo-andres-n"
    last_modified: 2025-01-01T00:00:00Z
  - id: "sunayama-2024"
    resource: "../sources/sunayama-2024.md"
    title: "Optical cluster cosmology with SDSS redMaPPer clusters and HSC-Y3 lensing measurements"
    author: "human:sunayama-tomomi"
    last_modified: 2024-01-01T00:00:00Z
---

# Hyper Suprime-Cam Year 3 (HSC-Y3)

## Overview
Hyper Suprime-Cam Year 3 (HSC-Y3) is the three-year (S19A) weak-lensing shape catalog and cosmological survey release of the Hyper Suprime-Cam Subaru Strategic Program, expanding on the earlier $136.9\,\mathrm{deg}^2$ HSC-Y1 dataset to cover $416\,\mathrm{deg}^2$.[^chiu-2022][^miyatake-2022][^miyatake-2023] Although smaller in sky area than wide-field Stage-III surveys such as **DES Year 3** (`entities/des-y3`, candidate) and KiDS-1000, HSC-Y3 provides substantially deeper optical imaging ($i \sim 26$ at $5\sigma$) and high background source number density ($\sim 16\text{ arcmin}^{-2}$ after $z_{s,\min} = 0.6$ selection with an $i < 24.5$ mag cut), enabling high-precision weak gravitational lensing measurements out to high redshifts.[^kleinebreil-2025][^sunayama-2024]

Across the papers compiled in this wiki, HSC-Y3 serves both as a standalone Stage-III weak-lensing probe—supporting $3\times 2\mathrm{pt}$ cosmic shear, galaxy-galaxy lensing, and optical cluster cosmology with **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate)—and as a deep weak-lensing mass calibrator and cross-survey consistency anchor for **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) X-ray clusters and DESI/ACT baryon-fraction studies.[^chiu-2022][^ghirardini-2024][^kleinebreil-2025][^liu-2026b][^miyatake-2023][^sunayama-2024]

## Key Facts
- **Subtype:** survey[^kleinebreil-2025]
- **Domain:** weak-lensing, cluster-cosmology, large-scale-structure[^miyatake-2023][^sunayama-2024]
- **Key Specifications:**
  - **Sky coverage:** $416\,\mathrm{deg}^2$ in the HSC-Y3 shape catalog (compared to $136.9\,\mathrm{deg}^2$ in HSC-Y1), including $\approx 72\%$ coverage (313 of 434 systems) of the $\approx 140~\mathrm{deg}^2$ eFEDS field and sky overlap with KiDS-1000 North.[^chiu-2022][^kleinebreil-2025][^miyatake-2022][^miyatake-2023]
  - **Photometric depth & source density:** $i \sim 26$ at $5\sigma$, with an effective source density of $\sim 16\text{ arcmin}^{-2}$ after applying $i < 24.5$ mag and $z_{s,\min} = 0.6$ cuts in cluster lensing analyses; roughly seven million source galaxies with $z_{\rm ph} > 0.75$ are used in the $3\times 2\mathrm{pt}$ SDSS analysis.[^miyatake-2023][^sunayama-2024]
  - **Data release designation:** S19A three-year weak-lensing shape catalog.[^chiu-2022]

## Relevance
- **Emulator-based $3\times 2\mathrm{pt}$ cosmology and photo-$z$ self-calibration:** Combining HSC-Y3 cosmic shear $\xi_{\pm}(\vartheta)$ ($S/N \sim 19$ over $8' \le \vartheta \le 50'$ for $\xi_+$ and $30' \le \vartheta \le 150'$ for $\xi_-$) with galaxy-galaxy lensing $\Delta\Sigma(R)$ ($S/N \sim 24$ over $3 \le R/[h^{-1}{\rm Mpc}] \le 30$) and projected clustering $w_{\rm p}(R)$ of SDSS DR11 galaxies ($0.15 < z < 0.7$) using **Dark Emulator** (`entities/dark-emulator`, candidate) yields $S_8 = 0.763^{+0.040}_{-0.036}$ and $S'_8 = \sigma_8(\Omega_{\rm m}/0.3)^{0.22} = 0.721 \pm 0.028$ in flat $\Lambda$CDM, while self-calibrating residual photo-$z$ bias $\Delta z_{\rm ph}$ under an uninformative flat prior $\mathcal{U}(-1, 1)$ and pointing to a possible underestimation of the true mean redshift at $z \gtrsim 0.75$.[^miyatake-2023]
- **Resolving optical cluster $S_8$ tensions with SDSS redMaPPer:** Replacing shallow SDSS source shapes with deeper HSC-Y3 imaging behind 8,379 SDSS DR8 **redMaPPer** (`entities/redmapper`, candidate) clusters ($20 \leq \lambda \leq 200$, $0.1 \leq z_\lambda \leq 0.33$, $z_{\rm eff} = 0.251$) provides nearly correction-free **Stacked Cluster Weak Lensing** (`concepts/weak-lensing-deltasigma`, candidate) measurements; joint forward modeling of abundance, clustering, and lensing yields $S_8 = 0.816^{+0.041}_{-0.039}$, $\Omega_{\rm m} = 0.301^{+0.039}_{-0.034}$, and $\sigma_8 = 0.815^{+0.043}_{-0.041}$, consistent within $1\sigma$ with **Planck Collaboration / CMB** (`entities/planck`, candidate) 2018.[^sunayama-2024]
- **eROSITA X-ray cluster mass calibration and cross-survey checks:** HSC S19A shear data calibrate the X-ray count rate $\eta\text{--}M_{500}\text{--}z$ and five X-ray observable scaling relations ($L_{\mathrm{X}}$, $L_{\mathrm{b}}$, $T_{\mathrm{X}}$, $M_{\mathrm{g}}$, and $Y_{\mathrm{X}}$) for 313 eFEDS clusters and groups over $0.01 \lesssim z \lesssim 1.3$.[^chiu-2022] Together with **DES Year 3** (`entities/des-y3`, candidate) and KiDS-1000, HSC-Y3 also calibrates 2,588 eRASS1 clusters over $4,968~\mathrm{deg}^2$ for the eRASS1 cosmology analysis ($\Omega_{\mathrm{m}} = 0.29^{+0.01}_{-0.02}$, $\sigma_8 = 0.88 \pm 0.02$, $S_8 = 0.86 \pm 0.01$) and shows statistical agreement in cross-survey consistency tests of density contrast profiles, scaled Einstein radii, and count-rate–mass posteriors in KiDS-1000 North overlap.[^ghirardini-2024][^kleinebreil-2025]
- **Model-independent baryon gas fractions with kSZ:** Applying an identical compensated $\Delta\Sigma$ aperture filter to HSC-Y3 galaxy-galaxy lensing and ACT DR6 kinematic Sunyaev-Zel'dovich maps around DESI DR2 BGS ($\bar{z} \approx 0.26$) and LRG ($0.4 < z < 1.1$) galaxies—where $\sim 9\%$ of each stacked lens sample has an HSC source pair—detects baryon depletion relative to the cosmic mean at ${\rm SNR} = 17.2$ (BGS) and ${\rm SNR} = 13.8$ (LRG bin 1) without assuming parametric gas profiles or a stellar-to-halo mass relation.[^liu-2026b]

## Related
- [DES Y3 vs. HSC-Y3](../relationships/des-y3-vs-hsc-y3.md) — cross-survey comparison and consistency in weak-lensing cluster mass calibration and cosmology
- **DES Year 3** (`entities/des-y3`, candidate) — complementary Stage-III weak-lensing survey used jointly with HSC-Y3 in eRASS1 mass calibration and cross-survey checks[^ghirardini-2024][^kleinebreil-2025]
- **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) — provides DR11 spectroscopic galaxies and DR8 **redMaPPer** (`entities/redmapper`, candidate) clusters lensed by HSC-Y3[^miyatake-2023][^sunayama-2024]
- **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) — X-ray cluster survey calibrated in eFEDS and eRASS1 using HSC-Y3/S19A weak lensing[^chiu-2022][^ghirardini-2024][^kleinebreil-2025]
- **Dark Emulator** (`entities/dark-emulator`, candidate) — N-body halo emulator used to forward-model HSC-Y3 $3\times 2\mathrm{pt}$ and SDSS cluster lensing observables[^miyatake-2023][^sunayama-2024]
- **Stacked Cluster Weak Lensing** (`concepts/weak-lensing-deltasigma`, candidate) — primary cluster mass and halo-profile observable measured with HSC-Y3 source shapes[^liu-2026b][^miyatake-2023][^sunayama-2024]
- **Multiwavelength Calibration** (`concepts/multiwavelength-calibration`, candidate) — weak-lensing mass calibration of X-ray eFEDS/eRASS1 clusters and joint kSZ+GGL baryon-fraction constraints[^chiu-2022][^ghirardini-2024][^liu-2026b]
- **$S_8$ Tension** (`concepts/s8-tension`, candidate) — HSC-Y3 $3\times 2\mathrm{pt}$ exhibits a $\sim 2.5\sigma$ tension with Planck while HSC-Y3 + SDSS cluster cosmology aligns within $1\sigma$[^miyatake-2023][^sunayama-2024]

## Source History
- [liu-2026b](../sources/liu-2026b.md) — combines HSC-Y3 galaxy-galaxy lensing with ACT DR6 kSZ and DESI DR2 lenses using an identical compensated $\Delta\Sigma$ filter to measure radial baryon gas fraction profiles.[^liu-2026b]
- [kleinebreil-2025](../sources/kleinebreil-2025.md) — uses HSC-Y3 overlap with KiDS-1000 North to verify cross-survey consistency of eRASS1 cluster weak-lensing profiles and mass scaling posteriors.[^kleinebreil-2025]
- [ghirardini-2024](../sources/ghirardini-2024.md) — incorporates HSC-Y3 alongside DES Y3 and KiDS for weak-lensing mass calibration of 2,588 eRASS1 clusters.[^ghirardini-2024]
- [sunayama-2024](../sources/sunayama-2024.md) — pairs HSC-Y3 source shapes with SDSS DR8 redMaPPer clusters in a blind forward-modeled cluster cosmology analysis yielding $S_8 = 0.816^{+0.041}_{-0.039}$.[^sunayama-2024]
- [miyatake-2023](../sources/miyatake-2023.md) — conducts a blinded $3\times 2\mathrm{pt}$ analysis over $416\,\mathrm{deg}^2$ of HSC-Y3 and SDSS DR11 data using Dark Emulator, finding $S_8 = 0.763^{+0.040}_{-0.036}$ and self-calibrating high-$z$ photo-$z$ bias.[^miyatake-2023]
- [chiu-2022](../sources/chiu-2022.md) — uses HSC S19A weak-lensing shear data for 313 eFEDS X-ray clusters and groups to calibrate count-rate mass and five X-ray observable scaling relations.[^chiu-2022]
- [miyatake-2022](../sources/miyatake-2022.md) — presents the HSC-Y1 + SDSS $2\times 2\mathrm{pt}$ emulator-based halo model analysis that preceded the HSC-Y3 $3\times 2\mathrm{pt}$ study.[^miyatake-2022]

[^chiu-2022]: The eROSITA Final Equatorial-Depth Survey (eFEDS). X-ray observable-to-mass-and-redshift relations of galaxy clusters and groups with weak-lensing mass calibration from the Hyper Suprime-Cam Subaru Strategic Program survey. Chiu, I.-Non. 2022.
[^ghirardini-2024]: The SRG/eROSITA all-sky survey: Cosmology constraints from cluster abundances in the western Galactic hemisphere. Ghirardini, V. 2024.
[^kleinebreil-2025]: The SRG/eROSITA All-Sky Survey: Weak lensing of eRASS1 galaxy clusters in KiDS-1000 and consistency checks with DES Y3 and HSC-Y3. Kleinebreil, F. 2025.
[^liu-2026b]: Model-Independent Measurement of Baryon Gas Fractions through Galaxy-Galaxy Lensing and the Kinematic Sunyaev-Zel'dovich Effect. Liu, R. Henry. 2026.
[^miyatake-2022]: Cosmological inference from an emulator based halo model. II. Joint analysis of galaxy-galaxy weak lensing and galaxy clustering from HSC-Y1 and SDSS. Miyatake, Hironao. 2022.
[^miyatake-2023]: Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the emulator based halo model. Miyatake, Hironao. 2023.
[^sunayama-2024]: Optical cluster cosmology with SDSS redMaPPer clusters and HSC-Y3 lensing measurements. Sunayama, Tomomi. 2024.
