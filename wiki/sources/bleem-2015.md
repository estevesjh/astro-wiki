---
type: Source
title: "Galaxy Clusters Discovered via the Sunyaev-Zel'dovich Effect in the 2500-Square-Degree SPT-SZ Survey"
description: "Presents the complete Sunyaev-Zel'dovich-selected galaxy cluster catalog from the 2500-square-degree SPT-SZ survey, including optical/NIR confirmations, redshifts, and mass estimates."
tags: ["cluster-cosmology", "sunyaev-zeldovich", "spt-sz", "author-selection"]
author_selection: true
aliases: ["2015ApJS..216...27B", "1409.0850"]
bibcode: "2015ApJS..216...27B"
arxiv: "1409.0850"
doi: "10.1088/0067-0049/216/2/27"
year: 2015
first_author: "Bleem, L. E."
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:14:31Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015ApJS..216...27B"
sources:
  - id: "raw"
    resource: "../../raw/2015ApJS..216...27B"
    title: "Galaxy Clusters Discovered via the Sunyaev-Zel'dovich Effect in the 2500-Square-Degree SPT-SZ Survey"
    author: "human:bleem"
    last_modified: "2015-01-01T00:00:00Z"
---

# Bleem (2015): Galaxy Clusters Discovered via the Sunyaev-Zel'dovich Effect in the 2500-Square-Degree SPT-SZ Survey

## Summary
This paper presents the complete catalog of galaxy cluster candidates selected via their thermal Sunyaev-Zel'dovich (SZ) effect signature from the full 2500 $\mathrm{deg}^2$ South Pole Telescope (SPT-SZ) survey, which was observed from 2008 to 2011 across 19 contiguous fields at 95, 150, and 220 GHz.[^raw] Using a spatial-spectral matched filter and peak-finding algorithm applied to the 95 and 150 GHz maps, the authors identify cluster candidates above a statistical significance threshold of $\xi = 4.5$ (and a higher-purity subset at $\xi > 5.0$).[^raw]

