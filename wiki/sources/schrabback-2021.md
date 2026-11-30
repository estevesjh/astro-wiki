---
type: Source
title: "Mass calibration of distant SPT galaxy clusters through expanded weak-lensing follow-up observations with HST, VLT, &amp; Gemini-South"
description: "Weak-lensing mass calibration of 30 high-redshift SPT-SZ galaxy clusters using HST/ACS, VLT/FORS2, and Gemini-South/GMOS imaging to constrain the redshift evolution of the SZ significance-mass scaling relation."
tags: ["cluster-cosmology", "weak-lensing", "spt-sz"]
aliases: ["2021MNRAS.505.3923S", "2009.07591"]
bibcode: "2021MNRAS.505.3923S"
arxiv: "2009.07591"
doi: "10.48550/arXiv.2009.07591"
year: 2021
first_author: "Schrabback, T."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:10:39Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021MNRAS.505.3923S"
sources:
  - id: "raw"
    resource: "../../raw/2021MNRAS.505.3923S"
    title: "Mass calibration of distant SPT galaxy clusters through expanded weak-lensing follow-up observations with HST, VLT, &amp; Gemini-South"
    author: "human:schrabback"
    last_modified: "2021-01-01T00:00:00Z"
---

# Schrabback (2021): Mass calibration of distant SPT galaxy clusters through expanded weak-lensing follow-up observations with HST, VLT, &amp; Gemini-South

## Summary

This paper presents weak-lensing (WL) mass measurements for an expanded sample of 30 distant ($z_\mathrm{median}=0.93$) massive galaxy clusters selected from the $2,500\,\mathrm{deg}^2$ [SPT-SZ](../entities/spt-sz.md) survey, measuring galaxy shapes in [HST](../entities/hst.md) Advanced Camera for Surveys (ACS) F606W images.[^raw] The sample combines 13 high-redshift ($0.57\le z \le 1.13$) high-mass clusters with $2\times 2$ ACS mosaics previously studied by Schrabback et al. (2018), one additional relaxed cluster (SPT-CL J2043-5035 at $z_\mathrm{l}=0.723$) with $2\times 2$ ACS F606W+F814W mosaics, and 16 intermediate-mass clusters with single-pointing ACS F606W snapshot imaging.[^raw] To remove contaminating cluster members and preferentially select $z\gtrsim 1.4$ background galaxies via $V-I$ colour, the analysis incorporates deeper **VLT/FORS2** (`entities/vlt-fors2`, candidate) $I_\mathrm{FORS2}$ imaging for six mosaic clusters and new **Gemini-South/GMOS** (`entities/gemini-south-gmos`, candidate) $i$-band imaging for the 16 single-pointing clusters, alongside updated calibrations for shear recovery and the source redshift distribution.[^raw]

Cluster masses are constrained by fitting [NFW Profile](../concepts/nfw-profile.md) model predictions to the tangential reduced shear profiles (excluding cluster cores $r<500\,\mathrm{kpc}$), with corrections for weak-lensing magnification, finite source redshift distribution width, miscentring, and density-profile variations calibrated against [Millennium-XXL](../entities/millennium.md) simulations.[^raw] Combining these high-redshift WL measurements with lower-redshift **Magellan/Megacam** (`entities/magellan-megacam`, candidate) WL constraints yields refined constraints on the scaling relation between the debiased SPT detection significance $\zeta$ and cluster mass—particularly its redshift evolution index $C_\mathrm{SZ}$—independent of cluster number counts.[^raw] At the pivot redshift $z=0.6$, the WL-inferred mass scale is lower by a factor $0.76^{+0.10}_{-0.14}$ than required to reconcile a flat [Planck](../entities/planck.md) $\nu\Lambda$CDM cosmology with observed [SPT-SZ](../entities/spt-sz.md) cluster counts, though larger WL follow-up samples are needed to test this discrepancy decisively.[^raw]

## Key Claims & Measurements

