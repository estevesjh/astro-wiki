---
type: Source
title: "Weak lensing analysis of SZ-selected clusters of galaxies from the SPT and Planck surveys"
description: "Weak lensing mass calibration of 12 SZ-selected galaxy clusters from SPT and Planck using WFI and CFHTLS imaging, finding consistency with X-ray hydrostatic masses and SPT scaling but significant tension with the Planck 2013 mass-observable relation."
tags: ["cluster-cosmology", "weak-lensing", "sunyaev-zeldovich", "author-selection"]
author_selection: true
aliases: ["2014MNRAS.442.1507G", "1310.6744"]
bibcode: "2014MNRAS.442.1507G"
arxiv: "1310.6744"
doi: "10.48550/arXiv.1310.6744"
year: 2014
first_author: "Gruen, D."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:14:07Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014MNRAS.442.1507G"
sources:
  - id: "raw"
    resource: "../../raw/2014MNRAS.442.1507G"
    title: "Weak lensing analysis of SZ-selected clusters of galaxies from the SPT and Planck surveys"
    author: "human:gruen"
    last_modified: "2014-01-01T00:00:00Z"
---

# Gruen (2014): Weak lensing analysis of SZ-selected clusters of galaxies from the SPT and Planck surveys

## Summary
This paper presents a weak lensing (WL) analysis of the Wide-Field Imager SZ Cluster of galaxy (WISCy) sample, comprising 12 galaxy clusters selected by their Sunyaev-Zel'dovich (SZ) effect across $0.10 < z < 0.69$ and masses from $\sim 10^{14}\,M_\odot$ to several $10^{15}\,M_\odot$.[^raw] Eight clusters are observed with the Wide-Field Imager (WFI) on the 2.2 m MPG/ESO telescope, and four *Planck* clusters are analysed using public Canada-France-Hawaii Telescope Legacy Survey (CFHTLS) imaging.[^raw]

To handle fields with limited photometric band coverage, the authors develop a probabilistic method for background galaxy selection and geometric lensing scaling ($\beta$) estimation in magnitude space relative to a deeper reference catalogue, alongside accounting for cluster member contamination and modelling neighbouring projected structures.[^raw] Comparing the resulting WL masses against X-ray and SZ observables, the study finds consistency with hydrostatic X-ray masses and the South Pole Telescope (SPT) significance-mass calibration, while uncovering significant discrepancies with the *Planck* 2013 SZ mass-observable relation (MOR).[^raw]

## Key Claims & Measurements
- **Sample composition:** 12 SZ-selected clusters spanning $z = 0.1051$ to $z = 0.6900$, including five detected by SPT (four discovered by SPT) and seven detected by *Planck* (two discovered by *Planck*), with only one overlapping system with previous SZ WL samples.[^raw]
- **Hydrostatic X-ray mass consistency:** WL masses are consistent with hydrostatic X-ray mass estimates with zero mean bias, no mass-dependent bias, and less than 20% intrinsic scatter.[^raw]
- **Cluster gas fraction:** The analysis constrains the gas mass fraction within $r_{500c}$ to $f_{\mathrm{gas},500c} = 0.128^{+0.029}_{-0.023}$.[^raw]
- **SPT calibration:** Independent WL calibration of the SPT significance-mass relation agrees with previous simulation-based and combined X-ray + CMB cosmology calibrations, both with and without simultaneous modelling of surrounding projected structures.[^raw]
- **Halo elongation proxy:** In the combined sample, excess SZ mass estimates relative to WL masses increase with the projected ellipticity of the brightest cluster galaxy (BCG), confirming a trend linked to projected halo elongation.[^raw]
- **Tension with *Planck* 2013 MOR:** Analysis of five *Planck* SZ-detected clusters shows significant disagreement with the *Planck* 2013 X-ray-calibrated MOR, yielding a projected 68% confidence interval for the mass slope of $B = 0.76^{+0.20}_{-0.20}$ compared to the *Planck* 2013 value $B = 1.79$ (disfavoured at $2.5\sigma$ significance in the 3D parameter space, and shallower than the self-similar $B = 5/3$).[^raw]
- **Cosmological convention:** All analyses assume a flat $\Lambda$CDM cosmology with $H_0 = 70~\mathrm{km\,s^{-1}\,Mpc^{-1}}$ and $\Omega_{\rm m} = 1 - \Omega_\Lambda = 0.3$.[^raw]

## Key Equations & Formalism
- **Dimensionless Compton parameter $y$:**
  $$y = \frac{\sigma_{\rm T}}{m_{\rm e} c^2} \int P\; dl$$
  where $\sigma_{\rm T}$ is the Thomson cross-section, $m_{\rm e} c^2$ is the electron rest energy, and $P$ is the electron pressure integrated along the line of sight $l$.[^raw]
