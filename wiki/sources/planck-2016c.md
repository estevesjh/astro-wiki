---
type: Source
title: "Planck 2015 results. XXVII. The second Planck catalogue of Sunyaev-Zeldovich sources"
description: "Presents the second Planck Sunyaev-Zeldovich cluster catalogue (PSZ2), detailing extraction pipeline refinements, multiwavelength validation, redshift updates from PSZ1, and delivered data and selection-function products."
tags: ["cluster-cosmology", "sunyaev-zeldovich", "cluster-catalogs"]
aliases: ["2016A&A...594A..27P", "1502.01598"]
bibcode: "2016A&A...594A..27P"
arxiv: "1502.01598"
doi: "10.48550/arXiv.1502.01598"
year: 2016
first_author: "Planck Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:03:18Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016A&A...594A..27P"
sources:
  - id: "raw"
    resource: "../../raw/2016A&A...594A..27P"
    title: "Planck 2015 results. XXVII. The second Planck catalogue of Sunyaev-Zeldovich sources"
    author: "human:planck"
    last_modified: "2016-01-01T00:00:00Z"
---

# Planck Collaboration (2016): Planck 2015 results. XXVII. The second Planck catalogue of Sunyaev-Zeldovich sources

## Summary
The second Planck catalogue of Sunyaev-Zeldovich (SZ) sources (PSZ2) updates the 2013 PSZ1 release with refined cluster extraction pipelines, expanded multiwavelength external validation, and standardized catalogue and selection-function products.[^raw] The provided text covers the paper's appendices, documenting high-redshift SDSS confirmations, redshift revisions relative to PSZ1, algorithmic updates to the three detection pipelines (`MMF1`, `MMF3`, and `PwS`), and the schema of the released FITS products.[^raw]

Across the 782 clusters in PSZ2 that also had redshift estimates in PSZ1, the same redshift is retained in all but 43 cases, with 11 significant discrepancies resolved using [redMaPPer](../entities/redmapper.md) richness consistency, [ROSAT](../entities/rosat.md) X-ray emission, and follow-up spectroscopy.[^raw] External validation incorporates optical, infrared, X-ray, and SZ counterparts from [SDSS](../entities/sdss.md), [WISE](../entities/wise.md), [Pan-STARRS](../entities/pan-starrs.md), [MCXC](../entities/mcxc.md), [ACT](../entities/act.md), [SPT](../entities/spt-sz.md), and AMI, alongside a neural-network quality flag (`Q_NEURAL`) to identify low-reliability or IR-contaminated detections.[^raw]

The delivered products consist of the union catalogue, individual pipeline catalogues containing $256 \times 256$ two-dimensional $(\theta_s, Y_{5R500})$ posterior grids and redshift-dependent $M_{\text{sz}}$ arrays, and FITS selection-function files encoding the $N_{\text{side}} = 2048$ Galactic survey mask and a $30 \times 32 \times 12$ completeness data cube.[^raw]

