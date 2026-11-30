---
type: Source
title: "KiDS-Legacy: Consistency of cosmic shear measurements and joint cosmological constraints with external probes"
description: "Internal consistency tests of the KiDS-Legacy cosmic shear dataset across redshift, angular scale, galaxy colour, spatial region, and two-point statistics, alongside joint cosmological constraints with DES Y3, DESI Y1, eBOSS, Pantheon+, and Planck."
tags: ["weak-lensing", "cosmic-shear", "s8-tension"]
aliases: ["2025A&A...702A.169S", "2503.19442"]
bibcode: "2025A&A...702A.169S"
arxiv: "2503.19442"
doi: "10.1051/0004-6361/202554893"
year: 2025
first_author: "Stölzner, Benjamin"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:15:41Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025A&A...702A.169S"
sources:
  - id: "raw"
    resource: "../../raw/2025A&A...702A.169S"
    title: "KiDS-Legacy: Consistency of cosmic shear measurements and joint cosmological constraints with external probes"
    author: "human:stolzner"
    last_modified: "2025-01-01T00:00:00Z"
---

# Stölzner (2025): KiDS-Legacy: Consistency of cosmic shear measurements and joint cosmological constraints with external probes

## Summary

This paper presents a comprehensive internal and external consistency analysis of the final cosmic shear dataset from the fifth data release (DR5) of the Kilo-Degree Survey (KiDS-Legacy). Using three tiers of consistency metrics, the authors evaluate agreement across subsets of the KiDS-Legacy catalogue split by tomographic redshift, angular scale, galaxy colour, and spatial region (hemispheres/stripes), modelling each subset with a separate set of cosmological parameters. They also quantify consistency across three two-point cosmic shear summary statistics—COSEBIs (adopted as fiducial), band powers, and real-space two-point correlation functions (2PCFs)—demonstrating that all data subsets pass the consistency tests and establishing KiDS-Legacy as the most internally consistent KiDS catalogue to date.[^raw]

To break the $\Omega_{\rm m}$–$\sigma_8$ degeneracy inherent to cosmic shear alone, the authors combine KiDS-Legacy with external cosmological probes. These include baryon acoustic oscillation (BAO) measurements from DESI Y1, BAO and redshift-space distortion (RSD) measurements from SDSS BOSS/eBOSS, Type Ia supernovae (SN Ia) from Pantheon+, and "KiDS-excised" DES Y3 cosmic shear data. The joint analyses yield $S_8$ constraints in agreement with *Planck* cosmic microwave background (CMB) measurements, providing no evidence of an $S_8$ tension between KiDS-Legacy and *Planck*.[^raw]

## Key Claims & Measurements

- **KiDS-Legacy sample properties:** The KiDS-DR5 imaging footprint spans $1347\,{\rm deg}^2$ across two stripes (North Galactic Cap and South Galactic Pole) in nine optical and near-infrared bands ($u,g,r,i,Z,Y,J,H,K_{\rm s}$), with a $34\%$ area increase and a second $i$-band pass relative to the previous release. The masked KiDS-Legacy lensing sample contains $\approx 43$ million sources over $967\,{\rm deg}^2$ with an effective number density of $n_{\rm eff} = 8.79\,{\rm arcmin}^{-2}$ up to photometric redshift $z_{\rm B} = 2$ across six approximately equi-populated tomographic bins.[^raw]
- **Internal consistency:** All KiDS-Legacy subsets split by redshift, angular scale, galaxy colour, and spatial region, as well as the three two-point summary statistics (COSEBIs, band powers, 2PCFs), pass the three-tier consistency metric tests.[^raw]
- **Fiducial KiDS-Legacy constraint (Wright et al. 2025):** $S_8 = 0.815^{+0.016}_{-0.021}$ from cosmic shear alone.[^raw]
- **KiDS-Legacy + DESI Y1 BAO + Pantheon+ SN Ia:** $S_8 = 0.818^{+0.015}_{-0.014}$, corresponding to a $22\%$ reduction in uncertainty compared to the fiducial KiDS-Legacy constraint.[^raw]
- **KiDS-Legacy + eBOSS DR16 (BAO + RSD):** $S_8 = 0.819^{+0.014}_{-0.015}$.[^raw]
- **KiDS-Legacy + DES Y3 cosmic shear:** $S_8 = 0.818^{+0.012}_{-0.014}$ (using the KiDS-excised DES Y3 data vector that removes the $8\%$ overlap region).[^raw]
- **Full joint late-Universe constraint (KiDS-Legacy + DES Y3 + DESI Y1 BAO + Pantheon+):** $S_8 \equiv \sigma_8\sqrt{\Omega_{\rm m}/0.3} = 0.814^{+0.011}_{-0.012}$ ($1.4\%$ precision) and $\sigma_8 = 0.802^{+0.022}_{-0.018}$.[^raw]
- **Consistency with *Planck* CMB:** KiDS-Legacy is consistent with *Planck* CMB measurements at the $0.77\sigma$ level.[^raw]