- **Sample size and redshift:** 30 distant [SPT-SZ](../entities/spt-sz.md) clusters with median redshift $z_\mathrm{median}=0.93$, comprising 14 clusters with $2\times 2$ [HST](../entities/hst.md)/ACS mosaics ($0.576 \le z_\mathrm{l} \le 1.132$, $6.24 \le \xi \le 39.91$) and 16 intermediate-mass clusters with single-pointing ACS imaging ($0.66 \le z_\mathrm{l} \le 1.05$, $4.83 \le \xi \le 7.98$).[^raw]
- **Background source selection:** $V-I$ colour cuts using [HST](../entities/hst.md)/ACS, **VLT/FORS2** (`entities/vlt-fors2`, candidate), and **Gemini-South/GMOS** (`entities/gemini-south-gmos`, candidate) photometry preferentially select $z\gtrsim 1.4$ background galaxies and remove contaminating cluster members, confirmed via source density profiles.[^raw]
- **Mass reconstruction detections:** Projected WL mass reconstructions yield clear detections with $S/N_\mathrm{peak}>3$ for all 14 mosaic clusters and 8 out of 16 single-pointing clusters.[^raw]
- **Systematic uncertainty budget:** For mosaic clusters centred on [Chandra](../entities/chandra.md) or [XMM-Newton](../entities/xmm-newton.md) X-ray centroids, the total systematic uncertainty is reduced from $9.2\%$ (in Schrabback et al. 2018) to $7.5\%$, mainly due to smaller shear calibration uncertainties, leaving mass-modelling uncertainties as the largest remaining systematic.[^raw] For single-pointing ACS+GMOS clusters, limited radial coverage ($r\lesssim 900\,\mathrm{kpc}$ with $r<500\,\mathrm{kpc}$ excluded) and reliance on SZ peak centres instead of X-ray centroids result in a $11.6\%$ total systematic uncertainty.[^raw]
- **SZ scaling relation redshift evolution:** Combining the updated high-$z$ WL sample with lower-$z$ **Magellan/Megacam** (`entities/magellan-megacam`, candidate) WL data yields a steeper best-fit power-law index $C_\mathrm{SZ}$ for the redshift evolution of the $\zeta$–mass relation, while remaining consistent with the joint counts+WL analysis of Bocquet et al. (2019) and across three redshift bins.[^raw]
- **Comparison with Planck $\nu\Lambda$CDM:** At the pivot redshift $z=0.6$, the WL-inferred cluster mass scale is lower by a factor $0.76^{+0.10}_{-0.14}$ relative to what would reconcile observed [SPT-SZ](../entities/spt-sz.md) cluster counts with a flat [Planck](../entities/planck.md) $\nu\Lambda$CDM cosmology (with free neutrino mass sum), consistent with the previously reported $\sigma_8$ offset at low statistical significance.[^raw]

## Key Equations & Formalism

*(Note: Detailed shear-profile, magnification, and scaling-relation likelihood equations reside in the middle sections of the source text, which are truncated in the provided extract; only formalism explicitly present in the provided text is recorded here.)*

- **Baseline flat $\Lambda$CDM cosmology** assumed for distance–redshift relations, LSS projection noise, and the Diemer & Joyce (2019) concentration–mass relation:
  $$\Omega_\mathrm{m}=0.3,\quad \Omega_\Lambda=0.7,\quad H_0=70\,h_{70}\,\mathrm{km\,s^{-1}\,Mpc^{-1}}\;(h_{70}=1),\quad \sigma_8=0.8,\quad \Omega_\mathrm{b}=0.046,\quad n_\mathrm{s}=0.96$$
  where transverse separations are physical rather than comoving distances and $\nu\Lambda$CDM denotes a flat $\Lambda$CDM cosmology with free sum of neutrino masses.[^raw]
- **Overdensity mass and radius definition:**
  $$M_\mathrm{500c} = \frac{4\pi}{3}\,r_\mathrm{500c}^3\,\left[500\,\rho_\mathrm{c}(z_\mathrm{l})\right]$$
  where $r_\mathrm{500c}$ is the physical radius within which the average cluster density equals 500 times the critical density $\rho_\mathrm{c}(z_\mathrm{l})$ of the Universe at cluster redshift $z_\mathrm{l}$.[^raw]
- **Multivariate normal distribution notation:**
  $$\mathcal{N}(\mu, \mathbf{\Sigma})$$
  denoting a normal distribution with mean $\mu$ and covariance matrix $\mathbf{\Sigma}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z_\mathrm{l}$ | Cluster lens redshift | dimensionless |
