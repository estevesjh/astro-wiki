---
type: Source
title: "First results on the cluster galaxy population from the Subaru Hyper Suprime-Cam survey. II. Faint end color-magnitude diagrams and radial profiles of red and blue galaxies at 0.1 &lt; z &lt; 1.1"
description: "Statistical study of red-sequence and blue cluster galaxies down to m_z ~ 24 across 0.1 < z < 1.1 using 1902 CAMIRA clusters in ~232 deg^2 of Subaru HSC S16A data."
tags: ["cluster-galaxies", "red-sequence", "radial-profiles", "hsc"]
aliases: ["2018PASJ...70S..24N", "1709.01136"]
bibcode: "2018PASJ...70S..24N"
arxiv: "1709.01136"
doi: "10.48550/arXiv.1709.01136"
year: 2018
first_author: "Nishizawa, Atsushi J."
journal: "PASJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:06:42Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018PASJ...70S..24N"
sources:
  - id: "raw"
    resource: "../../raw/2018PASJ...70S..24N"
    title: "First results on the cluster galaxy population from the Subaru Hyper Suprime-Cam survey. II. Faint end color-magnitude diagrams and radial profiles of red and blue galaxies at 0.1 &lt; z &lt; 1.1"
    author: "human:nishizawa"
    last_modified: "2018-01-01T00:00:00Z"
---

# Nishizawa (2018): First results on the cluster galaxy population from the Subaru Hyper Suprime-Cam survey. II. Faint end color-magnitude diagrams and radial profiles of red and blue galaxies at 0.1 &lt; z &lt; 1.1

## Summary
This paper investigates the redshift evolution of cluster galaxy populations over $0.1 < z < 1.1$ using 1902 optically selected CAMIRA clusters ($\hat{N}_{\rm mem} > 15$) identified in $\sim 232\,\mathrm{deg}^2$ of Subaru Hyper Suprime-Cam (HSC) Wide S16A imaging.[^raw] By stacking clusters and performing statistical background and foreground subtraction with area corrections from HSC random catalogs, the authors construct color-magnitude diagrams (CMDs) and radial number density profiles down to $m_z \sim 24$ without relying on photometric redshifts of individual galaxies.[^raw]

The stacked CMDs reveal both the red sequence and the blue cloud across the full redshift and magnitude range, showing that the linear red-sequence relation persists down to $m_z \sim 24$ with a small intrinsic color scatter $\sigma_{\rm int}(g-r) < 0.1$ that does not evolve significantly with magnitude or redshift.[^raw] Red galaxies are significantly more concentrated toward cluster centers than blue galaxies, while blue galaxies dominate cluster outskirts; the red galaxy fraction decreases with cluster-centric radius and exhibits a moderate decline toward higher redshift, broadly consistent with predictions from the $\nu^2\mathrm{GC}$ semi-analytical model.[^raw]

## Key Claims & Measurements
- A homogeneous sample of 1902 CAMIRA clusters with richness $\hat{N}_{\rm mem} > 15$ (roughly corresponding to a constant mass limit $M_{200m} = 10^{14}\,M_\odot$) is selected over $\sim 230\,\mathrm{deg}^2$ ($\sim 232\,\mathrm{deg}^2$) of HSC Wide S16A data across $0.1 < z < 1.1$ in 13 redshift bins ($\Delta z = 0.05$ for $z < 0.4$, $\Delta z = 0.1$ for $z \ge 0.4$).[^raw]
- The HSC Wide S16A data reach $5\sigma$ limiting magnitudes ($2''$ aperture) of $26.5, 26.1, 25.9, 25.1,$ and $24.4$ in $g, r, i, z,$ and $y$, respectively ($i = 26.4$ at $5\sigma$ in PSF magnitude, median $i$-band seeing $0\farcs61$), enabling cluster galaxy measurements down to $m_z \sim 24$ ($\sim 1\,\mathrm{mag}$ deeper than DES $z$-band $m_\star + 1.2 \sim 23.2$ at $z = 1$).[^raw]
- The linear red-sequence relation extends down to $m_z \sim 24$ with an intrinsic scatter $\sigma_{\rm int}(g-r) < 0.1$ that remains nearly constant with observed $z$-band magnitude and shows little redshift evolution.[^raw]
- NFW profile fits to the radial number density profiles at $r < 1.0\,h^{-1}\,\mathrm{Mpc}$ yield a significantly smaller transition scale $r_s$ for red galaxies than for blue galaxies, with $r_s$ mildly decreasing with redshift (indicating less concentrated galaxy profiles at higher $z$ for a fixed richness threshold).[^raw]
- Fits using the density jump model of Diemer & Kravtsov (2014) yield a splashback radius $R_{\rm sp}$ (minimum of the 3D logarithmic slope) that is nearly constant with redshift at fixed richness threshold, though $R_{\rm sp}$ is not statistically detected given current uncertainties.[^raw]
- The red galaxy fraction decreases with increasing distance from the cluster center and declines moderately with increasing redshift, showing slight discontinuities at $z \sim 0.4$ and $z \sim 0.7$ where the color definition switches ($g-r$ to $r-i$ to $i-y$).[^raw]
- Comparison with $\nu^2\mathrm{GC}$ semi-analytical model mocks (halos with $M > 10^{14}\,M_\odot$, rest-frame $M_z < -18.5$, $\sim 175$ clusters at $z=1.1$ and $\sim 1000$ at $z=0.13$) shows broad agreement in radial profiles and the redshift decline of the red fraction (reaching $0.5$ at $z=1$), except for a slight observational upturn in the two highest-redshift bins.[^raw]

