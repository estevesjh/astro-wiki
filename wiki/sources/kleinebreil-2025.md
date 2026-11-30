---
type: Source
title: "The SRG/eROSITA All-Sky Survey: Weak lensing of eRASS1 galaxy clusters in KiDS-1000 and consistency checks with DES Y3 and HSC-Y3"
description: "Weak-lensing mass calibration of eRASS1 galaxy clusters using KiDS-1000 shear and obscuration-corrected contamination profiles, with cross-survey consistency checks against DES Y3 and HSC-Y3."
tags: ["cluster-cosmology", "weak-lensing", "x-ray-clusters", "author-selection"]
author_selection: true
aliases: ["2025A&A...695A.216K", "2402.08456"]
bibcode: "2025A&A...695A.216K"
arxiv: "2402.08456"
doi: "10.48550/arXiv.2402.08456"
year: 2025
first_author: "Kleinebreil, F."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T13:29:41Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025A&A...695A.216K"
sources:
  - id: "raw"
    resource: "../../raw/2025A&A...695A.216K"
    title: "The SRG/eROSITA All-Sky Survey: Weak lensing of eRASS1 galaxy clusters in KiDS-1000 and consistency checks with DES Y3 and HSC-Y3"
    author: "human:kleinebreil"
    last_modified: "2025-01-01T00:00:00Z"
---

# Kleinebreil (2025): The SRG/eROSITA All-Sky Survey: Weak lensing of eRASS1 galaxy clusters in KiDS-1000 and consistency checks with DES Y3 and HSC-Y3

## Summary

This paper measures the weak-lensing (WL) tangential reduced shear profiles around galaxy clusters from the first eROSITA All-Sky Survey in the Western Galactic Hemisphere (eRASS1) using background galaxies from the fourth data release of the Kilo-Degree Survey (KiDS-1000), contributing to the calibration of the eRASS1 X-ray photon count rate to halo mass scaling relation.[^raw] Rather than applying aggressive color or photo-$z$ cuts that would invalidate cosmic-shear calibrations, the authors retain the five KiDS-1000 tomographic redshift bins and model cluster member contamination directly from radial background galaxy number density profiles.[^raw] To account for optical obscuration by cluster and foreground galaxies, they inject simulated galaxies into KiDS-1000 $r$-band mosaics with *GalSim* and construct a global detection-probability and contamination model parameterized by cluster redshift and optical richness $\lambda$.[^raw]

The extracted shear profiles, contamination model, and lens sample selection are analyzed within a Bayesian population model, with the WL mass bias parameter $b_\mathrm{WL}$ calibrated against synthetic shear profiles from mock cluster catalogues.[^raw] Exploiting the sky overlap of KiDS-1000 South with DES Y3 and KiDS-1000 North with HSC-Y3, the paper also performs cross-survey consistency checks comparing contamination-corrected density contrast profiles, scaled Einstein radii, and individual X-ray count rate–mass scaling relation posteriors, finding statistical agreement across all three Stage-III weak-lensing surveys.[^raw]

## Key Claims & Measurements

