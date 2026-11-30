---
type: Source
title: "Euclid preparation. III. Galaxy cluster detection in the wide photometric survey, performance and algorithm selection"
description: "Benchmarking of six blind optical/NIR galaxy cluster detection algorithms on Euclid-like mock catalogs, resulting in the selection of AMICO and PZWav for the Euclid pipeline."
tags: ["cluster-cosmology", "cluster-detection", "euclid", "author-selection"]
author_selection: true
aliases: ["2019A&A...627A..23E", "1906.04707"]
bibcode: "2019A&A...627A..23E"
arxiv: "1906.04707"
doi: "10.1051/0004-6361/201935088"
year: 2019
first_author: "Euclid Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:16:51Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019A&A...627A..23E"
sources:
  - id: "raw"
    resource: "../../raw/2019A&A...627A..23E"
    title: "Euclid preparation. III. Galaxy cluster detection in the wide photometric survey, performance and algorithm selection"
    author: "human:euclid"
    last_modified: "2019-01-01T00:00:00Z"
---

# Euclid Collaboration (2019): Euclid preparation. III. Galaxy cluster detection in the wide photometric survey, performance and algorithm selection

## Summary
This paper presents the methodology and final results of the fourth *Euclid* Cluster Finder Challenge (CFC), conducted between 2013 and 2017 to evaluate blind galaxy cluster detection algorithms for the *Euclid* wide photometric survey (15,000 deg$^2$ in the optical VIS band and near-infrared $Y$, $J$, and $H$ bands).[^raw] Six independent detection algorithms—spanning photometric redshift tomography, optimal matched filtering, hierarchical clustering, adaptive wavelets, and friends-of-friends techniques—were applied blindly to a 300 deg$^2$ *Euclid*-like mock galaxy catalog extending to $z > 2.5$ with realistic photometric redshifts generated via `PhotReal` from combined *Euclid* $YJH$ and ground-based $grizY$ photometry.[^raw]

Detections were matched against the known mock halo catalog down to $M > 10^{13.25}\,\mathrm{M}_\odot$ ($M_{200} > 10^{13.15}\,\mathrm{M}_\odot$ on average), using multiple matching procedures to quantify matching-related systematics on completeness at $<3\%$ across the probed mass range.[^raw] Three of the six algorithms achieved $>80\%$ completeness at a mean purity of $80\%$ down to $10^{14}\,\mathrm{M}_\odot$ and up to $z = 2$.[^raw] Based on these relative performance benchmarks, the **AMICO** (Adaptive Matched Identifier of Clustered Objects; matched filtering) and **PZWav** (adaptive wavelet) codes were selected for implementation in the *Euclid* cluster pipeline, supporting forecasts of $>10^5$ detected clusters down to $10^{13.5}\,\mathrm{M}_\odot$ and $z = 2$.[^raw]

## Key Claims & Measurements
- **Survey depth and footprint:** The *Euclid* wide survey covers 15,000 deg$^2$ down to magnitude 24.5 in VIS ($10\sigma$ extended) and magnitude 24 in $Y, J, H$ ($5\sigma$ point-source), complemented by ~40 deg$^2$ deep surveys reaching two magnitudes deeper.[^raw]
- **Spectroscopic complement:** The NISP slitless spectrograph will detect $\mathrm{H}\alpha$ emission down to $2 \times 10^{-16}\,\mathrm{erg\,s^{-1}\,cm^{-2}}$ ($5 \times 10^{-17}\,\mathrm{erg\,s^{-1}\,cm^{-2}}$ in the deep survey) over $0.9 < z < 1.8$, aiding purity by rejecting false redshift associations.[^raw]
- **Benchmark completeness and purity:** Three of the six competing algorithms reach $>80\%$ completeness at $80\%$ mean purity down to $M \sim 10^{14}\,\mathrm{M}_\odot$ up to $z = 2$.[^raw]
- **Matching systematic uncertainty:** Testing multiple cluster-to-halo matching procedures yields a mass-dependent systematic bias on completeness of $<3\%$ over the considered mass range ($M > 10^{13.25}\,\mathrm{M}_\odot$).[^raw]
- **Purity-threshold sensitivity:** Raising the purity requirement from $80\%$ to $90\%$ over $z_{\rm true} = [0, 2]$ reduces average completeness by a factor of $\sim 1.4$ for $M > 10^{14}\,\mathrm{M}_\odot$, and by a factor of $\sim 1.03$ for $M > 10^{14.5}\,\mathrm{M}_\odot$.[^raw]
- **Algorithm selection:** **AMICO** and **PZWav** were selected from the six CFC finalists (eight codes tested across all four challenges) for integration into the *Euclid* pipeline.[^raw]
- **Expected cluster yield:** *Euclid* has the potential to detect $>10^5$ galaxy clusters up to $z = 2$ and down to $10^{13.5}\,\mathrm{M}_\odot$, consistent with analytical selection functions used in cosmological forecasts.[^raw]