| $z_\mathrm{median}$ | Median redshift of the 30-cluster sample ($0.93$) | dimensionless |
| $\xi$ | Peak signal-to-noise ratio of the SPT-SZ cluster detection | dimensionless |
| $\zeta$ | Debiased SPT cluster detection significance | dimensionless |
| $M_\mathrm{500c,SZ}$ | SZ-inferred cluster mass within $r_\mathrm{500c}$ | $10^{14}\,\mathrm{M}_\odot\,h_{70}^{-1}$ |
| $r_\mathrm{500c}$ | Radius enclosing mean density $500\rho_\mathrm{c}(z_\mathrm{l})$ | physical kpc / Mpc |
| $C_\mathrm{SZ}$ | Power-law index for redshift evolution of the $\zeta$–mass relation | dimensionless |
| $w$ | Dark energy equation-of-state parameter | dimensionless |
| $S/N_\mathrm{peak}$ | Peak signal-to-noise ratio in projected WL mass reconstructions | dimensionless |
| $h_{70}$ | Dimensionless Hubble constant, $H_0/(70\,\mathrm{km\,s^{-1}\,Mpc^{-1}})$ | dimensionless ($h_{70}=1$) |
| $\Omega_\mathrm{m}, \Omega_\Lambda, \Omega_\mathrm{b}$ | Matter, dark energy, and baryon density parameters | dimensionless ($0.3, 0.7, 0.046$) |
| $\sigma_8$ | RMS linear matter fluctuation amplitude on $8\,h^{-1}\,\mathrm{Mpc}$ scales | dimensionless ($0.8$) |

## Data, Mocks & Tools Used

- [SPT-SZ](../entities/spt-sz.md) — $2,500\,\mathrm{deg}^2$ SZ cluster survey providing the 30-cluster target sample, $\xi$ values, and SZ peak positions.[^raw]
- [HST](../entities/hst.md) — ACS F606W and F814W mosaic and single-pointing snapshot imaging for galaxy shape measurements and colour selection, plus archival **3D-HST** (`entities/3d-hst`, candidate) and **UVUDF** (`entities/uvudf`, candidate) catalogues.[^raw]
- **VLT/FORS2** (`entities/vlt-fors2`, candidate) — Deep $I_\mathrm{FORS2}$ imaging for six mosaic clusters to improve background source selection.[^raw]
- **Gemini-South/GMOS** (`entities/gemini-south-gmos`, candidate) — $i$-band imaging for the 16 single-pointing ACS clusters for $V-I$ colour selection.[^raw]
- **Magellan/Megacam** (`entities/magellan-megacam`, candidate) — Lower-redshift SPT cluster WL measurements combined in the $\zeta$–mass scaling relation analysis.[^raw]
- [Chandra](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) — High-resolution X-ray centroids for the 14 mosaic clusters.[^raw]
- [Millennium-XXL](../entities/millennium.md) — Simulated cluster data sets used to estimate and correct mass-modelling biases from miscentring and density-profile variations.[^raw]
- [Magneticum](../entities/magneticum.md) — Hydrodynamical simulation data acknowledged for access.[^raw]
- **CALACS** (`entities/calacs`, candidate), **MultiDrizzle** (`entities/multidrizzle`, candidate), [theli](../entities/theli.md), and [SExtractor](../entities/sextractor.md) — Image reduction, CTI correction, stacking, and photometry pipelines for HST and VLT data.[^raw]

## Entities Mentioned

- [SPT-SZ](../entities/spt-sz.md)
- [ACT](../entities/act.md)
- [HST](../entities/hst.md)
- **VLT/FORS2** (`entities/vlt-fors2`, candidate)
- **Gemini-South/GMOS** (`entities/gemini-south-gmos`, candidate)
- **Magellan/Megacam** (`entities/magellan-megacam`, candidate)
- [Chandra](../entities/chandra.md)
- [XMM-Newton](../entities/xmm-newton.md)
- [Planck](../entities/planck.md)
- [eROSITA](../entities/erosita.md)
- [Euclid](../entities/euclid.md)
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md)
- [redMaPPer](../entities/redmapper.md)
- [Millennium-XXL](../entities/millennium.md)
- [Magneticum](../entities/magneticum.md)
- **3D-HST** (`entities/3d-hst`, candidate)
- **UVUDF** (`entities/uvudf`, candidate)
- **CALACS** (`entities/calacs`, candidate)
- **MultiDrizzle** (`entities/multidrizzle`, candidate)
- [theli](../entities/theli.md)
- [SExtractor](../entities/sextractor.md)

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Constraining structure growth and $w$ via high-$z$ cluster mass calibration.[^raw]
- [Mass-Richness / Observable-Mass Relation](../concepts/mass-richness-relation.md) — Calibration of the $\zeta$–$M$ scaling relation and its redshift evolution $C_\mathrm{SZ}$.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Combining SZ cluster selection with WL mass calibration and X-ray centroids.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Tangential reduced shear profile fitting for absolute cluster mass calibration.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Halo density profile model fitted to tangential reduced shear profiles.[^raw]
- [Miscentering](../concepts/miscentering.md) — Offset between SZ/X-ray centre proxies and 3D halo centres impacting WL mass modelling.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Large-scale structure projections contributing to WL mass estimation noise.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Source redshift distribution calibration and $V-I$ colour selection of $z\gtrsim 1.4$ background galaxies.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — ACS charge-transfer inefficiency (CTI) correction and shear calibration.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Degeneracy between $w$ and $C_\mathrm{SZ}$ motivating high-$z$ WL follow-up.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Low-significance mass-scale / $\sigma_8$ offset ($0.76^{+0.10}_{-0.14}$ at $z=0.6$) between SPT clusters and [Planck](../entities/planck.md) $\nu\Lambda$CDM.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Cluster number density as a function of mass and redshift for cosmology.[^raw]

