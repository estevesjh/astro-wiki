---
type: Source
title: "The XMM Cluster Survey analysis of the SDSS DR8 redMaPPer catalogue: implications for scatter, selection bias, and isotropy in cluster scaling relations"
description: "X-ray analysis of 1,189 SDSS DR8 redMaPPer clusters in the XMM-Newton footprint yielding 456 luminosity and 381 temperature measurements to constrain scaling-relation scatter, selection biases, and sky isotropy."
tags: ["cluster-cosmology", "x-ray-scaling-relations", "selection-bias", "author-selection"]
author_selection: true
aliases: ["2022MNRAS.516.3878G", "2202.11107"]
bibcode: "2022MNRAS.516.3878G"
arxiv: "2202.11107"
doi: "10.48550/arXiv.2202.11107"
year: 2022
first_author: "Giles, P. A."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:20:03Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022MNRAS.516.3878G"
sources:
  - id: "raw"
    resource: "../../raw/2022MNRAS.516.3878G"
    title: "The XMM Cluster Survey analysis of the SDSS DR8 redMaPPer catalogue: implications for scatter, selection bias, and isotropy in cluster scaling relations"
    author: "human:giles"
    last_modified: "2022-01-01T00:00:00Z"
---

# Giles (2022): The XMM Cluster Survey analysis of the SDSS DR8 redMaPPer catalogue: implications for scatter, selection bias, and isotropy in cluster scaling relations

## Summary
This paper presents the X-ray follow-up and scaling-relation analysis of optically selected galaxy clusters from the Sloan Digital Sky Survey Data Release 8 (SDSS DR8) redMaPPer catalogue (`SDSSRM`) using archival observations processed by the XMM Cluster Survey (XCS). Starting from 66,028 SDSS DR8 redMaPPer clusters with richness $\lambda_{\rm RM} > 20$, the authors identify 1,246 clusters within the active area of XCS-processed *XMM-Newton* observations (`SDSSRM-XMM`), which reduces to 1,189 clusters (`SDSSRM-XCS`) after visually removing observations corrupted by high background or bright point-source artefacts. Cross-matching against extended XCS Automated Pipeline Algorithm (`XAPA`) sources and performing visual verification yields 456 confirmed X-ray cluster detections (`SDSSRM-XCS$_{\rm ext}$`) with X-ray luminosity ($L_X$) measurements and 381 clusters with X-ray temperature ($T_X$) measurements from the XCS Post Processing Pipeline (`XCS3P`).[^raw]

Using this homogeneously derived X-ray sample alongside $L_X$ upper limits for 599 of the 733 unmatched clusters (`SDSSRM-XCS$_{\rm unm}$`), the authors investigate the $T_X$–$\lambda_{\rm RM}$, $L_X$–$\lambda_{\rm RM}$, and $L_X$–$T_X$ scaling relations and their intrinsic scatter. They find that the scatter in $T_X$–$\lambda_{\rm RM}$ is roughly one-third of that in $L_X$–$\lambda_{\rm RM}$, and that the $L_X$–$\lambda_{\rm RM}$ scatter is intrinsic and cannot be significantly reduced by increasing sample size. Splitting the sample into clusters targeted deliberately by *XMM-Newton* versus those detected serendipitously reveals significant differences in the $L_X$–$T_X$ and $L_X$–$\lambda_{\rm RM}$ relations (and a smaller difference in $T_X$–$\lambda_{\rm RM}$), even when cluster cores are excluded, pointing to sample incompleteness and selection biases.[^raw]

Finally, the authors test recent claims of spatial anisotropy in the $L_X$–$T_X$ relation across the sky using their single-telescope `SDSSRM-XCS$_{T_X}$` sample of 381 clusters. While they reproduce the dipole-like anisotropy signal reported by Migkas et al. (2020) when running their `lira`-based cone-fitting pipeline on the Migkas et al. (2020) dataset, they find no evidence of anisotropy in the SDSSRM-XCS sample, noting that SDSS's incomplete Southern sky coverage may mask such a signal.[^raw]

