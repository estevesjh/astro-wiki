---
type: Source
title: "A measurement of CMB cluster lensing with SPT and DES year 1 data"
description: "Detects CMB cluster lensing at 8.1 sigma around 3697 DES Y1 redMaPPer clusters using SPT-SZ 150 GHz maps and constrains the mass-richness relation amplitude to ~17% precision."
tags: ["cluster-cosmology", "cmb-lensing", "mass-richness-relation"]
aliases: ["2018MNRAS.476.2674B", "1708.01360"]
bibcode: "2018MNRAS.476.2674B"
arxiv: "1708.01360"
doi: "10.1093/mnras/sty305"
year: 2018
first_author: "Baxter, E. J."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:06:04Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.476.2674B"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.476.2674B"
    title: "A measurement of CMB cluster lensing with SPT and DES year 1 data"
    author: "human:baxter"
    last_modified: "2018-01-01T00:00:00Z"
---

# Baxter (2018): A measurement of CMB cluster lensing with SPT and DES year 1 data

## Summary
This paper measures the gravitational lensing of the cosmic microwave background (CMB) caused by galaxy clusters identified in Year 1 (Y1) imaging of the Dark Energy Survey (DES), using 150 GHz CMB temperature maps from the South Pole Telescope Sunyaev-Zel'dovich (SPT-SZ) survey.[^raw] Because CMB cluster lensing is sensitive to total cluster mass and maintains a roughly constant signal-to-noise ratio with cluster redshift, it provides a mass calibration probe that is largely immune to galaxy-lensing systematics such as PSF modeling errors, source photometric redshift biases, and cluster member contamination.[^raw]

To extract the lensing convergence $\kappa$ around each cluster, the authors apply a modified Hu et al. (2007) quadratic estimator—incorporating a low-pass gradient filter scale $l_G$ to eliminate high-$\kappa$ bias and reduce contamination—to $256 \times 256$ pixel ($0.5\text{ arcmin}$ resolution) cutouts of the SPT-SZ 150 GHz maps.[^raw] Applying richness ($20 < \lambda < 40$) and SPT map-weight cuts to the DES Y1 redMaPPer catalog yields a final sample of 3697 clusters over $\sim 1500\text{ sq. deg.}$ of overlap at a mean redshift $\bar{z} = 0.45$.[^raw]

The authors detect the stacked CMB cluster lensing signal at $8.1\sigma$ significance and constrain the amplitude of the redMaPPer mass-richness relation to roughly $17\%$ precision.[^raw] This constraint is consistent with galaxy weak-lensing mass calibrations from DES Science Verification (SV) and SDSS, while demonstrating that thermal Sunyaev-Zel'dovich (tSZ) contamination and cluster miscentering are the dominant systematic uncertainties in the error budget.[^raw]

## Key Claims & Measurements
- **Sample size and overlap:** The overlapping footprint between DES Y1 ($\sim 1800\text{ sq. deg.}$) and SPT-SZ ($2500\text{ sq. deg.}$) is roughly $1500\text{ sq. deg.}$; starting from 7066 volume-limited DES Y1 redMaPPer clusters with $\lambda > 20$, SPT weight cuts leave 4552 clusters, and a richness cut $\lambda < 40$ yields a final sample of 3697 clusters spanning $z \sim 0.1$ to $0.7$ with mean redshift $\bar{z} = 0.45$.[^raw]
- **Detection significance:** Lensing of the CMB by the 3697 DES Y1 galaxy clusters is detected at $8.1\sigma$ significance.[^raw]
- **Mass-richness normalization:** The amplitude of the relation between cluster mass ($M_{200m}$) and optical richness ($\lambda$) is constrained to roughly $17\%$ precision, in good agreement with galaxy weak-lensing constraints from DES SV ($\sim 1600$ clusters) and SDSS.[^raw]
- **tSZ bias mitigation:** Because the tSZ amplitude scales as $M^{5/3}$, restricting the sample to $\lambda < 40$ (corresponding to $M \lesssim 3.2\times 10^{14}\,M_\odot$) limits the tSZ-induced mass bias to at most $\sim 10\%$ for masses below $\sim 3.3\times 10^{14}\,M_\odot$ under conservative filtering choices.[^raw]
- **Dominant error budget:** The uncertainty on the mass-richness amplitude is dominated by statistical noise, with significant systematic contributions from tSZ contamination and cluster miscentering.[^raw]