## Key Claims & Measurements
- Four high-redshift clusters are confirmed in [SDSS](../entities/sdss.md) around previously unmatched [Planck](../entities/planck.md) detections, all showing coincident [WISE](../entities/wise.md) infrared confirmations and significant [ROSAT](../entities/rosat.md) $0.5\text{--}2.4\,\text{keV}$ X-ray emission consistent with $M_{\text{sz}}$: PSZ2 G076.18-47.30 ($z = 0.666$, $N_z = 3$), PSZ2 G087.39+50.92 ($z = 0.748$, $N_z = 1$), PSZ2 G089.39+69.36 ($z = 0.68$), and PSZ2 G097.52+51.70 ($z = 0.7$).[^raw]
- PSZ2 G097.52+51.70 is identified as a near line-of-sight projection of components at $z = 0.7$ and $z = 0.333$ separated by $1.91\,\text{arcmin}$; the SZ source is associated with the $z = 0.7$ system because it lies closer to the SZ centre ($0.714\,\text{arcmin}$ vs. $2.47\,\text{arcmin}$) and is coincident ($0.23\,\text{arcmin}$) with the [ROSAT](../entities/rosat.md) X-ray centre.[^raw]
- Out of 782 PSZ2 clusters with PSZ1 redshift estimates, 43 differ: 25 have non-significant differences ($|\Delta z| \le 0.03$ and $|\Delta z|/z \le 0.1$) updated from [redMaPPer](../entities/redmapper.md) or Planck follow-ups, 7 are updated with Planck ENO follow-up redshifts (1 from PSZ1 SDSS, 2 from [Pan-STARRS](../entities/pan-starrs.md), 4 from earlier Planck photometric follow-ups), and 11 are significant revisions resolved individually.[^raw]
- Among the 11 significant redshift revisions, PSZ2 G310.81+83.91 is left unconfirmed as a possibly spurious detection because its [SDSS](../entities/sdss.md) candidate ($\lambda$ insufficiently rich in [redMaPPer](../entities/redmapper.md)) lacks [ROSAT](../entities/rosat.md) emission and point sources are detected at $353$ and $545\,\text{GHz}$ with a contaminated neural-network spectrum.[^raw]
- In `MMF1`, position estimation now uses sub-pixel marginalized posteriors, positional error radius estimation is debugged, and the 2D $(Y, \theta)$ contour grid expands dynamically when the $91\%$ confidence region is not fully contained (except for $\text{SNR} < 5$ detections).[^raw]
- In `MMF3`, reverting to the theoretical background estimator across the full SNR range (rather than map standard deviation at $\text{SNR} > 20$) removes high-SNR $(\theta_s, Y_{5R500})$ contour bias, while increasing SNR and shifting contours for $\text{SNR} > 20$ detections relative to PSZ1.[^raw]
- In `PwS`, parameterizing the iteratively recalibrated cross-channel covariance matrix changes SNR by $\sim 12\%$ while leaving other parameter estimates unchanged, and $(\theta_s, Y_{5R500})$ priors are switched from cosmology/mass-function priors to non-informative Jeffrey's priors.[^raw]
- The `MSZ` mass proxy reports hydrostatic $M_{500}$ in units of $10^{14}\,M_\odot$ with $67\%$ statistical confidence errors from [Planck](../entities/planck.md) measurement uncertainties alone, excluding scaling-relation parameter errors, intrinsic scatter, and selection systematics.[^raw]
- Union catalogue `POS_ERR` values give the $95\%$ confidence interval of the radial displacement distribution in arcminutes, and `Q_NEURAL < 0.4` flags low-reliability detections.[^raw]

## Key Equations & Formalism
*(Note: The main body of the paper is truncated in the provided text; the relations below are taken directly from the appendices.)*

- Significant redshift discrepancy criterion between PSZ1 and PSZ2:
  $$|\Delta z| > 0.03 \quad \text{or} \quad \frac{|\Delta z|}{z} > 0.1$$
  where $\Delta z$ is the difference between the PSZ1 and PSZ2 redshift assignments at redshift $z$.[^raw]

- Neural-network quality flag:
  $$\texttt{Q\_NEURAL} = 1 - Q_{\text{bad}}$$
  where $Q_{\text{bad}}$ is the bad-detection metric and $\texttt{Q\_NEURAL} < 0.4$ indicates a low-reliability detection.[^raw]

- Hydrostatic SZ mass proxy ($M_{\text{sz}}$): defined in the catalogue notes as the hydrostatic mass $M_{500}$ obtained by slicing the $(\theta_s, Y_{5R500})$ parameter contours with the best-fit $Y\text{--}M$ scaling relation of Arnaud et al. (2010) as a prior.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster redshift ($z_{\text{spec}}$ spectroscopic, $z_{\text{phot}}$ photometric) | dimensionless |
| $\Delta z$ | Difference between PSZ1 and PSZ2 redshift estimates | dimensionless |
| $N_z$ | Number of cluster members with spectroscopic redshifts | dimensionless |
| $\lambda$ | Optical cluster richness from redMaPPer | dimensionless |
| $\alpha_{\text{BCG}}, \delta_{\text{BCG}}$ | Right ascension and declination of the brightest cluster galaxy (J2000) | degrees |
| $M_{\text{sz}}$ | SZ mass proxy (hydrostatic $M_{500}$ from $Y\text{--}M$ prior) | $10^{14}\,M_\odot$ |
| $M_{500}$ | Hydrostatic cluster mass within $R_{500}$ | $10^{14}\,M_\odot$ |
| $Y_{5R500}$ | Integrated Compton-$y$ parameter within $5R_{500}$ | $10^{-3}\,\text{arcmin}^2$ (union) / $\text{arcmin}^2$ (individual) |
| $Y_{500}$ | Integrated Compton-$y$ parameter within $R_{500}$ (selection cube) | $\text{arcmin}^2$ |
| $\theta_s$ | Cluster angular scale radius | $\text{arcmin}$ |
| $\theta_{500}$ | Cluster angular radius corresponding to $R_{500}$ | $\text{arcmin}$ |
| $\theta_{\text{err}}$ | Positional error radius | $\text{arcmin}$ |
| $Q_{\text{bad}}$ | Neural-network bad-detection score ($\texttt{Q\_NEURAL} = 1 - Q_{\text{bad}}$) | dimensionless |

