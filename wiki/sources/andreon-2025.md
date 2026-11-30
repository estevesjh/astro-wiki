---
type: Source
title: "Gravity-selected Cluster Samples: A New Take on the Compton-y─Mass Relation"
description: "Uses a shear-selected sample of 13 galaxy clusters with HSC weak-lensing masses and ACT Compton-Y measurements to show that ICM-selected samples underestimate scatter, miss a low-Compton-Y population, and carry a hydrostatic mass bias of (1 - b) = 0.72 ± 0.09."
tags: ["cluster-cosmology", "sunyaev-zeldovich", "weak-lensing"]
aliases: ["2025ApJ...985...78A", "2505.06352"]
bibcode: "2025ApJ...985...78A"
arxiv: "2505.06352"
doi: "10.3847/1538-4357/adc71e"
year: 2025
first_author: "Andreon, S."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:21:47Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025ApJ...985...78A"
sources:
  - id: "raw"
    resource: "../../raw/2025ApJ...985...78A"
    title: "Gravity-selected Cluster Samples: A New Take on the Compton-y─Mass Relation"
    author: "human:andreon"
    last_modified: "2025-01-01T00:00:00Z"
---

# Andreon (2025): Gravity-selected Cluster Samples: A New Take on the Compton-y─Mass Relation

## Summary

Most empirical scaling relations between intracluster medium (ICM) observables and cluster mass rely on ICM-selected samples (X-ray or Sunyaev-Zeldovich), which require modeling both the detection probability $p(\mathrm{det}\mid\theta)$ and the underlying parameter distribution $p(\theta)$ below the survey threshold.[^raw] To avoid ICM selection biases altogether, this work studies a gravity-selected sample of 13 galaxy clusters drawn from the Oguri et al. (2021) shear-peak catalog with weak-lensing signal-to-noise $S/N > 7.001$ and photometric redshifts $0.12 < z_{\mathrm{phot}} < 0.4$ in the overlap of the HSC DR1 shape catalog and ACT Compton-$y$ maps (excluding three peaks belonging to the merging Abell 1881 system).[^raw] Spectroscopic redshifts are measured from SDSS DR18, weak-lensing masses $M_{200}$ are derived by fitting NFW profiles to HSC tangential shear profiles over $350\,\mathrm{kpc}$ to $3.5\,\mathrm{Mpc}$ with a Tinker et al. (2008) mass-function prior for Eddington-bias correction, and spherical Compton $Y_{{\rm sph},200}$ fluxes are extracted from ACT maps within $r_{200,{\rm wl}}$.[^raw]

Comparing the gravity-selected clusters—supplemented by 8 X-ray-selected LoCuSS clusters from Okabe & Smith (2016) in the same $S/N$ and redshift range—against 71 ICM-selected clusters from Planck Collaboration XX (2014) and literature scaling relations at a fiducial redshift $z = 0.25$, the authors find that ICM-selected analyses fail to capture the full diversity of the cluster population.[^raw] Even after accounting for selection effects and a hydrostatic mass bias of $(1 - b) = 0.72 \pm 0.09$, ICM-selected scaling relations exhibit an excessively large intercept, overly low scatter, and miss a secondary population of clusters with unusually small Compton $Y$ for their mass.[^raw] This low-$Y$ population comprises $13^{+10}_{-8}\%$ of the cluster population, with O19 ($z_{\mathrm{spec}} = 0.422$, $\log M_{200}/M_\odot = 15.06 \pm 0.10$, $\log Y_{200}/\mathrm{Mpc}^2 = -5.05 \pm 0.40$) serving as the only currently secure representative.[^raw]

## Key Claims & Measurements