Dedicated ground- and space-based optical and near-infrared (NIR) follow-up imaging is used to confirm overdensities of similarly colored galaxies in the direction of the SZ candidates and to measure photometric redshifts, supplemented by spectroscopic redshifts for a subset of systems.[^raw] Because the thermal SZ surface brightness is independent of redshift and the SPT beam sizes ($1.6'$, $1.1'$, and $1.0'$ at 95, 150, and 220 GHz) are well matched to massive clusters at high redshift, the catalog achieves a mass threshold $M_{500}(\rho_{\mathrm{crit}})$ that is nearly independent of redshift above $z \sim 0.25$ and extends to $z > 1.4$.[^raw] Cluster masses are estimated using the $\xi$–mass scaling relation framework from Reichardt et al. (2013) under a fixed flat $\Lambda$CDM cosmology ($\Omega_{\mathrm{m}} = 0.3$, $h = 0.7$, $\sigma_8 = 0.8$).[^raw]

## Key Claims & Measurements
- The SPT-SZ survey covers $\sim 2500\ \mathrm{deg}^2$ of the southern sky ($20^{\mathrm{h}}$ to $7^{\mathrm{h}}$ in R.A., $-65^\circ$ to $-40^\circ$ in declination) across 19 fields ($\sim 70$ to $250\ \mathrm{deg}^2$ each, with $\sim 4\%$ border overlap), mapped to approximate depths of 40, 18, and $70\ \mu\mathrm{K}_{\mathrm{CMB}}\text{-arcmin}$ at 95, 150, and 220 GHz, respectively.[^raw]
- Measured non-relativistic thermal SZ band centers are 97.6 GHz and 152.9 GHz for the 95 and 150 GHz bands, while the 220 GHz band lies near the thermal SZ null ($\sim 220$ GHz); telescope beams are roughly $1.6'$, $1.1'$, and $1.0'$ at 95, 150, and 220 GHz.[^raw]
- From simulated data, the purity of the SZ-selected catalog is estimated to be $75\%$ at $\xi \ge 4.5$ and $95\%$ at $\xi \ge 5.0$.[^raw]
- Follow-up optical/NIR imaging was obtained for all candidates above $\xi = 4.7$ and for 119 ($81\%$) of the remaining candidates down to $\xi = 4.5$, yielding 250 newly discovered clusters reported for the first time in this work.[^raw]
- Of the confirmed clusters, 83 ($16\%$) lie at $z \ge 0.8$ and 37 ($7\%$) lie at $z \ge 1$, including three newly reported *Spitzer*-identified systems at $z > 1.5$: SPT-CL J0459$-$4947 ($\xi = 6.29$), SPT-CL J0446$-$4606 ($\xi = 5.71$), and SPT-CL J0334$-$4645 ($\xi = 4.83$).[^raw]
- Notable extreme systems in the catalog include SPT-CL J2248$-$4431 (ACO S1063; $\xi = 42.4$, $z = 0.351$, $M_{500} = 17.3 \times 10^{14}\ h_{70}^{-1}\ M_\odot$), SPT-CL J0102$-$4915 ("El Gordo"; $\xi = 39.9$, $z = 0.870$, $M_{500} = 14.4 \times 10^{14}\ h_{70}^{-1}\ M_\odot$), SPT-CL J0658$-$5556 (Bullet Cluster; $\xi = 39.0$, $z = 0.296$, $M_{500} = 16.9 \times 10^{14}\ h_{70}^{-1}\ M_\odot$), SPT-CL J2344$-$4243 (Phoenix Cluster; $\xi = 27.4$, $z = 0.596$, $M_{500} = 12.0 \times 10^{14}\ h_{70}^{-1}\ M_\odot$), SPT-CL J2106$-$5844 ($\xi = 22.2$, $z = 1.132$, $M_{500} = 8.3 \times 10^{14}\ h_{70}^{-1}\ M_\odot$), and SPT-CL J2040$-$4451 ($z = 1.478$, highest-redshift spectroscopically confirmed SPT cluster).[^raw]
- Thirty-four additional strong gravitational lensing clusters are reported in this work (including SPT-CL J2344$-$4243 and SPT-CL J2138$-$6008), alongside 16 lensing clusters identified in *Hubble Space Telescope* weak-lensing imaging.[^raw]

## Key Equations & Formalism
- Thermal Sunyaev-Zel'dovich CMB temperature distortion along the line of sight:
  $$\Delta T = T_{\mathrm{CMB}} \, f_{\mathrm{SZ}}(x) \int n_{\mathrm{e}} \frac{k_{\mathrm{B}} T_{\mathrm{e}}}{m_{\mathrm{e}} c^2} \sigma_{\mathrm{T}} \, dl \equiv T_{\mathrm{CMB}} \, f_{\mathrm{SZ}}(x) \, y_{\mathrm{SZ}}$$
  where $T_{\mathrm{CMB}}$ is the mean CMB temperature, $n_{\mathrm{e}}$ and $T_{\mathrm{e}}$ are the intracluster electron number density and temperature, $\sigma_{\mathrm{T}}$ is the Thomson cross-section, $k_{\mathrm{B}}$ is the Boltzmann constant, $c$ is the speed of light, and $y_{\mathrm{SZ}}$ is the Compton $y$-parameter.[^raw]
- Frequency dependence of the thermal SZ effect:
  $$f_{\mathrm{SZ}}(x) = \left( x \frac{e^x + 1}{e^x - 1} - 4 \right) (1 + \delta_{\mathrm{rc}})$$
  where $x \equiv h\nu / (k_{\mathrm{B}} T_{\mathrm{CMB}})$ is the dimensionless frequency and $\delta_{\mathrm{rc}}$ accounts for relativistic corrections (significant for $T_{\mathrm{e}} \gtrsim 8\ \mathrm{keV}$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta T$ | CMB temperature distortion from the thermal SZ effect | $\mu\mathrm{K}_{\mathrm{CMB}}$ |
| $T_{\mathrm{CMB}}$ | Mean cosmic microwave background temperature | $\mathrm{K}$ ($2.73\ \mathrm{K}$ blackbody reference) |
| $f_{\mathrm{SZ}}(x)$ | Dimensionless thermal SZ spectral frequency dependence | dimensionless |
| $x$ | Dimensionless photon frequency $h\nu / (k_{\mathrm{B}} T_{\mathrm{CMB}})$ | dimensionless |
| $y_{\mathrm{SZ}}$ | Line-of-sight Compton $y$-parameter | dimensionless |
| $\delta_{\mathrm{rc}}$ | Relativistic correction to the thermal SZ spectrum | dimensionless |
| $n_{\mathrm{e}}$ | Intracluster medium electron number density | $\mathrm{cm}^{-3}$ |
| $T_{\mathrm{e}}$ | Intracluster medium electron temperature | $\mathrm{K}$ or $\mathrm{keV}$ |
| $\xi$ | SPT-SZ matched-filter detection signal-to-noise ratio | dimensionless |
| $M_{500}$ | Cluster mass within radius of $500 \rho_{\mathrm{crit}}(z)$ | $h_{70}^{-1}\ M_\odot$ |
| $\sigma_{95}, \sigma_{150}, \sigma_{220}$ | Map noise depths at 95, 150, and 220 GHz | $\mu\mathrm{K}\text{-arcmin}$ |
| $z$ | Cluster redshift (photometric or spectroscopic) | dimensionless |

## Data, Mocks & Tools Used
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — 95, 150, and 220 GHz millimeter-wave survey data across 19 fields ($\sim 2500\ \mathrm{deg}^2$) used for matched-filter cluster detection.[^raw]
- [Spitzer Space Telescope](../entities/spitzer.md) — IRAC imaging (PIDs 60099, 70053, 80012, 10101) used to confirm and estimate redshifts for high-redshift ($z > 1$) cluster candidates.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — ACS imaging (programs 12246, 12477, 13412) used for weak-lensing mass calibration and strong-lensing arc identification.[^raw]
- **Blanco 4m / MOSAIC & NEWFIRM, Magellan / IMACS, FourStar, LDSS3 & Megacam, VLT / FORS2, Gemini-S / GMOS, MPG/ESO 2.2m / WFI, ESO NTT / EFOSC, and Swope / SITe3** (`entities/ground-followup-telescopes`, candidate) — Optical and NIR imaging and spectroscopy for cluster confirmation and redshift determination.[^raw]

## Entities Mentioned
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Primary 2500 $\mathrm{deg}^2$ SZ survey providing the cluster catalog.[^raw]
- [SPTpol](../entities/sptpol.md) — Successor receiver fielded on SPT continuing the SZ cluster program.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Reference SZ cluster catalog (e.g., joint detection of SPT-CL J0615$-$5746).[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Deep optical imaging for weak-lensing mass calibration, Frontier Fields (ACO S1063), and strong-lensing identification.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Independent SZ survey with overlapping cluster detections and strong-lensing identifications (e.g., El Gordo).[^raw]
- [Spitzer Space Telescope](../entities/spitzer.md) — Space-based NIR imaging for $z > 1$ cluster confirmation.[^raw]

## Concepts Covered
- **Thermal Sunyaev-Zel'dovich (tSZ) Effect** (`concepts/thermal-sunyaev-zeldovich-effect`, candidate) — Primary detection mechanism via inverse-Compton scattering of CMB photons off hot ICM electrons.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for compiling a clean, high-mass, wide-redshift-range cluster sample to constrain $\Omega_{\mathrm{m}}$, $\sigma_8$, neutrino masses, and cosmic acceleration.[^raw]
- [Multiwavelength Mass Calibration](../concepts/multiwavelength-calibration.md) — Calibration of the SZ $\xi$–mass relation and ongoing follow-up using X-ray, galaxy velocity dispersion, and weak-lensing measurements.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Weak-lensing mass calibration observations (including *HST* data) used to anchor cluster mass estimates.[^raw]
- **Strong Gravitational Lensing** (`concepts/strong-gravitational-lensing`, candidate) — Identification of 34 additional strong-lensing clusters via bright optical arcs in follow-up imaging.[^raw]

## Limitations & Caveats
- Optical/NIR follow-up imaging is complete above $\xi = 4.7$ but covers only $81\%$ (119) of the remaining candidates between $\xi = 4.5$ and $\xi = 4.7$; candidates without optical/NIR counterparts are assigned lower redshift limits rather than point estimates.[^raw]
- Catalog purity drops from $95\%$ at $\xi \ge 5.0$ to $75\%$ at $\xi \ge 4.5$ based on simulations, reflecting increased noise contamination at lower significance.[^raw]
- Point-source masking reduces the effective searched area across the 19 fields.[^raw]
- Reported $M_{500}$ values rely on the best-fit $\xi$–mass relation from Reichardt et al. (2013) under a fixed flat $\Lambda$CDM cosmology ($\Omega_{\mathrm{m}} = 0.3$, $h = 0.7$, $\sigma_8 = 0.8$), rather than joint cosmological fitting.[^raw]
- The list of strong gravitational lenses is neither exhaustive nor uniformly selected due to heterogeneous image depth and seeing across follow-up datasets.[^raw]

## Key Figures
- `ra21hdec-60_minfilt_cutout_90.pdf` — Minimally filtered 95 GHz cutout of the `ra21hdec-60` field showing primary CMB fluctuations, emissive point sources, and SZ decrements.[^raw]
- `ra21hdec-60_minfilt_cutout_150.pdf` — Minimally filtered 150 GHz cutout of the `ra21hdec-60` field.[^raw]
- `ra21hdec-60_szfilt_cutout_zoom.pdf` — Zoomed SZ-filtered cutout of the `ra21hdec-60` field.[^raw]
- `optfilt_plus_weight_1d.pdf` — One-dimensional profile of the spatial-spectral matched filter and weighting.[^raw]
- `false_2500d.pdf` — Simulated false-detection / purity behavior as a function of $\xi$ for the 2500 $\mathrm{deg}^2$ survey.[^raw]
- `2500_simulation_4p5.pdf` — Simulation-based completeness or purity characterization down to $\xi = 4.5$.[^raw]
- `highz_cmd.pdf` — Color–magnitude diagram for high-redshift ($z > 1$) cluster confirmation.[^raw]
- `redshift_test.pdf` — Validation of photometric redshift estimates against spectroscopic measurements.[^raw]
- `sn_dnsz_log.pdf` — Distribution of cluster candidates in detection significance $\xi$ and redshift.[^raw]
- `2500_mass_redshift.pdf` — Mass ($M_{500}$) versus redshift distribution of the 2500 $\mathrm{deg}^2$ SPT-SZ cluster sample.[^raw]
- `cluster_6panel.pdf` — Multi-panel optical/NIR cluster cutouts, including newly identified strong-lensing systems such as SPT-CL J2344$-$4243 and SPT-CL J2138$-$6008.[^raw]

[^raw]: Bleem, L. E. (2015). "Galaxy Clusters Discovered via the Sunyaev-Zel'dovich Effect in the 2500-Square-Degree SPT-SZ Survey." 2015ApJS..216...27B.
