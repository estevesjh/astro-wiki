---
type: Source
title: "Mass calibration of DES Year-3 clusters via SPT-3G CMB cluster lensing"
description: "Measures the mean mass of DES Year-3 redMaPPer galaxy clusters at 10.2–12.4σ significance using CMB cluster lensing in two years of SPT-3G temperature data."
tags: ["cluster-cosmology", "cmb-cluster-lensing", "mass-calibration", "author-selection"]
author_selection: true
aliases: ["2024JCAP...07..024A", "2404.02153"]
bibcode: "2024JCAP...07..024A"
arxiv: "2404.02153"
doi: "10.48550/arXiv.2404.02153"
year: 2024
first_author: "Ansarinejad, B."
journal: "JCAP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:22:00Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024JCAP...07..024A"
sources:
  - id: "raw"
    resource: "../../raw/2024JCAP...07..024A"
    title: "Mass calibration of DES Year-3 clusters via SPT-3G CMB cluster lensing"
    author: "human:ansarinejad"
    last_modified: "2024-01-01T00:00:00Z"
---

# Ansarinejad (2024): Mass calibration of DES Year-3 clusters via SPT-3G CMB cluster lensing

## Summary
This work measures the mean cluster mass ($M_{200\mathrm{m}}$) of optically selected galaxy clusters from [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) catalogs using cosmic microwave background (CMB) cluster lensing in the first two years (2019–2020) of temperature observations from the [SPT-3G](../entities/spt-3g.md) Main survey.[^raw] After masking point sources and survey boundaries, the overlap between the $\sim 1500\,\mathrm{deg}^2$ SPT-3G Main field and the $\sim 5000\,\mathrm{deg}^2$ [Dark Energy Survey (DES)](../entities/des.md) footprint is $\sim 1350\,\mathrm{deg}^2$.[^raw] The analysis uses a gradient-aligned cutout-stacking estimator applied to minimum-variance combinations of 95, 150, and 220 GHz maps, with local CMB gradients estimated from a Wiener-filtered tSZ-nulled internal linear combination (ILC) map and foreground tSZ/CIB contamination removed by subtracting the mean of 25 randomly rotated cluster stacks.[^raw]

Across three richness $\lambda \geq 20$ [DES Year 3](../entities/des-y3.md) samples—Flux-Limited (8865 clusters), Volume-Limited (5391 clusters), and the baseline Volume&Redshift-Limited sample ($0.2 < z < 0.65$, 4450 clusters)—the CMB lensing dipole is detected at $12.4\sigma$, $10.5\sigma$, and $10.2\sigma$, respectively.[^raw] The resulting mean cluster masses achieve $8.0\%$–$9.8\%$ total precision, representing a factor of $\sim 2$ improvement over previous SPT CMB cluster lensing measurements and agreeing well with [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md)-calibrated [Mass-Richness Relation](../concepts/mass-richness-relation.md) constraints.[^raw] Splitting the baseline sample into three redshift and three richness bins yields $10$–$20\%$ mass constraints per bin, and forecasts show that full SPT-3G Main+Extended temperature and polarization data will reach a $5.7\%$ stacked mass constraint.[^raw]