- **Integrated Compton parameter $Y$:**
  $$D_{\rm A}^2 Y = \frac{\sigma_{\rm T}}{m_{\rm e} c^2} \int P\; dV$$
  where $D_{\rm A}$ is the angular diameter distance and $Y = \int y\, d\Omega$ is integrated over the cluster's angular extent.[^raw]
- **Geometric lensing scaling factor $\beta(z_s, z_d)$:**
  $$\frac{D_d(z_d) D_{ds}(z_s, z_d)}{D_s(z_s)} = D_d(z_d) \times \beta(z_s, z_d)$$
  where $D_d$, $D_s$, and $D_{ds}$ are the angular diameter distances to the deflector, to the source, and between deflector and source, respectively ($\beta = 0$ for $z_s < z_d$).[^raw]
- **Spherical overdensity mass definitions:**
  $$M_{\Delta \rm m} = \Delta \times \frac{4\pi}{3} r_{\Delta \rm m}^3 \rho_{\rm m}, \quad M_{\Delta \rm c} = \Delta \times \frac{4\pi}{3} r_{\Delta \rm c}^3 \rho_{\rm c}$$
  where $\Delta$ is the overdensity factor relative to the mean matter density $\rho_{\rm m}$ or critical density $\rho_{\rm c}$ at the cluster redshift.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $y$ | Dimensionless Compton parameter | dimensionless |
| $Y$ | Integrated Compton parameter ($\int y\, d\Omega$) | $\mathrm{arcmin}^2$ / solid angle |
| $P$ | ICM electron pressure | $\mathrm{keV\,cm^{-3}}$ |
| $\sigma_{\rm T}$ | Thomson scattering cross-section | $\mathrm{cm}^2$ |
| $D_{\rm A}, D_d, D_s, D_{ds}$ | Angular diameter distances (general, deflector, source, deflector-source) | $\mathrm{Mpc}$ |
| $\beta(z_s, z_d)$ | Geometric lensing efficiency factor $D_{ds}/D_s$ | dimensionless |
| $z_d, z_s$ | Lens (deflector) and source redshifts | dimensionless |
| $M_{\Delta \rm m}, M_{\Delta \rm c}$ | Spherical overdensity mass w.r.t. mean or critical density | $M_\odot$ ($h_{70}^{-1}\,M_\odot$) |
| $r_{\Delta \rm m}, r_{\Delta \rm c}$ | Spherical overdensity radius w.r.t. mean or critical density | $\mathrm{Mpc}$ |
| $f_{\mathrm{gas},500c}$ | Gas mass fraction within $r_{500c}$ | dimensionless |
| $B$ | Mass slope of the *Planck* SZ mass-observable relation | dimensionless |
| $H_0, \Omega_{\rm m}, \Omega_\Lambda$ | Hubble constant, matter density, dark energy density parameters | $70~\mathrm{km\,s^{-1}\,Mpc^{-1}}$, dimensionless |