- **Overlap sample size:** Out of 5,263 clusters and groups in the eRASS1 cosmology sample ($0.1 < z_\mathrm{cl} < 0.8$), 237 clusters overlap with KiDS-1000 after excluding objects with $>50\%$ masked area in the shear measurement region (101 in KiDS-North and 136 in KiDS-South).[^raw]
- **Radial measurement range:** Tangential reduced shear is measured in 8 geometric radial bins of width $250\ \mathrm{kpc}$ spanning $500\ \mathrm{kpc}$ to $2.5\ \mathrm{Mpc}$ to balance signal-to-noise against miscentering and non-NFW profile deviations in cluster cores.[^raw]
- **Optical obscuration bias:** From *GalSim* image injections into KiDS-1000 $r$-band mosaics, the weighted background source detection probability drops by $5$–$12\%$ at $R = 1\ \mathrm{Mpc}$ due to obscuration by cluster and foreground galaxies, depending on tomographic bin, $z_\mathrm{cl}$, and $\lambda$.[^raw]
- **Contamination regime:** Cluster member contamination has a major impact whenever the separation between the cluster redshift $z_\mathrm{cl}$ and the lower photo-$z$ boundary of a tomographic bin satisfies $\Delta z \lesssim 0.2$.[^raw]
- **Systematic error budget:** Calibration of $b_\mathrm{WL}$ on mock observations shows that hydrodynamical modelling uncertainties are sub-dominant in KiDS-1000; multiplicative shear bias uncertainty dominates the systematic error budget at low cluster redshifts, whereas contamination model uncertainty dominates at high redshifts.[^raw]
- **Cross-shear null test:** Visual inspection of the stacked reduced cross-shear profiles across the full cluster sample shows consistency with zero and no radial trend.[^raw]
- **Cross-survey consistency:** Differences in contamination-corrected differential surface mass density profiles for common clusters between KiDS-1000, DES Y3, and HSC-Y3—evaluated via bootstrapping on the union of background sources—are consistent with zero, scaled Einstein radii show no redshift- or richness-dependent biases, and individual count rate–mass scaling relations are statistically consistent.[^raw]

## Key Equations & Formalism

- **Reduced shear and observed ellipticity:**
  $$g = \frac{\gamma}{1 - \kappa}\,, \qquad \epsilon_\mathrm{obs} = \frac{\epsilon_\mathrm{orig} + g}{1 + g^*\epsilon_\mathrm{orig}} \approx \epsilon_\mathrm{orig} + g$$
  where $\gamma$ is the shear, $\kappa$ is the convergence, $\epsilon_\mathrm{orig}$ is the intrinsic galaxy ellipticity (assumed to have $\langle \epsilon_\mathrm{orig} \rangle = 0$), and $\epsilon_\mathrm{obs}$ is the observed ellipticity.[^raw]
- **Tangential and cross reduced-shear decomposition:**
  $$g_\mathrm{t} = -g_1 \cos 2\Phi - g_2 \sin 2\Phi\,, \qquad g_\mathrm{x} = +g_1 \sin 2\Phi - g_2 \cos 2\Phi$$
  where $g_1, g_2$ are the Cartesian reduced-shear components and $\Phi$ is the azimuthal angle of the background galaxy relative to the cluster centre.[^raw]
- **Tomographic tangential reduced shear estimator:**
  $$g_{\mathrm{t},b}(R) = \frac{\sum_i w_i \epsilon_{\mathrm{t},i}}{\sum_i w_i (1 + m_b)}\,, \qquad \sigma(g_\mathrm{t}) = \frac{1}{\sqrt{\sum_i w_i}}$$
  where the sum runs over galaxies $i$ in tomographic bin $b$ and a $250\ \mathrm{kpc}$-wide annulus around projected radius $R$, $w_i$ are the *lens*fit lensing weights, $\epsilon_{\mathrm{t},i}$ are the tangential ellipticities, and $m_b$ is the multiplicative shear bias for bin $b$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z_\mathrm{cl}$ | Galaxy cluster redshift | dimensionless ($0.1 < z_\mathrm{cl} < 0.8$) |
| $\lambda$ | Cluster optical richness from adapted redMaPPer | dimensionless |
| $R$ | Projected cluster-centric radius | $\mathrm{kpc}$ or $\mathrm{Mpc}$ ($0.5$–$2.5\ \mathrm{Mpc}$) |
| $g$, $g_\mathrm{t}$, $g_\mathrm{x}$ | Reduced shear, tangential and cross components | dimensionless |
| $\gamma$, $\kappa$ | Gravitational shear and convergence | dimensionless |
| $\epsilon_\mathrm{obs}$, $\epsilon_\mathrm{orig}$, $\epsilon_\mathrm{t}$ | Observed, intrinsic, and tangential galaxy ellipticity | dimensionless |
| $w_i$ | Individual galaxy shape lensing weight | dimensionless |
| $m_b$ | Multiplicative shear bias in tomographic bin $b$ | dimensionless |
| $b_\mathrm{WL}$ | Weak-lensing mass bias parameter | dimensionless |
| $\Delta z$ | Separation between $z_\mathrm{cl}$ and lower photo-$z$ bin edge | dimensionless |