## Key Claims & Measurements
- **Flux-Limited sample (8865 clusters, $\lambda \geq 20$, median $z \sim 0.61$):** CMB lensing dipole detected at $12.4\sigma$ with mean mass $M_{200\mathrm{m}} = 1.66 \pm 0.13\text{ [stat.]} \pm 0.03\text{ [sys.]} \times 10^{14}\,\mathrm{M}_\odot$ ($8.0\%$ precision).[^raw]
- **Volume-Limited sample (5391 clusters, $\lambda \geq 20$, median $z \sim 0.47$):** CMB lensing dipole detected at $10.5\sigma$ with mean mass $M_{200\mathrm{m}} = 1.97 \pm 0.18\text{ [stat.]} \pm 0.05\text{ [sys.]} \times 10^{14}\,\mathrm{M}_\odot$ ($9.5\%$ precision).[^raw]
- **Volume&Redshift-Limited baseline sample (4450 clusters, $0.2 < z < 0.65$, $\lambda \geq 20$):** CMB lensing dipole detected at $10.2\sigma$ with mean mass $M_{200\mathrm{m}} = 2.11 \pm 0.20\text{ [stat.]} \pm 0.05\text{ [sys.]} \times 10^{14}\,\mathrm{M}_\odot$ ($9.8\%$ precision).[^raw]
- **Subsample binning:** Dividing the Volume&Redshift-Limited sample into 3 redshift bins ($0.20<z<0.40$ with 1477 clusters; $0.40<z<0.53$ with 1480; $0.53<z<0.65$ with 1493) and 3 richness bins ($20<\lambda<24$ with 1491; $24<\lambda<32$ with 1530; $32<\lambda$ with 1429) yields $10$–$20\%$ mass precision per bin (mean $14\%$).[^raw]
- **Consistency with optical weak lensing:** Across the full samples and redshift/richness bins, measured masses agree with the [DES Year 1](../entities/des-y1.md) weak-lensing [Mass-Richness Relation](../concepts/mass-richness-relation.md), with only a $\sim 1.7\sigma$ lower mass in the lowest redshift bin ($0.20 < z < 0.40$).[^raw]
- **tSZ residual check:** Measuring the baseline sample mass directly on the tSZ-nulled ILC map gives consistent results with a factor of $\sim 2$ larger uncertainty due to higher map noise.[^raw]
- **Full-survey forecasts (2026 completion):** Combining temperature and polarization data yields projected stacked mass constraints of $6.4\%$ for SPT-3G Main ($1350\,\mathrm{deg}^2$, $1.6\,\mu\mathrm{K}\cdot\mathrm{arcmin}$), $11.8\%$ for SPT-3G Extended ($1420\,\mathrm{deg}^2$, $6.1\,\mu\mathrm{K}\cdot\mathrm{arcmin}$), and $5.7\%$ for Main+Extended ($2770\,\mathrm{deg}^2$).[^raw]

## Key Equations & Formalism
- **Wiener filter for local CMB gradient estimation** applied to $60'\times 60'$ cutouts of the tSZ-nulled ILC map:
  $$W_{\ell} = \begin{cases} C_{\ell}(C_{\ell}+N_{\ell})^{-1}, & \ell \leq 2000 \\ 0, & \text{otherwise} \end{cases}$$
  where $C_{\ell}$ and $N_{\ell}$ are the data and noise power spectra (with $N_{\ell}$ computed from half-difference maps), and the median gradient direction $\theta_{\triangledown} = \tan^{-1}(\triangledown_y / \triangledown_x)$ is measured in the central $6'\times 6'$ region.[^raw]
- **Background-subtracted stacked lensing dipole** from $10'\times 10'$ gradient-rotated cutouts $\mathbf{d}$:
  $$\mathbf{s} \equiv \mathbf{s_c} - \mathbf{s_r} = \frac{\sum^{N_{\textup{clus}}}_c w_c [\mathbf{d_c}-\langle \mathbf{d_c}\rangle]}{\sum^{N_{\textup{clus}}}_c w_c} - \frac{\sum^{N_{\textup{rand}}}_r w_r [\mathbf{d_r}-\langle \mathbf{d_r}\rangle]}{\sum^{N_{\textup{rand}}}_r w_r}$$
  where $N_{\textup{rands}} = 10 \times N_{\textup{clus}}$ random points are drawn from [DES Year 3](../entities/des-y3.md) random catalogs, and each cluster/random weight $w = w_n w_g$ combines inverse noise variance $w_n$ with the median local gradient magnitude $w_g = \sqrt{\triangledown_x^2 + \triangledown_y^2}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200\mathrm{m}}$ | Cluster mass within sphere of mean density $200\bar{\rho}_m(z)$ | $\mathrm{M}_\odot$ ($h=0.6774$, $\Omega_m=0.307$, $\Omega_\Lambda=0.693$) |