## Key Equations & Formalism
- **CMB Lensing Gradient Approximation:**
  $$T(\hat{n}) = \bar{T}(\hat{n} + \nabla \phi) \approx \bar{T} + \nabla \bar{T} \cdot \nabla \phi, \qquad \kappa = -\frac{1}{2}\nabla^2 \phi$$
  where $T$ and $\bar{T}$ are the lensed and unlensed CMB temperature fields, $\phi$ is the lensing potential, and $\kappa$ is the convergence.[^raw]
- **Modified Quadratic Estimator (Hu et al. 2007):**
  $$\frac{\hat{\kappa}_{\vec{l}}}{A_{\vec{l}}} = - \int d^2 \hat{n} \, e^{-i \hat{n} \cdot \vec{l}} \mathrm{Re} \left\{ \nabla \cdot \left[G(\hat{n}) L(\hat{n}) \right] \right\}$$
  where $G(\vec{l}) = i\vec{l} W_l T_{\vec{l}}$ is the filtered gradient field with low-pass cutoff $W_l = \bar{C}_l (C_l + N_l)^{-1}$ for $l \leq l_G$ ($0$ for $l > l_G$), and $L(\vec{l}) = \overline{W}_l T_{\vec{l}}$ is the inverse-variance weighted temperature field with $\overline{W}_l = (C_l + N_l)^{-1}$.[^raw]
- **Estimator Normalization:**
  $$\frac{1}{A_{\vec{l}}} = \frac{2}{l^2} \int \frac{dl_1}{(2\pi)^2} \vec{l}\cdot\vec{l}_1 W_{\vec{l}_1} \overline{W}_{\vec{l}_2} f^{TT}(\vec{l}_1, \vec{l}_2), \qquad f^{TT}(\vec{l}_1, \vec{l}_2) = (\vec{l} \cdot \vec{l}_1) \bar{C}_{l_1} + (\vec{l} \cdot \vec{l}_2) \bar{C}_{l_2}$$
  where $\vec{l} = \vec{l}_1 + \vec{l}_2$ and $\bar{C}_l$ ($C_l$) is the unlensed (lensed) CMB temperature power spectrum.[^raw]
- **SPT Analytic Transfer Function Model:**
  $$T(\vec{l}) = F_1(\vec{l}) F_2(\vec{l}) F_3(\vec{l}) = \exp\!\left(-(l_1/l)^6\right) \exp\!\left(-(l_2/l_x)^6\right) \exp\!\left(-(l_x/l_3)^6\right)$$
  with filter scales $l_1 = 500$, $l_2 = 400$, and $l_3 = 15000$, deconvolved alongside the SPT beam function $B(l)$ prior to quadratic estimation.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\kappa$ | CMB lensing convergence | dimensionless |
| $\phi$ | Lensing potential | $\mathrm{rad}^2$ |
| $T(\hat{n}), \bar{T}(\hat{n})$ | Lensed and unlensed CMB temperature fields | $\mu\mathrm{K}$ |
| $C_l, \bar{C}_l$ | Lensed and unlensed CMB temperature power spectra | $\mu\mathrm{K}^2$ |
| $N_l$ | Total noise power spectrum (atmospheric, instrumental, foregrounds) | $\mu\mathrm{K}^2$ |
| $l_G$ | Low-pass multipole cutoff for the gradient filter $W_l$ | dimensionless |
| $A_{\vec{l}}$ | Quadratic estimator normalization factor | dimensionless |
| $B(l), T(\vec{l})$ | SPT beam and time-domain transfer functions | dimensionless |
| $\omega_i$ | SPT map pixel weight (approx. inverse noise variance) | $\mu\mathrm{K}^{-2}$ |
| $\lambda$ | redMaPPer optical cluster richness | dimensionless |
| $P_{\rm cen}$ | redMaPPer centering probability of a member galaxy | dimensionless |
| $M_{200m}$ | Cluster mass within $R_{200m}$ (200$\times$ mean matter density) | $M_\odot$ |