## Data, Mocks & Tools Used
- [Planck Collaboration](../entities/planck.md) — source CMB/SZ multi-frequency maps and `MMF1`, `MMF3`, and `PwS` cluster extraction pipelines.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — optical overdensity searches for high-redshift confirmations and spectroscopic/photometric cluster redshifts.[^raw]
- [redMaPPer](../entities/redmapper.md) — optical cluster richness ($\lambda$) and photometric redshifts used to resolve PSZ1/PSZ2 redshift discrepancies and projection ambiguities.[^raw]
- [ROSAT](../entities/rosat.md) — $0.5\text{--}2.4\,\text{keV}$ X-ray maps used for growth-curve luminosity checks and counterpart centroiding.[^raw]
- [WISE](../entities/wise.md) — infrared overdensity confirmation (`WISE_FLAG`) for high-redshift cluster candidates.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — optical follow-up imaging providing updated photometric redshifts.[^raw]
- [MCXC](../entities/mcxc.md), [Atacama Cosmology Telescope (ACT)](../entities/act.md), [South Pole Telescope (SPT)](../entities/spt-sz.md), and **AMI** (`entities/ami`, candidate) — external X-ray and SZ catalogues/observations cross-matched in the PSZ2 union catalogue.[^raw]

## Entities Mentioned
- [Planck Collaboration](../entities/planck.md) — producer of the PSZ2 SZ catalogue and selection function.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — optical survey used for high-z confirmations and redshift cross-checks.
- [redMaPPer](../entities/redmapper.md) — optical cluster catalogue and richness estimator.
- [ROSAT](../entities/rosat.md) — X-ray survey used for $0.5\text{--}2.4\,\text{keV}$ confirmation and NORAS/BCS redshifts.
- [WISE](../entities/wise.md) — infrared survey used for high-z candidate validation.
- [Pan-STARRS](../entities/pan-starrs.md) — optical follow-up source for updated redshifts.
- [MCXC](../entities/mcxc.md) — meta-catalogue of X-ray detected clusters cross-matched in PSZ2.
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — external SZ catalogue cross-matched in PSZ2.
- [South Pole Telescope (SPT)](../entities/spt-sz.md) — external SZ catalogue cross-matched in PSZ2.
- **AMI** (`entities/ami`, candidate) — radio/SZ follow-up providing Bayesian evidence (`AMI_EVIDENCE`).

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — cosmology sample flag (`COSMO`), completeness selection functions, and cluster count products.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — joint SZ, X-ray ([ROSAT](../entities/rosat.md)/[MCXC](../entities/mcxc.md)), optical ([SDSS](../entities/sdss.md)/[redMaPPer](../entities/redmapper.md)), and IR ([WISE](../entities/wise.md)) validation.
- [Projection Effects](../concepts/projection-effects.md) — line-of-sight superpositions resolved via richness and X-ray centering (e.g., PSZ2 G097.52+51.70, G020.66+37.99, G121.13+49.64, G143.26+65.24, G151.19+48.27).
- [Cluster Richness](../concepts/cluster-richness.md) — [redMaPPer](../entities/redmapper.md) $\lambda$ values used to test consistency with the Planck SZ signal.
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — $M_{\text{sz}}$ defined as hydrostatic $M_{500}$ under the Arnaud et al. (2010) $Y\text{--}M$ prior.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — updates and cross-checks between $z_{\text{phot}}$ and $z_{\text{spec}}$ across PSZ1 and PSZ2.

## Limitations & Caveats
- The `MSZ` uncertainty estimates (`MSZ_ERR_UP`, `MSZ_ERR_LOW`, and the third extension HDU of individual catalogues) include only [Planck](../entities/planck.md) measurement uncertainties at fixed $Y\text{--}M$ scaling relation, omitting statistical errors on the scaling relation, intrinsic scatter, and selection-bias systematics.[^raw]
- Line-of-sight projections can bias optical photometric redshifts toward secondary foreground or background systems (e.g., PSZ2 G020.66+37.99, G097.52+51.70, G121.13+49.64, G151.19+48.27).[^raw]
- Point-source contamination at $353$ and $545\,\text{GHz}$ can produce spurious SZ-like detections, flagged via `IR_FLAG` and `Q_NEURAL < 0.4` (illustrated by the unconfirmed candidate PSZ2 G310.81+83.91).[^raw]
- In `MMF1`, dynamic expansion of the 2D $(Y, \theta)$ grid when the $91\%$ confidence region is not contained is not applied to detections with $\text{SNR} < 5$.[^raw]
- Because the middle sections of the source manuscript are truncated in the provided excerpt, full-sample detection counts, completeness curves, and main-text scaling-relation derivations are not included here.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Planck Collaboration (2016). "Planck 2015 results. XXVII. The second Planck catalogue of Sunyaev-Zeldovich sources." 2016A&A...594A..27P.