## Key Claims & Measurements
- From 66,028 SDSS DR8 redMaPPer clusters with $\lambda_{\rm RM} > 20$ (out of 396,047 total clusters in the parent catalogue), 1,246 fall within the active *XMM-Newton* XCS footprint (`SDSSRM-XMM`), and 1,189 remain after removing 57 problematic observations (`SDSSRM-XCS`).[^raw]
- Cross-matching within $2\,h^{-1}\,\mathrm{Mpc}$ initially associates 782 clusters with extended `XAPA` sources, of which 456 are confirmed as physical associations (`SDSSRM-XCS$_{\rm ext}$`) with $L_X$ measurements, and 381 yield $T_X$ measurements (`SDSSRM-XCS$_{T_X}$`).[^raw]
- The remaining 733 unmatched clusters (`SDSSRM-XCS$_{\rm unm}$`, comprising 407 with no nearby extended `XAPA` source and 326 unassociated projections) are predominantly lower-richness systems ($75\%$ at $\lambda_{\rm RM} < 30$) at larger off-axis angles and higher redshifts; $L_X$ upper limits are estimated for 599 of them.[^raw]
- Three pairs of clusters (6 clusters total) in the matched sample are affected by redMaPPer mispercolation; switching their $\lambda_{\rm RM}$ values leaves one sub-halo below $\lambda_{\rm RM} = 20$ and excludes it from `SDSSRM-XCS$_{\rm ext}$`.[^raw]
- Scatter in the $T_X$–$\lambda_{\rm RM}$ scaling relation is approximately one-third of the scatter in the $L_X$–$\lambda_{\rm RM}$ relation, and the $L_X$–$\lambda_{\rm RM}$ scatter is intrinsic rather than statistical.[^raw]
- Fits to $L_X$–$T_X$ and $L_X$–$\lambda_{\rm RM}$ (and, to a lesser extent, $T_X$–$\lambda_{\rm RM}$) differ systematically between *XMM*-targeted and serendipitously detected sub-samples, and excluding cluster core emission does not remove these differences.[^raw]
- No anisotropy in the $L_X$–$T_X$ normalisation ratio $A/A_{\rm all}$ is detected across the sky in the 381-cluster `SDSSRM-XCS$_{T_X}$` sample for $\theta = 60^{\circ}$ or $\theta = 75^{\circ}$ cones (with $> 30$ clusters per $1^{\circ} \times 1^{\circ}$ Galactic bin), though incomplete Southern sky coverage in SDSS limits sensitivity.[^raw]
- Future archival X-ray studies of optically selected clusters should restrict to serendipitously detected X-ray clusters to avoid observer targeting biases; approximately $450\,\mathrm{deg}^2$ of the Rubin/LSST sky is already covered by *XMM-Newton*.[^raw]

## Key Equations & Formalism
- redMaPPer richness scale radius defining the aperture within which member probabilities are summed:
  $$R_{\lambda} = 1.0\,h^{-1}\,\mathrm{Mpc}\,\left(\frac{\lambda}{100}\right)^{0.2}$$
  where $\lambda$ (denoted $\lambda_{\rm RM}$) is the optical richness.[^raw]
- Combined *XMM-Newton* EPIC exposure time used to filter footprint matches (requiring mean exposure $> 3\,\mathrm{ks}$ and median exposure $> 1.5\,\mathrm{ks}$ within 5 pixels of the RM centroid and at $0.8\,R_{\lambda}$):
  $$t_{\rm exp,tot} = 0.5 \times \mathrm{PN}_{\rm exp} + 0.5 \times (\mathrm{MOS1}_{\rm exp} + \mathrm{MOS2}_{\rm exp})$$
  where $\mathrm{PN}_{\rm exp}$, $\mathrm{MOS1}_{\rm exp}$, and $\mathrm{MOS2}_{\rm exp}$ are the individual EPIC camera exposure times.[^raw]