| $\lambda$ | [redMaPPer](../entities/redmapper.md) optical cluster richness | dimensionless ($\lambda \geq 20$ sample cut) |
| $z$ | Cluster photometric redshift | dimensionless ($\sigma_z/(1+z) = 0.006$–$0.008$) |
| $W_\ell$ | Wiener filter applied prior to gradient estimation | dimensionless ($\ell \leq 2000$) |
| $C_\ell, N_\ell$ | Data and half-difference noise CMB power spectra | $\mu\mathrm{K}^2$ |
| $\theta_\triangledown$ | Median local CMB gradient direction in central $6'\times 6'$ | radians |
| $w_n, w_g$ | Inverse noise variance and gradient-magnitude weights ($w = w_n w_g$) | $\mu\mathrm{K}^{-2}$, $\mu\mathrm{K}\,\mathrm{arcmin}^{-1}$ |
| $\mathbf{d_c}, \mathbf{d_r}$ | $10'\times 10'$ gradient-rotated cutouts at cluster and random locations | $\mu\mathrm{K}$ |
| $\mathbf{s_c}, \mathbf{s_r}, \mathbf{s}$ | Weighted cluster stack, random stack, and background-subtracted dipole | $\mu\mathrm{K}$ |
| $\mathbf{m}(M)$ | Noiseless simulated cluster-lensed dipole model | $\mu\mathrm{K}$ |

## Data, Mocks & Tools Used
- [SPT-3G](../entities/spt-3g.md) — 2019–2020 Main survey 95, 150, and 220 GHz temperature maps ($1.6', 1.2', 1.0'$ beams; $3.1\,\mu\mathrm{K}\cdot\mathrm{arcmin}$ combined depth; $300 < \ell_x < 13000$ bandpass; $0.5'$ pixels) and tSZ-nulled ILC map.[^raw]
- [DES Year 3](../entities/des-y3.md) — [redMaPPer](../entities/redmapper.md) cluster catalogs (Flux-Limited, Volume-Limited, Volume&Redshift-Limited) and Y3 random catalogs over $\sim 1350\,\mathrm{deg}^2$ overlap.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder defining the $\lambda \geq 20$ cluster samples.[^raw]
- **HEALPix / healpy**, **SciPy**, **NumPy**, **Astropy**, **pandas** — Map projection, numerical analysis, and table/catalog processing.[^raw]

## Entities Mentioned
- [SPT-3G](../entities/spt-3g.md) — Primary CMB dataset (Main 2019–2020 T maps and Extended/full-depth forecasts).
- [Dark Energy Survey (DES)](../entities/des.md) — Optical imaging survey ($\sim 5000\,\mathrm{deg}^2$ in $grizY$ on the 4m Blanco telescope).
- [DES Year 3](../entities/des-y3.md) — Source of the baseline [redMaPPer](../entities/redmapper.md) cluster and random catalogs.
- [DES Year 1](../entities/des-y1.md) — Prior optical weak-lensing and CMB-lensing mass-calibration benchmark.
- [redMaPPer](../entities/redmapper.md) — Cluster-finding algorithm for DES and SDSS optical catalogs.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Earlier SPT survey used in prior CMB cluster lensing detections.
- [SPTpol](../entities/sptpol.md) — Earlier SPT receiver used for DES Y3 temperature and polarization CMB lensing.
- [Planck Collaboration](../entities/planck.md) — Prior CMB lensing cluster mass calibration studies.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Optical cluster sample for prior Planck CMB lensing calibration.
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Prior CMB cluster/galaxy lensing detections.
- [SRG/eROSITA](../entities/erosita.md), [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), [Euclid](../entities/euclid.md), [Simons Observatory (SO)](../entities/simons-observatory.md), [CMB-S4](../entities/cmb-s4.md) — Next-generation cluster and CMB surveys motivating precision mass calibration.