## Limitations & Caveats

- Single-pointing ACS observations for the 16 intermediate-mass clusters restrict the radial fit range to $r\lesssim 900\,\mathrm{kpc}$ (after excluding $r<500\,\mathrm{kpc}$ cores) and nearly all lack high-resolution X-ray centroids, amplifying miscentring uncertainties and yielding an $11.6\%$ total systematic uncertainty (compared to $7.5\%$ for ACS mosaics).[^raw]
- Residual uncertainties in mass-modelling corrections (miscentring and density-profile variations) now dominate the systematic error budget for both mosaic and single-pointing samples.[^raw]
- The $V-I$ colour selection scheme carries larger redshift-distribution calibration uncertainties than deep good-seeing ground-based $K_\mathrm{s}$ imaging at $0.7\lesssim z\lesssim 1.0$, though HST depth and NIR imaging remain necessary at $z>1$.[^raw]
- Cosmological parameter constraints from the expanded WL data set are postponed to future work incorporating additional lower-redshift WL data; the current offset ($0.76^{+0.10}_{-0.14}$) relative to [Planck](../entities/planck.md) $\nu\Lambda$CDM still has low statistical significance.[^raw]

## Key Figures

- `M_zeta.png` — Mass–SZ significance ($\zeta$) scaling relation comparison.[^raw]
- `SPT-CLJ0000-5748-a-c_gt.png` — Tangential reduced shear profile for SPT-CL J0000-5748.[^raw]
- `SPT-CLJ0000-5748_coldiff_p.png` — Colour-selection diagnostic plot for SPT-CL J0000-5748.[^raw]
- `SPT-CLJ0000-5748_coldiff_p_fix.png` — Fixed colour-selection diagnostic plot for SPT-CL J0000-5748.[^raw]
- `SPT-CLJ0000-5748_mag_beta_w.png` — Magnitude, lensing efficiency ($\beta$), and weight diagnostic for SPT-CL J0000-5748.[^raw]
- `SPT-CLJ0000-5748_zfat1_histo.png` — Source redshift distribution histogram for SPT-CL J0000-5748.[^raw]
- `SPT-CLJ0000-5748_mass_sn4_1.jpg` — Weak-lensing projected mass reconstruction contours on SPT-CL J0000-5748.[^raw]
- `SPT-CLJ0044-4037-a-g_gt.png` — Tangential reduced shear profile for SPT-CL J0044-4037.[^raw]
- `SPT-CLJ0044-4037_mass_sn4_1_sb.jpg` — Weak-lensing projected mass reconstruction contours on SPT-CL J0044-4037.[^raw]
- `SPT-CLJ0058-6145-a-g_gt.png` — Tangential reduced shear profile for SPT-CL J0058-6145.[^raw]
- `SPT-CLJ0058-6145_mass_sn4_1_sb.jpg` — Weak-lensing projected mass reconstruction contours on SPT-CL J0058-6145.[^raw]
- `SPT-CLJ0258-5355-a-g_gt.png` — Tangential reduced shear profile for SPT-CL J0258-5355.[^raw]
- `SPT-CLJ0258-5355_mass_sn4_1_sb.jpg` — Weak-lensing projected mass reconstruction contours on SPT-CL J0258-5355.[^raw]
- `SPT-CLJ0339-4545-a-g_gt.png` — Tangential reduced shear profile for SPT-CL J0339-4545.[^raw]
- `SPT-CLJ0339-4545_mass_sn4_1_sb.jpg` — Weak-lensing projected mass reconstruction contours on SPT-CL J0339-4545.[^raw]

[^raw]: Schrabback, T. (2021). "Mass calibration of distant SPT galaxy clusters through expanded weak-lensing follow-up observations with HST, VLT, &amp; Gemini-South." 2021MNRAS.505.3923S.