## Data, Mocks & Tools Used
- **Wide-Field Imager (WFI)** (`entities/wfi`, candidate) — Optical multi-band imaging (*UBVRIZ* subsets) on the 2.2 m MPG/ESO telescope at La Silla for 8 clusters.[^raw]
- [CFHTLS / CFHTLenS](../entities/cfhtls.md) — Public *ugriz* imaging for 4 *Planck* clusters (`PSZ1 G168.02-59.95`, `PSZ1 G230.73+27.70`, `PSZ1 G099.84+58.45`, `PSZ1 G099.48+55.62`).[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZ cluster detections and significance-mass calibration comparison for 5 clusters.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Early SZ and 2013 PSZ1 cluster detections and Compton parameters for 7 clusters.[^raw]
- [CLASH](../entities/clash.md) — Parent survey for strong-lensing clusters MACS J0416.1--2403 and RXC J2248.7--4431.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Frontier Fields observations for MACS J0416.1--2403 and RXC J2248.7--4431.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS-III spectroscopic redshifts for secondary components in cluster fields.[^raw]
- [2MASS](../entities/2mass.md) — *JHK* infrared magnitudes used with stellar locus colours for photometric zero-point calibration in WFI fields lacking standard star observations.[^raw]
- [Astro-WISE / SCAMP / SWarp](../entities/astro-wise.md) — Image reduction, astrometry, and co-addition pipeline for WFI data.[^raw]

## Entities Mentioned
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZ survey providing 5 clusters and MOR benchmark.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — SZ survey providing 7 clusters and 2013 MOR benchmark.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Frontier Fields target overlap for two clusters.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Spectroscopic redshift source for field companions.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Mentioned as an ongoing SZ survey and for cross-matched cluster ACT-CL J0509--5341.[^raw]

## Concepts Covered
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Motivation for calibrating SZ mass-observable relations and scatter.[^raw]
- [Joint optical + SZ / X-ray mass calibration](../concepts/multiwavelength-calibration.md) — Core comparison of WL masses against SPT/Planck SZ observables and hydrostatic X-ray masses.[^raw]
- [Mass-observable / richness-mass scaling relation P(lambda|M,z)](../concepts/mass-richness-relation.md) — Calibration of the SPT and *Planck* SZ mass-observable relations and intrinsic scatter.[^raw]
- [Stacked cluster weak lensing excess surface mass density (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — Cluster WL mass measurement, background $\beta$ estimation, and NFW halo modelling.[^raw]
- [Line-of-sight projection effects (uncorrelated + correlated LSS)](../concepts/projection-effects.md) — Simultaneous WL modelling of secondary/companion structures and blending in the *Planck* beam.[^raw]
- [Halo mass function dn/dM](../concepts/halo-mass-function.md) — Theoretical ingredient linking cluster counts to cosmology and causing Eddington/up-scatter bias in MORs.[^raw]

## Limitations & Caveats
- **Small sample and mass-redshift degeneracy:** With 12 clusters total and only 5 *Planck* clusters in the MOR fit, mass and redshift are strongly correlated, making it difficult to disentangle a shallower mass slope $B$ from a redshift- or size-dependent SZ bias.[^raw]
- **Sample variance, orientation, and blending:** Individual outliers in the *Planck* comparison may reflect halo elongation (indicated by BCG ellipticity), blending with neighbouring structures in the large *Planck* beam (e.g., PLCKESZ G292.5+22.0), or noise/Malmquist bias near the detection threshold.[^raw]
- **Galactic extinction uncertainty:** Low Galactic latitude WFI fields (PLCKESZ G287.0+32.9 and PLCKESZ G292.5+22.0) have spatial extinction variations and model uncertainties of $\approx 0.15$~mag, causing systematic magnitude offsets.[^raw]
- **Limited band coverage:** Most WFI fields lack the 5–6 band coverage required for reliable individual photometric redshifts, necessitating probabilistic magnitude-space $\beta$ estimation.[^raw]

## Key Figures
- `macs0416_BRI_4x4.eps` — *BRI* colour image ($4'\times 4'$ field) of MACS J0416.1--2403.[^raw]
- `plckg287_VRI_4x4.eps` — *VRI* colour image ($4'\times 4'$ field) of PLCKESZ G287.0+32.9.[^raw]
- `plckg287_sl.eps` — Strong lensing features/arcs in PLCKESZ G287.0+32.9.[^raw]
- `plckg292_RRI_4x4.eps` — *RRI* colour image ($4'\times 4'$ field) of PLCKESZ G292.5+22.0.[^raw]
- `plckg292_sl.eps` — Strong lensing features in PLCKESZ G292.5+22.0.[^raw]
- `psz099_gri_4x4.eps` — *gri* colour image ($4'\times 4'$ field) of PSZ1 G099.84+58.45.[^raw]
- `psz099b_gri_8x8.eps` — *gri* colour image ($8'\times 8'$ field) of PSZ1 G099.48+55.62.[^raw]
- `psz168_gri_8x8.eps` — *gri* colour image ($8'\times 8'$ field) of PSZ1 G168.02--59.95.[^raw]
- `psz230_gri_4x4.eps` — *gri* colour image ($4'\times 4'$ field) of PSZ1 G230.73+27.70.[^raw]
- `spt1_BRI_4x4.eps` — *BRI* colour image ($4'\times 4'$ field) of SPT-CL J0509--5342.[^raw]
- `spt2_BRI_4x4.eps` — *BRI* colour image ($4'\times 4'$ field) of SPT-CL J0551--5709.[^raw]
- `spt3_BRI_17x6.eps` — *BRI* colour image ($17'\times 6'$ field) of SPT-CL J2332--5358 and surroundings.[^raw]
- `spt3_sl1.eps` — Strong lensing feature 1 in SPT-CL J2332--5358.[^raw]
- `spt3_sl2.eps` — Strong lensing feature 2 in SPT-CL J2332--5358.[^raw]
- `spt4_VRI_4x4.eps` — *VRI* colour image ($4'\times 4'$ field) of SPT-CL J2355--5056.[^raw]

[^raw]: Gruen, D. (2014). "Weak lensing analysis of SZ-selected clusters of galaxies from the SPT and Planck surveys." 2014MNRAS.442.1507G.