- **Gravity-selected sample size and selection:** 13 clusters from the Oguri et al. (2021) HSC shear-peak catalog with $S/N > 7.001$ and $0.12 < z_{\mathrm{phot}} < 0.4$ inside the ACT and HSC DR1 footprints, after excluding 3 peaks (O20, O34, O37) associated with the merging system Abell 1881.[^raw]
- **Complementary X-ray-selected sample:** 8 LoCuSS clusters from Okabe & Smith (2016) with $S/N > 7.001$ and $0.12 < z < 0.4$ within the ACT footprint, using Subaru Suprime-Cam weak-lensing masses.[^raw]
- **Mass range of the gravity-selected sample:** $\log M_{200}/M_\odot$ spans from $14.24 \pm 0.22$ (O26) to $15.06 \pm 0.10$ (O19), with spherical Compton $Y$ spanning $\log Y_{200}/\mathrm{Mpc}^2$ from $-5.31 \pm 0.23$ (O26) to $-4.25 \pm 0.08$ (O27), plus a 95% upper limit of $\log Y_{200}/\mathrm{Mpc}^2 < -4.96$ for O40.[^raw]
- **Hydrostatic mass bias:** Comparing the gravity-selected and ICM-selected scaling relations yields a mass bias factor of $(1 - b) = 0.72 \pm 0.09$.[^raw]
- **Broader scatter and secondary low-$Y$ population:** Gravity-selected clusters show broader scatter in the $Y$–$M$ relation than ICM-selected samples, and $13^{+10}_{-8}\%$ of the population belongs to a secondary population with unusually small Compton $Y$ for its mass.[^raw]
- **O19 as a secure low-$Y$ outlier:** O19 ($z_{\mathrm{spec}} = 0.422$, $\log M_{200}/M_\odot = 15.06 \pm 0.10$, $\log Y_{200}/\mathrm{Mpc}^2 = -5.05 \pm 0.40$) has a Compton $Y$ signal smaller than expected for a cluster of one-third its estimated mass.[^raw]
- **Insensitivity to $S/N$ selection cut:** Simulations drawing from the Tinker et al. (2008) mass function show that applying an $S/N > 5$ selection cut leaves Eddington-corrected masses unbiased, with any residual offset an order of magnitude smaller than the mass uncertainties.[^raw]
- **Comparison with high-$z$ richness-selected results:** The $13^{+10}_{-8}\%$ low-$Y$ fraction at $z \sim 0.25$ is significantly smaller than the $57\%$ fraction reported by Orlowski-Scherer et al. (2021) at $z \sim 1$, which may reflect evolution over 5 Gyr or line-of-sight projection contamination in optical richness at $z \sim 1$.[^raw]

## Key Equations & Formalism

- **Spherical-to-cylindrical Compton $Y$ conversion:** Spherical Compton $Y$ within $r_{200,{\rm wl}}$ is obtained from the cylindrical aperture measurement using a universal pressure profile (Arnaud et al. 2010):
  $$Y_{{\rm sph},200} = \frac{Y_{{\rm cyl},200}}{1.05}$$
  where $Y_{{\rm cyl},200}$ is the cylindrical Compton $Y$ measured in ACT maps within $r_{200,{\rm wl}}$.[^raw]

- **Self-similar redshift scaling to the fiducial epoch:** Within the sampled redshift range, Compton $Y$ measurements are scaled to the fiducial redshift $z = 0.25$ assuming self-similar evolution:
  $$Y(z = 0.25) \propto Y(z)\,E(z)^{-2/3}$$
  where $E(z) = H(z)/H_0$ in the assumed flat $\Lambda$CDM cosmology ($\Omega_M = 0.3$, $\Omega_\Lambda = 0.7$, $H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$).[^raw]

- **Tangential shear radial binning:** Tangential shear profiles are computed in equal logarithmic radial bins over $350\,\mathrm{kpc} < r < 3.5\,\mathrm{Mpc}$:
  $$\Delta \log r = 0.125$$
  with an assumed $20\%$ intrinsic scatter in the cluster lensing signal due to triaxiality, elongation, and correlated halos.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200}$ | Weak-lensing cluster mass within $r_{200}$ | $M_\odot$ ($\log_{10}$ in Table 1) |
| $r_{200,{\rm wl}}$ | Cluster overdensity radius ($\Delta = 200$) from weak lensing | $\mathrm{Mpc}$ |
| $Y_{{\rm cyl},200}$ | Cylindrical Compton $Y$ parameter within $r_{200,{\rm wl}}$ | $\mathrm{Mpc}^2$ |
| $Y_{{\rm sph},200}$ | Spherical Compton $Y$ parameter within $r_{200,{\rm wl}}$ | $\mathrm{Mpc}^2$ ($\log_{10}$ in Table 1) |
| $1 - b$ | Hydrostatic-to-true mass bias factor | dimensionless |
| $S/N$ | Weak-lensing peak detection signal-to-noise ratio | dimensionless |
| $z_{\mathrm{phot}}$ | Cluster photometric redshift | dimensionless |
| $z_{\mathrm{spec}}$ | Cluster spectroscopic redshift from SDSS DR18 | dimensionless |
| $E(z)$ | Dimensionless Hubble parameter $H(z)/H_0$ | dimensionless |
| $p(\mathrm{det}\mid\theta)$ | Detection probability given cluster parameters $\theta$ | dimensionless |

## Data, Mocks & Tools Used

- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — DR1 shape catalog (Mandelbaum et al. 2018) and Oguri et al. (2021) shear-peak catalog used for gravity selection and tangential shear profiles.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — ACT Compton-$y$ maps (Coulton et al. 2023, 2024) used to measure $Y_{{\rm cyl},200}$ and $Y_{{\rm sph},200}$.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS DR18 spectroscopy used to determine spectroscopic redshifts for all 13 gravity-selected clusters.[^raw]
- [Subaru Telescope](../entities/subaru.md) — Suprime-Cam weak-lensing masses from Okabe & Smith (2016) for the 8 X-ray-selected clusters and HSC SSP observations for the gravity-selected sample.[^raw]
- [LoCuSS](../entities/locuss.md) — 8 X-ray-selected clusters from Smith et al. (2016) / Okabe & Smith (2016) used as a complementary comparison sample.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — 71 ICM-selected clusters from Planck Collaboration XX (2014) used as the primary ICM-selected comparison sample.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — KiDS shear data (Kuijken et al. 2019) used as an independent consistency check on tangential shear profiles for 9 clusters.[^raw]
- [pixell](../entities/pixell.md) — Python package used to extract aperture Compton $Y$ fluxes while accounting for the rectangular projection of ACT maps.[^raw]

## Entities Mentioned

- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Source of the DR1 shape catalog and shear-selected cluster catalog.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Source of the Compton-$y$ maps.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Source of DR18 spectroscopic redshifts.[^raw]
- [Subaru Telescope](../entities/subaru.md) — Facility for HSC and Suprime-Cam imaging.[^raw]
- [LoCuSS](../entities/locuss.md) — X-ray-selected cluster sample for comparison.[^raw]
- [ROSAT](../entities/rosat.md) — Parent X-ray selection survey for the LoCuSS sample.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — ICM-selected comparison sample (Planck Collaboration XX 2014).[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Independent shear cross-check for 9 of the 13 clusters.[^raw]
- [Euclid Mission](../entities/euclid.md) — Cited via Giocoli et al. (2024) for NFW mass-concentration fitting bias estimates.[^raw]

## Concepts Covered

- [Sunyaev-Zeldovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Compton $Y$ measurements and $Y$–$M$ scaling relation.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Constrained to $(1 - b) = 0.72 \pm 0.09$ by comparing gravity-selected and ICM-selected scaling relations.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Fitted to tangential shear profiles over $350\,\mathrm{kpc}$–$3.5\,\mathrm{Mpc}$ to derive $M_{200}$.[^raw]
- [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — Dutton & Macciò (2014) relation adopted in NFW shear profile fits.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Tinker et al. (2008) mass function used as the prior for Eddington-bias correction.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Tangential shear profiles and weak-lensing mass estimation.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint comparison of weak-lensing masses, SZ Compton $Y$, and X-ray-selected clusters.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Discussed in relation to line-of-sight elongation ($<20\%$ mass effect, smaller on $Y$) and $z\sim 1$ richness contamination.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Used for initial sample selection ($0.12 < z_{\mathrm{phot}} < 0.4$), with O19 scattering to $z_{\mathrm{spec}} = 0.422$.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Discussed in comparison with Orlowski-Scherer et al. (2021) at $z \sim 1$.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Prior-based Eddington correction and posterior summarization.[^raw]

## Limitations & Caveats

- **Small sample size:** The gravity-selected sample contains 13 clusters, with only one secure member (O19) of the secondary low-$Y$ population, yielding broad uncertainties on the secondary population fraction ($13^{+10}_{-8}\%$).[^raw]
- **Exclusion of merging complex:** Three shear peaks (O20, O34, O37) corresponding to the merging system Abell 1881 were excluded because spherical symmetry cannot be assumed at $r_{200}$, though this exclusion is independent of Compton $Y$.[^raw]
- **Upper limit for O40:** Only a 95% upper limit ($\log Y_{200}/\mathrm{Mpc}^2 < -4.96$) could be measured for O40, which is retained to avoid selection bias.[^raw]
- **Neglected covariances:** Uncorrelated large-scale structure cosmic shear covariance and radial covariance between $Y_{{\rm cyl},200}$ and $M_{200}$ are found to be small and neglected in the analysis.[^raw]
- **Fixed cosmology and self-similar evolution:** The analysis assumes $\Omega_M = 0.3$, $\Omega_\Lambda = 0.7$, $H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ and $E(z)^{-2/3}$ evolution to $z = 0.25$, noting that keeping the fiducial redshift near the sample mean minimizes sensitivity to the assumed evolution slope.[^raw]

## Key Figures

- `O12.png`, `O15.png`, `O19.png`, `O21.png`, `O22.png`, `O26.png`, `O27.png` — $32\times 32\,\mathrm{arcmin}$ ACT Compton-$y$ map cutouts for gravity-selected clusters in the sample, with circles marking $r_{200}$.[^raw]
- `A68.png`, `A209.png`, `A267.png`, `A383.png`, `A1689.png`, `A1835.png`, `A2204.png`, `A2390.png` — $32\times 32\,\mathrm{arcmin}$ ACT Compton-$y$ map cutouts for the 8 X-ray-selected LoCuSS comparison clusters, displayed on the same intensity scale.[^raw]

[^raw]: Andreon, S. (2025). "Gravity-selected Cluster Samples: A New Take on the Compton-y─Mass Relation." 2025ApJ...985...78A.