## Data, Mocks & Tools Used

- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — Provides the eRASS1 cosmology cluster sample (5,263 clusters, 237 overlapping KiDS-1000).[^raw]
- **KiDS-1000** (`entities/kids-1000`, candidate) — Primary weak-lensing shape and 9-band photo-$z$ dataset ($1006\ \mathrm{deg}^2$, ~21 million galaxies in 5 SOM-calibrated tomographic bins).[^raw]
- [DES Year 3](../entities/des-y3.md) — Stage-III weak-lensing dataset (~100 million galaxies via *Metacalibration*) overlapping KiDS-South for consistency checks.[^raw]
- [HSC-Y3](../entities/hsc-y3.md) — Stage-III weak-lensing dataset ($19.9\ \mathrm{arcmin}^{-2}$ effective density, $i < 24.5$) overlapping KiDS-North for consistency checks.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Adapted and applied to DESI Legacy Survey DR10 to assign optical redshifts and richnesses $\lambda$ to eRASS1 clusters.[^raw]
- [GalSim](../entities/galsim.md) — Used to inject simulated galaxy images into KiDS-1000 $r$-band mosaics to calibrate optical obscuration.[^raw]

## Entities Mentioned

- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — X-ray all-sky survey supplying the cluster cosmology sample.[^raw]
- **KiDS-1000** (`entities/kids-1000`, candidate) — Fourth data release of the Kilo-Degree Survey conducted with VST/OmegaCAM.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Wide-area optical survey; [DES Year 3](../entities/des-y3.md) overlaps KiDS-South.[^raw]
- [HSC-Y3](../entities/hsc-y3.md) — Three-year weak-lensing shape catalogue from Subaru Hyper Suprime-Cam overlapping KiDS-North.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Red-sequence cluster finder adapted for eRASS1 optical confirmation.[^raw]
- **DESI Legacy Survey DR10** (`entities/desi-legacy-survey`, candidate) — Optical imaging dataset used for eRASS1 cluster photo-$z$ and richness estimation.[^raw]
- [Dark Energy Task Force (DETF)](../entities/detf.md) — Defines the Stage-III weak-lensing survey classification for DES, KiDS, and HSC.[^raw]
- [Magneticum](../entities/magneticum.md) and [IllustrisTNG](../entities/illustristng.md) — Cosmological hydrodynamical simulations referenced as context for cosmic-web and cluster formation.[^raw]

## Concepts Covered

- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Calibrates the eRASS1 X-ray count rate–halo mass relation for cosmological inference.[^raw]
- [Stacked cluster weak lensing excess surface mass density (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — Compares contamination-corrected density contrast profiles across KiDS-1000, DES Y3, and HSC-Y3.[^raw]
- [Mass-observable / richness-mass scaling relation P(lambda|M,z)](../concepts/mass-richness-relation.md) — Tests individual survey constraints on the eRASS1 count rate–mass scaling relation.[^raw]
- [Cluster miscentering offset P(R_mis) and f_cen](../concepts/miscentering.md) — Motivates restricting shear measurements to $R \ge 500\ \mathrm{kpc}$ to reduce core NFW deviations.[^raw]
- [Optical richness estimator (lambda)](../concepts/cluster-richness.md) — Used alongside $z_\mathrm{cl}$ to parameterize the global KiDS-1000 contamination and obscuration model.[^raw]
- [Halo mass function dn/dM](../concepts/halo-mass-function.md) — Underlying cosmological probe motivating cluster mass calibration.[^raw]
- [Multiwavelength calibration](../concepts/multiwavelength-calibration.md) — Combines X-ray eRASS1 selection with optical weak-lensing mass calibration across three surveys.[^raw]

## Limitations & Caveats

- **Fiducial cosmology:** All calculations assume a fixed flat $\Lambda$CDM cosmology ($\Omega_\mathrm{M}=0.3$, $\Omega_\Lambda=0.7$, $H_0=70\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$) unless noted otherwise.[^raw]
- **Cluster-field shear calibration:** Stronger shears and higher blending in cluster fields may perturb cosmic-shear *lens*fit calibrations, though prior work indicates this effect is sub-dominant given current statistical uncertainties.[^raw]
- **Contamination and obscuration coupling:** Retaining cosmic-shear tomographic bins avoids custom redshift/shear recalibration but makes results sensitive to cluster member contamination for $\Delta z \lesssim 0.2$ and to $5$–$12\%$ obscuration losses at $1\ \mathrm{Mpc}$.[^raw]
- **Masking exclusion:** Clusters with $>50\%$ masked area in the KiDS-1000 shear measurement region are excluded from the analysis.[^raw]

## Key Figures

- `footprint.png` — Sky footprints of KiDS-1000 North and South, DES Y3 (overlapping KiDS-South), HSC S19/Y3 (overlapping KiDS-North), and the eRASS1 cluster sample.[^raw]
- `clsample.png` — Richness $\lambda$ and redshift $z_\mathrm{cl}$ distribution of the 237 eRASS1 clusters in the KiDS-1000 footprint and their division into test subsamples.[^raw]
- `f_of_zcl.png` — Cluster member contamination model behavior as a function of cluster redshift $z_\mathrm{cl}$.[^raw]
- `fprime_of_zcl.png` — Obscuration-corrected contamination model dependence on cluster redshift $z_\mathrm{cl}$.[^raw]
- `cont_demo.png` — Demonstration of the cluster member contamination profile modeling.[^raw]
- `cont_shift.png` — Impact of contamination correction shifts on the lensing signal.[^raw]
- `field_comp_ex.png` — Exemplary comparison of background galaxy number density profiles in cluster fields.[^raw]
- `bWL_KiDS.pdf` — Weak-lensing mass bias $b_\mathrm{WL}$ calibration for KiDS-1000 from mock cluster catalogues.[^raw]
- `bWL_HSC.pdf` — Weak-lensing mass bias $b_\mathrm{WL}$ calibration for HSC-Y3.[^raw]
- `goodness_of_fit_KIDSalone.pdf` — Goodness-of-fit diagnostics for the KiDS-1000-only eRASS1 weak-lensing mass calibration.[^raw]
- `SR_posterior_all.pdf` — Scaling relation parameter posteriors comparing KiDS-1000, DES Y3, and HSC-Y3.[^raw]
- `comp_KiDS_DES_means.pdf` — Consistency comparison of mean lensing/Einstein-radius observables between KiDS-1000 and DES Y3.[^raw]
- `comp_KiDS_DES_scatter.pdf` — Cluster-by-cluster comparison between KiDS-1000 and DES Y3.[^raw]
- `comp_KiDS_HSC_means.pdf` — Consistency comparison of mean lensing/Einstein-radius observables between KiDS-1000 and HSC-Y3.[^raw]
- `comp_KiDS_HSC_scatter.pdf` — Cluster-by-cluster comparison between KiDS-1000 and HSC-Y3.[^raw]

[^raw]: Kleinebreil, F. (2025). "The SRG/eROSITA All-Sky Survey: Weak lensing of eRASS1 galaxy clusters in KiDS-1000 and consistency checks with DES Y3 and HSC-Y3." 2025A&A...695A.216K.