## Key Equations & Formalism

- **General two-point cosmic shear summary statistic:**
  $$S^{(ij)}=\int_0^\infty {\rm d} \ell\, C^{(ij)}_{\varepsilon\varepsilon}(\ell)W_S(\ell)$$
  where $S^{(ij)}$ is the summary statistic (COSEBIs, band powers, or 2PCFs) for tomographic bin pair $(i,j)$, $C^{(ij)}_{\varepsilon\varepsilon}(\ell)$ is the observed cosmic shear angular power spectrum, and $W_S(\ell)$ is the scale- and statistic-dependent weight function.[^raw]
- **Cosmic shear angular power spectrum with intrinsic alignments:**
  $$C^{(ij)}_{\varepsilon\varepsilon}(\ell) = C^{(ij)}_{\rm GG}(\ell) + C^{(ij)}_{\rm II}(\ell) + C^{(ij)}_{\rm GI}(\ell) + C^{(ij)}_{\rm IG}(\ell)$$
  summing the gravitational lensing power spectrum ($\rm GG$), the intrinsic-intrinsic alignment term ($\rm II$), and the gravitational-intrinsic cross terms ($\rm GI$, $\rm IG$), modelled with the mass-dependent NLA-$M$ intrinsic alignment model.[^raw]
- **Gravitational lensing power spectrum (extended Limber approximation):**
  $$C^{(ij)}_{\rm GG}(\ell) = \int_0^{\chi_{\rm H}} {\rm d}\chi\, \frac{W^{(i)}_{{\rm G}}(\chi)W^{(j)}_{\rm G}(\chi)}{f_{\rm K}^2(\chi)}P_{\rm m, nl}\left(\frac{\ell+1/2}{f_{\rm K}(\chi)},z(\chi)\right)$$
  where $W^{(i)}_{\rm G}(\chi)$ is the weak lensing kernel for tomographic bin $i$, $f_{\rm K}(\chi)$ is the comoving angular diameter distance, $\chi$ is the comoving radial distance, $\chi_{\rm H}$ is the comoving horizon distance, and $P_{\rm m, nl}$ is the non-linear matter power spectrum.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Structure growth parameter, $\sigma_8\sqrt{\Omega_{\rm m}/0.3}$ | dimensionless |