## Key Equations & Formalism
- Combined galaxy magnitude using forced $z$-band CModel total flux and PSF-matched afterburner colors:
  $$m_x = m_z^{\rm CM} + \left(m_x^{\rm ab} - m_z^{\rm ab}\right)$$
  where $m_z^{\rm CM}$ is the forced $z$-band CModel magnitude and $m_x^{\rm ab}, m_z^{\rm ab}$ are PSF-matched aperture magnitudes measured within a $0\farcs55$ radius on images homogenized to a $1\farcs1$ target PSF.[^raw]
- CAMIRA stellar population synthesis (SPS) metallicity-mass scaling at formation redshift $z_f = 3$:
  $$\log Z_{\rm SPS} = \log Z_{11} + a_Z \log\!\left(\frac{M_*(z_f)}{10^{11}\,M_\odot}\right)$$
  with $\log Z_{11} = -2$, $a_Z = 0.15$, and metallicity scatter $\sigma_{\log Z} = 0.14$ to model the intrinsic red-sequence width.[^raw]
- Linear red-sequence CMD fit applied to $\nu^2\mathrm{GC}$ mock galaxies:
  $$C = \alpha\, m_z + \beta$$
  where $C$ is the redshift-dependent color ($g-r$, $r-i$, or $i-y$), fit to galaxies with $\log_{10}(\mathrm{sSFR}/\mathrm{Gyr}^{-1}) \le -1$ and cluster-centric distance $d \le 0.1\,h^{-1}\,\mathrm{Mpc}$, with red galaxies selected redder than $C - 2\sigma$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $m_x$ | Combined total galaxy magnitude in band $x \in \{g,r,i,z,y\}$ | AB mag (extinction-corrected) |
| $m_z^{\rm CM}$ | Forced $z$-band CModel magnitude | AB mag |
| $m_x^{\rm ab}$ | PSF-matched aperture magnitude ($0\farcs55$ radius, $1\farcs1$ PSF) | AB mag |
| $\hat{N}_{\rm mem}$ | CAMIRA cluster richness ($\hat{N}_{\rm mem} > 15$ cut) | dimensionless |
| $M_{200m}$ | Halo mass within $200\times$ mean matter density | $M_\odot$ |
| $\sigma_{\rm int}(g-r)$ | Intrinsic color scatter of the red sequence | mag |
| $r_s$ | NFW transition (scale) radius of radial profile | $h^{-1}\,\mathrm{Mpc}$ |
| $R_{\rm sp}$ | Splashback radius (minimum logarithmic slope) | $h^{-1}\,\mathrm{Mpc}$ |
| $Z_{\rm SPS}$ | SPS metallicity at formation redshift $z_f = 3$ | dimensionless ($\log Z_{11} = -2$) |
| $\alpha, \beta$ | Slope and zero-point of linear red-sequence CMD fit | $\mathrm{mag}^{-1}$, mag |

## Data, Mocks & Tools Used
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Wide S16A $grizy$ photometric catalog over $\sim 232\,\mathrm{deg}^2$.[^raw]
- [Subaru](../entities/subaru.md) — Telescope used for the HSC imaging survey.[^raw]
- [CAMIRA](../entities/camira.md) — Red-sequence cluster finder providing the 1902-cluster catalog ($\hat{N}_{\rm mem} > 15$, $0.1 < z < 1.1$).[^raw]
- **hscpipe** (`entities/hscpipe`, candidate) — Data reduction pipeline based on the LSST software stack.[^raw]
- [Pan-STARRS1](../entities/pan-starrs.md) — $3\pi$ catalog used for photometric and astrometric calibration.[^raw]
- **nu2GC** (`entities/nu2gc`, candidate) — Semi-analytical model mock galaxy catalogs ($M > 10^{14}\,M_\odot$) for theoretical comparison.[^raw]