## Data, Mocks & Tools Used
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — 150 GHz CMB temperature maps ($2500\text{ sq. deg.}$, $0.5\text{ arcmin}$ pixels) used to construct cluster cutouts and estimate $\kappa$.[^raw]
- [DES Year 1](../entities/des-y1.md) — Optical imaging survey ($\sim 1800\text{ sq. deg.}$, $\sim 1500\text{ sq. deg.}$ overlap with SPT-SZ) providing the galaxy cluster catalog.[^raw]
- [redMaPPer](../entities/redmapper.md) — Cluster-finding algorithm used to identify the volume-limited Y1 cluster catalog, richness $\lambda$, redshifts, and $P_{\rm cen}$ centers.[^raw]
- [Planck](../entities/planck.md) — Source of the assumed best-fit $\Lambda$CDM cosmological parameters (TT,TE,EE+lowP).[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Parent optical imaging survey; Y1 data provides the cluster sample and Y5 is discussed for future high-$z$ prospects.
- [DES Year 1](../entities/des-y1.md) — Primary optical dataset for the 3697 redMaPPer clusters.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Source of the 150 GHz CMB temperature maps.
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder used on DES Y1 and compared against SDSS and DES SV results.
- [DECam](../entities/decam.md) — Camera on the Blanco Telescope used by DES.
- [Planck](../entities/planck.md) — Provides the baseline $\Lambda$CDM cosmology and prior CMB cluster lensing measurements.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Source of comparative redMaPPer weak-lensing and Planck CMB-lensing mass-richness constraints.
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Referenced via ACTPol CMASS CMB lensing and Advanced ACTPol future prospects.
- [SPT-3G](../entities/spt-3g.md) — Next-generation SPT receiver noted for future low-noise temperature and polarization cluster lensing.
- [Simons Observatory](../entities/simons-observatory.md) — Upcoming CMB experiment noted for future cluster lensing improvements.
- [CMB-S4](../entities/cmb-s4.md) — Future CMB experiment noted for high-precision temperature and polarization cluster lensing.

## Concepts Covered
- [CMB Lensing](../concepts/cmb-lensing.md) — Core observable ($\kappa$) measured around galaxy clusters via the Hu et al. (2007) quadratic estimator.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Primary physical scaling relation calibrated between $M_{200m}$ and $\lambda$.
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ used to select the $20 < \lambda < 40$ cluster sample.
- [Miscentering](../concepts/miscentering.md) — Major systematic uncertainty modeled alongside $P_{\rm cen}$-selected centers.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Galaxy weak-lensing mass calibration compared against CMB lensing constraints.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for unbiased cluster mass calibration in cluster abundance studies.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Cluster redshifts ($\sigma_z \sim 0.01(1+z)$) from redMaPPer and source photo-$z$ systematics avoided by CMB lensing.
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Galaxy-shear PSF modeling errors contrasted with the robustness of CMB lensing.
- [Halo Model](../concepts/halo-model.md) — One-halo regime lensing measurement context.

## Limitations & Caveats
- **Thermal SZ contamination:** Even after conservative gradient filtering and restricting the sample to $\lambda < 40$ ($M \lesssim 3.2\times 10^{14}\,M_\odot$), residual tSZ signal can bias cluster mass constraints by up to $\sim 10\%$; multi-frequency tSZ-cleaned maps or polarization estimators will be needed for tighter future constraints.[^raw]
- **Cluster miscentering:** Using the highest-$P_{\rm cen}$ galaxy as the cluster center leaves sensitivity to miscentering, which is a significant contributor to the systematic error budget and correlates with galaxy-lensing miscentering systematics.[^raw]
- **Statistical noise dominance:** With 3697 clusters at SPT-SZ 150 GHz noise levels, the mass-richness amplitude uncertainty ($\sim 17\%$) remains dominated by statistical noise, requiring roughly a factor of four reduction in statistical error to match the $\sim 5\%$ systematic precision of DES SV galaxy lensing.[^raw]
- **Kinematic SZ (kSZ) and foregrounds:** The kSZ effect has the same frequency dependence as the primordial CMB and cannot be removed with multi-frequency cleaning, though its monopole-like profile differs from the dipole-like lensing signal; extragalactic dusty star-forming galaxies and unresolved tSZ are treated as Gaussian noise at SPT-SZ sensitivity.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Baxter, E. J. (2018). "A measurement of CMB cluster lensing with SPT and DES year 1 data." 2018MNRAS.476.2674B.