| $\sigma_8$ | RMS matter density fluctuation in $8\,h^{-1}{\rm Mpc}$ spheres | dimensionless |
| $\Omega_{\rm m}$ | Matter density parameter | dimensionless |
| $n_{\rm eff}$ | Effective galaxy number density | ${\rm arcmin}^{-2}$ |
| $z_{\rm B}$ | BPZ Bayesian photometric redshift point estimate | dimensionless |
| $S^{(ij)}$ | Cosmic shear summary statistic for tomographic bins $(i,j)$ | statistic-dependent |
| $W_S(\ell)$ | Weight function for summary statistic $S$ | dimensionless |
| $C^{(ij)}_{\varepsilon\varepsilon}(\ell)$ | Total observed cosmic shear angular power spectrum | dimensionless |
| $C^{(ij)}_{\rm GG}(\ell)$ | Gravitational lensing (shear-shear) angular power spectrum | dimensionless |
| $C^{(ij)}_{\rm II}, C^{(ij)}_{\rm GI}, C^{(ij)}_{\rm IG}$ | Intrinsic alignment auto and cross angular power spectra | dimensionless |
| $W^{(i)}_{\rm G}(\chi)$ | Weak lensing efficiency kernel for tomographic bin $i$ | ${\rm Mpc}^{-1}$ (comoving) |
| $P_{\rm m, nl}(k, z)$ | Non-linear matter power spectrum | $h^{-3}\,{\rm Mpc}^3$ or ${\rm Mpc}^3$ |
| $\chi, \chi_{\rm H}, f_{\rm K}(\chi)$ | Comoving radial distance, horizon distance, and angular diameter distance | ${\rm Mpc}$ |
| $\tau$ | Optical depth to re-ionisation | dimensionless |

## Data, Mocks & Tools Used

- [Kilo-Degree Survey (KiDS)](../entities/kids.md) / **KiDS-Legacy (DR5)** (`entities/kids-legacy`, candidate) — Primary $967\,{\rm deg}^2$ weak lensing sample ($\approx 43$ million galaxies, $n_{\rm eff} = 8.79\,{\rm arcmin}^{-2}$) observed with **VLT Survey Telescope (VST)** (`entities/vst`, candidate) and [VIKING](../entities/viking.md).[^raw]
- **SKiLLS** (`entities/skills`, candidate) — Multi-band image simulations used for joint shear and SOM photometric redshift calibration.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3](../entities/des-y3.md) — KiDS-excised DES Y3 cosmic shear data vector (excluding $8\%$ overlap) with $\Lambda$CDM-optimised scale cuts.[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — DESI Y1 BAO likelihood across bright galaxies, LRGs, ELGs, QSOs, and Lyman-$\alpha$ forest ($0.1 < z < 4.16$).[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) / [BOSS / eBOSS](../entities/boss.md) — SDSS DR7, BOSS DR12, and eBOSS DR16 BAO + RSD likelihoods.[^raw]
- **Pantheon+** (`entities/pantheon-plus`, candidate) — 1701 light curves of 1550 SN Ia over $0.001 < z < 2.26$.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Compressed *Planck* 2018 likelihood ($\ell < 30$ Gaussian + `plik-lite` TTTEEE for $\ell > 30$) with a $\tau$ prior.[^raw]
- [BPZ](../entities/bpz.md) and [lensfit](../entities/lensfit.md) — Photometric redshift estimation and galaxy shape measurement.[^raw]
- [CosmoSIS](../entities/cosmosis.md), [CAMB](../entities/camb.md), **CosmoPipe** (`entities/cosmopipe`, candidate), [Nautilus](../entities/nautilus.md), **CosmoPower** (`entities/cosmopower`, candidate), and [ChainConsumer](../entities/chainconsumer.md) — Cosmological likelihood, Boltzmann, sampling, emulator, and plotting pipeline tools.[^raw]

## Entities Mentioned

- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Final DR5 / KiDS-Legacy cosmic shear survey.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3](../entities/des-y3.md) — External Stage-III cosmic shear survey combined in joint constraints.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Stage-III weak lensing survey referenced for $S_8$ context.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), [Euclid Mission](../entities/euclid.md), [Nancy Grace Roman Space Telescope](../entities/roman.md), and **Chinese Space Station Telescope (CSST)** (`entities/csst`, candidate) — Upcoming Stage-IV weak lensing surveys.[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — DESI Y1 BAO dataset.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) / [BOSS / eBOSS](../entities/boss.md) — BAO and RSD datasets.[^raw]
- **Pantheon+** (`entities/pantheon-plus`, candidate) — SN Ia compilation.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB reference dataset.[^raw]

## Concepts Covered