## Key Equations & Formalism
No displayed mathematical equations appear in the available paper text (abstract, introduction, discussion excerpt, and conclusions); the formalism is specified through catalog selection cuts and performance criteria:[^raw]
- **Mock halo mass selection:**
  $$M > 10^{13.25}\,\mathrm{M}_\odot \quad (\langle M_{200} \rangle > 10^{13.15}\,\mathrm{M}_\odot)$$
  where $M$ is the mock cluster halo mass and $M_{200}$ is the corresponding spherical overdensity mass.[^raw]
- **Cosmological simulation baseline:**
  $$\Omega_{\rm m} = 0.25, \qquad \sigma_8 = 0.9$$
  assumed by the light-cone mock, compared against *Planck* 2015 values ($\Omega_{\rm m} = 0.3156 \pm 0.0091$, $\sigma_8 = 0.831 \pm 0.013$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M$ | Mock cluster halo mass | $\mathrm{M}_\odot$ |
| $M_{200}$ | Spherical overdensity halo mass (200$\times$ background/critical density) | $\mathrm{M}_\odot$ |
| $M_{500}$ | Spherical overdensity halo mass (500$\times$ background/critical density) | $\mathrm{M}_\odot$ |
| $z$ | Redshift | dimensionless |
| $z_{\rm true}$ | True redshift of mock galaxy cluster | dimensionless |
| $\Omega_{\rm m}$ | Cosmic matter density parameter | dimensionless |
| $\sigma_8$ | Linear matter fluctuation amplitude on $8\,h^{-1}\mathrm{Mpc}$ scales | dimensionless |
| $\gamma$ | Linear growth rate index parameter | dimensionless |
| $Y, J, H$ | *Euclid* NISP near-infrared photometric bands | AB mag |
| $g, r, i, z, Y$ | Ground-based complementary photometric bands | AB mag |

## Data, Mocks & Tools Used
- [Euclid](../entities/euclid.md) — Space-based wide (15,000 deg$^2$) and deep (~40 deg$^2$) optical/NIR survey mission for which cluster detection algorithms are being selected.[^raw]
- [AMICO](../entities/amico.md) — Adaptive Matched Identifier of Clustered Objects; matched-filtering cluster finder selected for the *Euclid* pipeline.[^raw]
- [PZWav](../entities/pzwav.md) — Adaptive wavelet cluster finder selected for the *Euclid* pipeline.[^raw]
- **PhotReal** (`entities/photreal`, candidate) — Photometric redshift simulation tool applied to the *Euclid* wide light-cone (300 deg$^2$, $z > 2.5$) using *Euclid* $YJH$ and ground-based $grizY$ bands.[^raw]

## Entities Mentioned
- [Euclid](../entities/euclid.md) — Target ESA wide and deep optical/NIR cosmology survey.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Ground-based photometric survey providing complementary imaging for photometric redshifts.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Ground-based survey providing complementary optical imaging for *Euclid* photometric redshifts.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Reference CMB cosmological parameter constraints ($\Omega_{\rm m}$, $\sigma_8$) and tSZ cluster catalog context.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Cited as an optical cluster detection benchmark.[^raw]
- **J-PAS** (`entities/j-pas`, candidate) — Ground-based photometric survey cited for complementary photometric redshifts and high-$z$ cluster detection.[^raw]
- [WFIRST](../entities/wfirst.md) — Future wide-field NIR space survey cited alongside *Euclid* and LSST.[^raw]
- [JWST](../entities/jwst.md) — Future facility expected to characterize high-redshift cluster properties.[^raw]

## Concepts Covered
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Cluster counts as a probe of dark energy, growth factor $\gamma$, and extensions of $\Lambda$CDM.[^raw]
- [Optical cluster selection bias](../concepts/optical-selection-bias.md) — Characterization of completeness, purity, and selection function systematics ($<3\%$ matching bias).[^raw]
- [Mass-observable / richness-mass scaling relation](../concepts/mass-richness-relation.md) — Rest-frame optical richness as primary mass proxy requiring calibration and scatter modeling.[^raw]
- [Optical richness estimator](../concepts/cluster-richness.md) — Primary optical/NIR cluster mass proxy for *Euclid* cluster cosmology.[^raw]
- [Stacked cluster weak lensing excess surface mass density](../concepts/weak-lensing-deltasigma.md) — Internal stacked weak-lensing mass calibration in *Euclid*.[^raw]
- [Multiwavelength calibration](../concepts/multiwavelength-calibration.md) — Synergy of optical richness with X-ray, tSZ, and spectroscopic velocity dispersions.[^raw]
- [Line-of-sight projection effects](../concepts/projection-effects.md) — Correlated and uncorrelated background structures along the line of sight affecting optical cluster finding.[^raw]
- [Halo mass function](../concepts/halo-mass-function.md) — Required theoretical ingredient for cluster-count cosmology.[^raw]

## Limitations & Caveats
- **Mock cosmology mismatch:** The simulation uses $\Omega_{\rm m} = 0.25$ and $\sigma_8 = 0.9$, differing from *Planck* 2015 constraints ($\Omega_{\rm m} = 0.3156$, $\sigma_8 = 0.831$), which reduces line-of-sight projection effects and alters overall cluster counts.[^raw]
- **High-redshift cluster modeling uncertainty:** Physical properties of distant clusters (space densities, structural profiles, star formation rates) are not yet fully understood, so absolute performance estimates from mocks must be treated with caution.[^raw]
- **Photometric band and spectroscopic exclusions:** Mock photometric redshifts used $YJH + grizY$ without $u$-band data (which would improve photo-$z$ quality) and without *Euclid* NISP spectroscopy ($0.9 < z < 1.8$), making the purity/completeness estimates conservative.[^raw]
- **Mass cut and footprint edge effects:** Restricting the truth catalog to $M > 10^{13.25}\,\mathrm{M}_\odot$ and excluding clusters whose central galaxy falls outside the 300 deg$^2$ footprint causes lower-mass or edge detections to appear as impurities, though tests show edge effects are subdominant.[^raw]

## Key Figures
- `Centroid_reconstruction_scatterplot_mock1_adi_distance_Centrale.pdf` — Centroid reconstruction scatter plot for mock 1 (algorithm `adi`).[^raw]
- `Centroid_reconstruction_scatterplot_mock1_agob_distance_Centrale.pdf` — Centroid reconstruction scatter plot for mock 1 (algorithm `agob`).[^raw]
- `Centroid_reconstruction_scatterplot_mock1_cbe_distance_Centrale.pdf` — Centroid reconstruction scatter plot for mock 1 (algorithm `cbe`).[^raw]
- `Centroid_reconstruction_scatterplot_mock1_fbe_distance_Centrale.pdf` — Centroid reconstruction scatter plot for mock 1 (algorithm `fbe`).[^raw]
- `Centroid_reconstruction_scatterplot_mock1_fdu_distance_Centrale.pdf` — Centroid reconstruction scatter plot for mock 1 (algorithm `fdu`).[^raw]
- `Centroid_reconstruction_scatterplot_mock1_sfa_distance_Centrale.pdf` — Centroid reconstruction scatter plot for mock 1 (algorithm `sfa`).[^raw]
- `Completeness_1d_mock1_adi_distance_Centrale.pdf` — 1D completeness curve for mock 1 (algorithm `adi`).[^raw]
- `Completeness_1d_mock1_agob_distance_Centrale.pdf` — 1D completeness curve for mock 1 (algorithm `agob`).[^raw]
- `Completeness_1d_mock1_cbe_distance_Centrale.pdf` — 1D completeness curve for mock 1 (algorithm `cbe`).[^raw]
- `Completeness_1d_mock1_fbe_distance_Centrale.pdf` — 1D completeness curve for mock 1 (algorithm `fbe`).[^raw]
- `Completeness_1d_mock1_fdu_distance_Centrale.pdf` — 1D completeness curve for mock 1 (algorithm `fdu`).[^raw]
- `Completeness_1d_mock1_sfa_distance_Centrale.pdf` — 1D completeness curve for mock 1 (algorithm `sfa`).[^raw]
- `Completeness_2d_mock1_adi_distance_Centrale.pdf` — 2D completeness map in mass and redshift for mock 1 (algorithm `adi`).[^raw]
- `Completeness_2d_mock1_agob_distance_Centrale.pdf` — 2D completeness map in mass and redshift for mock 1 (algorithm `agob`).[^raw]
- `Completeness_2d_mock1_cbe_distance_Centrale.pdf` — 2D completeness map in mass and redshift for mock 1 (algorithm `cbe`).[^raw]

[^raw]: Euclid Collaboration (2019). "Euclid preparation. III. Galaxy cluster detection in the wide photometric survey, performance and algorithm selection." 2019A&A...627A..23E.