- Angular-separation uncertainty weighting used in local cone fits for the $L_X$–$T_X$ sky-isotropy test (following Migkas et al. 2020):
  $$\cos\left(\frac{\theta_d}{\theta} \times 90^{\circ}\right)$$
  where $\theta_d$ is the angular separation from the bin centre and $\theta$ is the cone radius ($\theta = 60^{\circ}$ or $75^{\circ}$); an updated weighting $\cos(\theta / 90^{\circ})$ from Migkas et al. (2021) is also tested.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda_{\rm RM}$ | redMaPPer optical cluster richness | dimensionless ($\lambda_{\rm RM} > 20$ cut) |
| $R_{\lambda}$ | redMaPPer cluster scale radius | $h^{-1}\,\mathrm{Mpc}$ |
| $L_X$ | Cluster X-ray luminosity ($0.5$–$2.0\,\mathrm{keV}$ band / $L_{X,52}^{(0.15-1)r_{500}}$) | $\mathrm{erg\,s^{-1}}$ |
| $T_X$ | Cluster X-ray temperature (and core-excluded $T_X^{(0.15-1)r_{500}}$) | $\mathrm{keV}$ |
| $r_{500}$ | Radius enclosing 500 times critical density | $\mathrm{Mpc}$ (or $h^{-1}\,\mathrm{Mpc}$) |
| $\theta_d$ | Angular separation between cluster and sky-bin centre | degrees |
| $\theta$ | Cone radius for local $L_X$–$T_X$ sky-binning | degrees |
| $A$ | Local $L_X$–$T_X$ scaling-relation normalisation | dimensionless ratio $A / A_{\rm all}$ |
| $A_{\rm all}$ | All-sky $L_X$–$T_X$ scaling-relation normalisation | — |
| $H_0$ | Hubble constant (fiducial $70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $\Omega_M$ | Matter density parameter (fiducial $0.3$) | dimensionless |
| $\Omega_\Lambda$ | Dark energy density parameter (fiducial $0.7$) | dimensionless |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 photometric galaxy catalog and `SDSSRM` redMaPPer cluster catalog.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Public archival EPIC (PN, MOS1, MOS2) X-ray observations processed by the XMM Cluster Survey (XCS) using `XMM-SAS` v14.0.0, `wavdetect`/`XAPA`, `xspec`, and `XCS3P`.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster catalog (`SDSSRM`, $\lambda_{\rm RM} > 20$) and central-galaxy membership probabilities.[^raw]
- `lira` — Bayesian linear regression package used to fit X-ray–richness and $L_X$–$T_X$ scaling relations.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Source of the DR8 redMaPPer cluster catalog (`SDSSRM`).[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory providing the archival data for the XCS analysis.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster-finding algorithm used to construct `SDSSRM` and DES cluster samples.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Optical/near-IR survey whose cluster cosmology efforts this X-ray analysis supports.[^raw]
- [DES Year 1](../entities/des-y1.md) — Referenced for the $2.4\sigma$ tension between cluster counts and galaxy clustering/cosmic shear.[^raw]
- [DES Year 3](../entities/des-y3.md) — DES Y3 Gold redMaPPer sample noted for future joint SDSS+DES isotropy coverage.[^raw]
- [LSST Dark Energy Science Collaboration (DESC)](../entities/lsst-desc.md) — Collaboration supported by XCS X-ray scatter and miscentering calibration.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming optical survey with $\approx 450\,\mathrm{deg}^2$ already covered by *XMM-Newton*.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Referenced for archival targets and re-scaled $T_X$ values in Migkas et al. (2020).[^raw]
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — Upcoming X-ray survey expected to uncover the true normalisation and slope of $L_X$–$\lambda$.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Referenced as an ongoing/forthcoming CMB SZ cluster experiment.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Referenced for tension between SZ cluster counts and CMB anisotropy constraints.[^raw]

## Concepts Covered
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda_{\rm RM}$ defined within $R_{\lambda}$ and correlated against $L_X$ and $T_X$.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Constraining intrinsic scatter in the mass–observable relation via $T_X$–$\lambda_{\rm RM}$ and $L_X$–$\lambda_{\rm RM}$.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Comparison of serendipitous vs. *XMM*-targeted sub-samples and flux-incompleteness effects on scaling relations.[^raw]
- [Percolation](../concepts/percolation.md) — Identification and manual correction of three redMaPPer mispercolation pairs in `SDSSRM-XCS$_{\rm ext}$`.[^raw]
- [Miscentering](../concepts/miscentering.md) — Motivation for X-ray centroids relative to optical centres and $0.8\,R_{\lambda}$ exposure filtering.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Combining optical redMaPPer catalogs with X-ray $L_X$ and $T_X$ observables to calibrate scatter.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Impact of MOR scatter, selection bias, and potential $L_X$–$T_X$ anisotropy on cosmological parameter inference.[^raw]
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Motivation for X-ray scatter and miscentering constraints to complement stacked WL mass calibration.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Context of tensions between cluster counts and DES Y1 $3\times2\mathrm{pt}$ / *Planck* CMB constraints.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Projected cluster associations (326 visually rejected matches) and mispercolated nearby systems.[^raw]

## Limitations & Caveats
- SDSS DR8 lacks Southern sky coverage, leaving a large empty region in the Southern sky that limits the $L_X$–$T_X$ isotropy test and creates edge artefacts when clusters in cones have $\theta_d \ge 55^{\circ}$.[^raw]
- Both the *XMM*-targeted and serendipitous sub-samples suffer from selection incompleteness at the low-flux end, and rare X-ray bright clusters are underrepresented in serendipitous fields while overrepresented in ROSAT-driven targeted observations; full forward-modelling of selection incompleteness is deferred.[^raw]
- Using $L_X$–$\lambda_{\rm RM}$ for cosmology is discouraged relative to $T_X$–$\lambda_{\rm RM}$ because $L_X$–$\lambda_{\rm RM}$ exhibits roughly three times larger intrinsic scatter and stronger sensitivity to targeted vs. serendipitous selection.[^raw]
- Non-detections (`SDSSRM-XCS$_{\rm unm}$`) preferentially occur at low richness ($\lambda_{\rm RM} < 30$), high redshift, and large *XMM* off-axis angles where effective exposure and PSF degrade.[^raw]

## Key Figures
- `SDSS_members_2_12.pdf`, `SDSS_XMM_2_12.pdf`, `SDSS_members_2_3.pdf` — Multi-panel cutouts for Abell 2219 (SDSS RMID=2, $z=0.23$, $\lambda_{\rm RM}=199$) showing SDSS optical members, the *XMM* observation with `XAPA` extended/point sources, and ranked central-galaxy candidates.[^raw]
- `anisotropy_sdss_exc_core_slope_fix_old_scale.png`, `anisotropy_sdss_exc_core_slope_fix_old_scale_75.png` — All-sky maps of the local-to-global $L_X^{(0.15-1)r_{500}}$–$T_X^{(0.15-1)r_{500}}$ normalisation ratio $A/A_{\rm all}$ for $\theta = 60^{\circ}$ and $\theta = 75^{\circ}$ cones.[^raw]
- `anisotropy_sdss_exc_core_new_scale.png` — Core-excluded $L_X$–$T_X$ isotropy map using the updated error scaling and free-slope treatment from Migkas et al. (2021).[^raw]
- `camira_comp.pdf` — Comparison figure incorporating CAMIRA cluster data.[^raw]
- `18363_FOV_image.pdf`, `34_SDSS_members.pdf`, `34_XMM_FOV.pdf`, `45060_XMM_9x9.pdf`, `SDSS_in_crc_18_18.png`, `SDSS_members_55078_9.pdf`, `XMM_regions_55078_9.pdf`, `accept_comp.pdf` — Additional cluster FOV/member cutout and comparison figures present in the raw directory.[^raw]

[^raw]: Giles, P. A. (2022). "The XMM Cluster Survey analysis of the SDSS DR8 redMaPPer catalogue: implications for scatter, selection bias, and isotropy in cluster scaling relations." 2022MNRAS.516.3878G.