- [Cosmic Shear](../concepts/cosmic-shear.md) — Two-point shear statistics (COSEBIs, band powers, 2PCFs) and tomographic power spectrum modelling.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Evaluation of consistency between KiDS-Legacy, external late-Universe probes, and *Planck* CMB ($0.77\sigma$ agreement).[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Mass-dependent NLA-$M$ model for red/early-type vs. blue/late-type galaxies.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — BPZ point estimates and per-bin SOM calibration with gold weights and SKiLLS simulations.[^raw]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — DESI Y1 and eBOSS BAO distance constraints used to break the $\Omega_{\rm m}$–$\sigma_8$ degeneracy.[^raw]
- [Redshift-Space Distortions (RSD)](../concepts/redshift-space-distortions.md) — eBOSS DR16 growth-rate constraints combined with KiDS-Legacy.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Joint covariance modelling for COSEBIs, band powers, and 2PCFs; neglected KiDS–DES cross-covariance after excising the $8\%$ overlap.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Split cosmological parameter inference and three-tier consistency metric evaluation.[^raw]

## Limitations & Caveats

- Cosmic shear alone cannot break the $\Omega_{\rm m}$–$\sigma_8$ degeneracy; external geometric/growth probes (BAO, RSD, SN Ia) are required to constrain $\Omega_{\rm m}$ and $\sigma_8$ separately.[^raw]
- In the joint KiDS-Legacy + DES Y3 analysis, $8\%$ of the DES Y3 footprint overlapping with KiDS is excised and the remaining cross-covariance between the two surveys is neglected as sufficiently small.[^raw]
- The NLA-$M$ intrinsic alignment model assumes alignment only for red, early-type galaxies and zero alignment for blue, late-type galaxies.[^raw]
- The *Planck* comparison uses the compressed likelihood approximation ($\ell < 30$ two-point Gaussian approximation plus `plik-lite` for $\ell > 30$) with an external Gaussian prior on $\tau$.[^raw]

## Key Figures

- `nz.pdf` — Redshift distributions of the KiDS-Legacy tomographic bins.[^raw]
- `covariance.pdf` — Covariance matrix for the KiDS-Legacy cosmic shear analysis.[^raw]
- `mock_consistency.pdf` — Consistency metric validation on mock data.[^raw]
- `catlevel_split_cosebis.pdf` — Catalogue-level split consistency test using COSEBIs.[^raw]
- `angular_split.pdf` — Internal consistency test splitting the data by angular scale.[^raw]
- `data_hemi_cosebis_E.pdf` — Hemisphere/spatial split COSEBIs E-mode measurements.[^raw]
- `data_hemi_cosebis_B.pdf` — Hemisphere/spatial split COSEBIs B-mode null test measurements.[^raw]
- `data_redblue_cosebis_E.pdf` — Galaxy colour split (red vs. blue) COSEBIs E-mode measurements.[^raw]
- `data_redblue_cosebis_B.pdf` — Galaxy colour split COSEBIs B-mode null test measurements.[^raw]
- `data_redblue_1p9_cosebis_B.pdf` — Galaxy colour split COSEBIs B-mode test (alternate cut).[^raw]
- `redblue_S8-AIA.pdf` — Joint $S_8$ and intrinsic alignment amplitude ($A_{\rm IA}$) constraints from the red/blue colour split.[^raw]
- `statsplit.pdf` — Consistency comparison across cosmic shear summary statistics.[^raw]
- `statsplit_cosebis_bandpowers.pdf` — Consistency comparison between COSEBIs and band powers.[^raw]
- `external_des.pdf` — Joint cosmological constraints and consistency comparison with DES Y3 cosmic shear.[^raw]
- `external_cosebis.pdf` — Joint cosmological constraints combining KiDS-Legacy COSEBIs with external probes.[^raw]

[^raw]: Stölzner, Benjamin (2025). "KiDS-Legacy: Consistency of cosmic shear measurements and joint cosmological constraints with external probes." 2025A&A...702A.169S.