## Entities Mentioned
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Primary imaging survey dataset (S16A Wide).
- [Subaru](../entities/subaru.md) — Host telescope for HSC.
- [Pan-STARRS1](../entities/pan-starrs.md) — Photometric and astrometric calibration reference.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Referenced for centroiding/CModel methods and prior cluster catalogs.
- [Dark Energy Survey (DES)](../entities/des.md) — Referenced for SZ cluster galaxy profile depth comparison ($z$-band).
- [Planck Collaboration / CMB](../entities/planck.md) — Reference flat $\Lambda$CDM cosmology ($\Omega_m = 0.31$, $\Omega_\Lambda = 0.69$, $h = 0.7$).
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Origin of the LSST software pipeline underlying `hscpipe`.
- [maxBCG](../entities/maxbcg.md) — Referenced optical red-sequence cluster finder.
- [redMaPPer](../entities/redmapper.md) — Referenced optical red-sequence cluster finder.

## Concepts Covered
- [Cluster Richness](../concepts/cluster-richness.md) — Uses CAMIRA richness $\hat{N}_{\rm mem} > 15$ to select the cluster sample.
- [Projection Effects](../concepts/projection-effects.md) — Mitigated via statistical foreground and background subtraction using HSC random catalogs.
- [Splashback Radius](../concepts/splashback-radius.md) — Constrained via Diemer & Kravtsov (2014) density-jump fits to stacked radial profiles.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Cluster redshifts accurate to $1\%$ via CAMIRA; member profiles measured without individual galaxy photo-$z$.
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Accounts for PSF homogenization ($1\farcs1$) in afterburner aperture photometry and deblending issues in crowded cores.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Notes large scatter between $\hat{N}_{\rm mem}$ and halo mass, deferring weak-lensing mass calibration to future work.
- [NFW Profile](../concepts/nfw-profile.md) — Fit to radial number density profiles at $r < 1.0\,h^{-1}\,\mathrm{Mpc}$ to compare red and blue scale radii $r_s$.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Traced via the radial and redshift evolution of the red galaxy fraction and blue galaxy dominance in outskirts.
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Identified near CAMIRA richness peaks as cluster centers.
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Context for radial segregation of red and blue cluster galaxies.

## Limitations & Caveats
- Deblending failures in `hscpipe` within crowded cluster cores degrade photometry and galaxy colors, likely contributing to the slight upturn in the observed red fraction at $0.9 < z < 1.1$.[^raw]
- Selecting clusters above a fixed richness threshold ($\hat{N}_{\rm mem} > 15$) without weak-lensing mass calibration introduces scatter-driven selection effects and may cause the slight color offset between the stacked red sequence and CAMIRA member galaxies.[^raw]
- Switching color definitions at $z \sim 0.4$ ($g-r \to r-i$) and $z \sim 0.7$ ($r-i \to i-y$) produces slight discontinuities in the red fraction because the $4000\,\text{\AA}$ break aligns differently with adjacent filter pairs.[^raw]
- Current S16A statistical uncertainties prevent a significant detection of the splashback radius $R_{\rm sp}$.[^raw]

## Key Figures
- `check_zmag_evol2.eps` — Redshift and $m_z$ distribution of CAMIRA member galaxies compared with $M_z = -18.5$ SPS tracks and the $m_z = 24.0$ magnitude cut.[^raw]
- `cc_hsc_00.eps`, `cc_hsc_04.eps`, `cc_hsc_08.eps` — Redshift-color relations of CAMIRA red-sequence galaxies compared with spectroscopically calibrated SPS models.[^raw]
- `check_magnitude_scatter_1d.eps` — Intrinsic scatter of the red sequence as a function of magnitude.[^raw]
- `plot_cmd2d_corr.eps`, `plot_cmd2d_uncorr.eps` — Stacked 2D color-magnitude diagrams with and without statistical background subtraction.[^raw]
- `plot_profile_iz00_new.eps`, `plot_profile_iz01_new.eps`, `plot_profile_iz02_new.eps`, `plot_profile_iz03_new.eps` — Radial number density profiles of red and blue cluster galaxies across redshift bins (observations and $\nu^2\mathrm{GC}$ semi-analytical model comparison).[^raw]
- `plot_profile_iz01_mass1_new.eps`, `plot_profile_iz04_mass1_new.eps`, `plot_profile_iz07_mass1_new.eps`, `plot_profile_iz10_mass1_new.eps` — Radial number density profiles across redshift bins.[^raw]

[^raw]: Nishizawa, Atsushi J. (2018). "First results on the cluster galaxy population from the Subaru Hyper Suprime-Cam survey. II. Faint end color-magnitude diagrams and radial profiles of red and blue galaxies at 0.1 &lt; z &lt; 1.1." 2018PASJ...70S..24N.