## Concepts Covered
- **CMB Cluster Lensing** (`concepts/cmb-cluster-lensing`, candidate) — Arcminute-scale ($\lesssim 10\,\mu\mathrm{K}$) dipole deflection of CMB photons by cluster potentials, used to measure $M_{200\mathrm{m}}$.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cluster abundance sensitivity to $\Omega_m$, $\sigma_8$, $w$, and $\sum m_\nu$ limited by mass calibration.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Calibration of $M_{200\mathrm{m}}$ for $\lambda \geq 20$ [redMaPPer](../entities/redmapper.md) clusters and comparison with weak-lensing scaling relations.
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ selection and binning ($20<\lambda<24$, $24<\lambda<32$, $\lambda>32$).
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Optical weak-lensing mass calibration compared against CMB cluster lensing as a complementary probe with independent systematics.
- [Projection Effects](../concepts/projection-effects.md) — Shared systematic affecting both CMB cluster lensing and optical weak lensing.
- **Thermal Sunyaev-Zel'dovich (tSZ) Effect** (`concepts/thermal-sunyaev-zeldovich`, candidate) — Cluster foreground removed via tSZ-nulled ILC gradient estimation and 25-iteration random-rotation subtraction.
- **Kinetic Sunyaev-Zel'dovich (kSZ) Effect** (`concepts/kinetic-sunyaev-zeldovich`, candidate) and **Cosmic Infrared Background (CIB)** (`concepts/cosmic-infrared-background`, candidate) — Cluster-correlated CMB foregrounds mitigated by random-rotation subtraction.

## Limitations & Caveats
- The analysis uses only the first two years (2019–2020) of [SPT-3G](../entities/spt-3g.md) temperature data; polarization data (which would reduce mass uncertainty by $\sim 10\%$) and the Extended survey are deferred to future work.[^raw]
- Suboptimal gradient direction estimation ($\delta\theta_\triangledown$) in noisy data relative to noiseless simulated dipole models $\mathbf{m}(M)$ biases likelihoods toward lower masses unless matched noise is added to simulations.[^raw]
- Combining CMB cluster lensing and optical weak lensing for future high-S/N cosmology requires modeling correlated systematics such as [Projection Effects](../concepts/projection-effects.md).[^raw]
- The tSZ-nulled ILC map removes tSZ bias in gradient estimation and stack validation, but its higher noise level increases mass uncertainty by a factor of $\sim 2$.[^raw]

## Key Figures
- `survey_footprint.pdf` — $\sim 1400\,\mathrm{deg}^2$ overlap between the $\sim 1500\,\mathrm{deg}^2$ SPT-3G Main field and the $\sim 5000\,\mathrm{deg}^2$ DES footprint, with the Galactic plane marked.[^raw]
- `photoz_lambda_dist.pdf` — Photometric redshift ($z$) and richness ($\lambda$) distributions of the DES Y3 Flux-Limited, Volume-Limited, and Volume&Redshift-Limited redMaPPer samples.[^raw]
- `25_mean_tsz.png` — Three-panel illustration of tSZ foreground removal: (a) rotated cluster stack $\mathbf{s_c}$ with central tSZ signal, (b) mean of 25 randomly rotated stacks estimating tSZ, and (c) tSZ-subtracted final dipole stack.[^raw]
- `z_bins_WL_comparison.pdf` — Mean cluster mass $M_{200\mathrm{m}}$ in three redshift bins ($0.20<z<0.40$, $0.40<z<0.53$, $0.53<z<0.65$) compared against the DES Y1 weak-lensing mass-richness scaling relation.[^raw]
- `sims_likelihoods_plot_tonly.pdf` — Simulation pipeline likelihood validation plot (present in raw directory).[^raw]
- `vollim_vs_null_tsz_rands_likelihoods_plot_new.pdf` — Likelihood comparison between the baseline Volume-Limited stack and the tSZ-nulled / random-rotation tests (present in raw directory).[^raw]
- `systematics_test_plot.pdf` — Systematic uncertainty and null-test summary plot (present in raw directory).[^raw]
- `scaling_relation.pdf` — Mass-richness scaling relation comparison plot (present in raw directory).[^raw]
- `mean_mass_comparison.pdf` — Mean cluster mass comparison across samples and literature measurements (present in raw directory).[^raw]

[^raw]: Ansarinejad, B. (2024). "Mass calibration of DES Year-3 clusters via SPT-3G CMB cluster lensing." 2024JCAP...07..024A.
