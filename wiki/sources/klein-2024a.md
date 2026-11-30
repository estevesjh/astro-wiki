---
type: Source
title: "The ACT-DR5 MCMF galaxy cluster catalog"
description: "Optical and mid-infrared confirmation of ACT-DR5 thermal Sunyaev-Zel'dovich cluster candidates with MCMF, yielding 6,237 clusters with controlled purity and a 16.4-sigma ACT-DR6 CMB lensing detection."
tags: ["cluster-cosmology", "tsz-clusters", "multiwavelength"]
aliases: ["2024A&A...690A.322K", "2406.14754"]
bibcode: "2024A&A...690A.322K"
arxiv: "2406.14754"
doi: "10.1051/0004-6361/202451203"
year: 2024
first_author: "Klein, M."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:14:47Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024A&A...690A.322K"
sources:
  - id: "raw"
    resource: "../../raw/2024A&A...690A.322K"
    title: "The ACT-DR5 MCMF galaxy cluster catalog"
    author: "human:klein"
    last_modified: "2024-01-01T00:00:00Z"
---

# Klein (2024): The ACT-DR5 MCMF galaxy cluster catalog

## Summary
Klein et al. (2024) construct the ACT-DR5 MCMF galaxy cluster catalog by re-running thermal Sunyaev–Zel'dovich effect (tSZE) candidate detection on the Atacama Cosmology Telescope Data Release 5 (ACT-DR5) 98 and 150\,GHz maps across 13,211\,deg$^2$ using the NEMO matched-filter pipeline, followed by systematic optical and mid-infrared confirmation with the Multi-Component Matched Filter (MCMF) tool.[^raw] By lowering the NEMO extraction threshold to $\mathrm{SNR} = 3$ and selecting candidates with $\mathrm{SNR} > 4$, the authors avoid near-threshold incompleteness present in the earlier ACT-DR5 catalog and assemble 12,671 tSZE candidates, 97\% of which are followed up with DESI Legacy Imaging Surveys DR10 (LS-DR10) and nine-year unWISE data.[^raw]

Using richness measurements $\lambda(z)$ around candidates and along random lines of sight within the footprint, MCMF quantifies the contamination fraction $f_{\mathrm{cont}}(\lambda_i, z_i)$ and calibrates the purity of the resulting sample.[^raw] The baseline ACT-DR5 MCMF catalog contains 6,237 confirmed clusters with 10.7\% residual contamination ($\sim 90\%$ purity) and 98\% completeness relative to the tSZE selection, representing a 51\% increase over the previous ACT-DR5 cluster catalog and tripling the $z_{\mathrm{phot}} > 1$ sample to 703 clusters.[^raw] Cross-matches against SPTpol 500d, RASS-MCMF, and eROSITA eRASS1 validate purity and completeness while exposing X-ray extent-selection incompleteness, and cross-correlation with ACT-DR6 CMB lensing maps yields a $16.4\sigma$ detection for the full sample and $4.3\sigma$ at $z > 1$.[^raw]

## Key Claims & Measurements
- **Candidate extraction:** Running NEMO with an extraction threshold of $\mathrm{SNR} = 3$ and selecting $\mathrm{SNR} > 4$ yields 12,671 candidates across 13,211\,deg$^2$, 45\% more than running with a threshold of $\mathrm{SNR} = 4$; the initial tSZE candidate list has a contamination fraction of 53\%, matching Gaussian noise expectations over nearly four orders of magnitude in sample size.[^raw]
- **Baseline ACT-DR5 MCMF catalog:** 6,237 confirmed clusters with 10.7\% residual contamination ($\sim 90\%$ purity) and 98\% completeness relative to the original tSZE selection, representing a $\sim 51\%$ increase (2,080 more clusters) over the previous 4,195-cluster ACT-DR5 catalog, including 327 newly confirmed clusters at $\mathrm{SNR} > 5$.[^raw]
- **High-redshift reach:** The $z_{\mathrm{phot}} > 1$ subsample contains 703 clusters, tripling the number of $z > 1$ clusters compared to the previous ACT-DR5 catalog.[^raw]
- **X-ray cross-matching (RASS-MCMF & eRASS1):** Over 1,000 ACT-DR5 MCMF clusters match RASS-MCMF (with the matched fraction reaching 80–85\% at $z > 0.5$), and just over 1,300 match eROSITA eRASS1 sources, where 43\% of matched ACT-DR5 MCMF clusters are classified in eRASS1 as X-ray point sources rather than groups or clusters.[^raw]
- **CMB lensing detection (ACT-DR6):** Cross-correlating ACT-DR5 MCMF clusters with ACT-DR6 CMB lensing convergence maps gives a $16.4\sigma$ detection for the full catalog and $4.3\sigma$ for the $z > 1$ subsample ($\langle z \rangle \approx 1.2$).[^raw]
- **CMB lensing mass scaling:** Using the Purity-95 subsample, the 5\,arcmin aperture CMB lensing mass scales with tSZE halo mass as $M_{\mathrm{5arcmin}} \propto M_{500}^{1.15 \pm 0.15}$, with the scaling-relation normalization constrained to 6.7\% ($\sim 6\%$) precision.[^raw]

## Key Equations & Formalism
- **MCMF contamination estimator** (comparing cumulative richness distributions along random lines of sight $f_{\mathrm{rand}}$ and toward tSZE candidates $f_{\mathrm{obs}}$ at redshift $z_i$):
  $$f_{\mathrm{cont}}(\lambda_i, z_i) = \frac{\int_{\lambda_i}^{\infty} f_{\mathrm{rand}}(\lambda, z_i)\,d\lambda}{\int_{\lambda_i}^{\infty} f_{\mathrm{obs}}(\lambda, z_i)\,d\lambda}$$
  where $\lambda_i$ is the richness of peak $i$ at redshift $z_i$, and the peak with the lowest $f_{\mathrm{cont}}$ is assigned as the optical counterpart.[^raw]
- **Final catalog contamination** for a selection cut $f_{\mathrm{cont}}(\lambda_i, z_i) \le f_{\mathrm{cont}}^{\mathrm{max}}$:
  $$f_{\mathrm{cont,cat}} = f_{\mathrm{tSZE-cont}} \times f_{\mathrm{cont}}^{\mathrm{max}}$$
  where $f_{\mathrm{tSZE-cont}}$ is the initial contamination fraction of the input tSZE candidate list ($53\%$ for ACT-DR5 $\mathrm{SNR} > 4$).[^raw]
- **CMB lensing aperture mass estimator** within a 5\,arcmin cylinder ($\sim 2$\,Mpc at the median redshift):
  $$M_{\mathrm{5arcmin}} = \sum_i \kappa_i \Sigma_{\mathrm{crit}}$$
  summed over pixels $i$ within 5\,arcmin of the cluster center on the mean CMB lensing convergence map $\kappa$, weighted by the mean critical surface mass density $\Sigma_{\mathrm{crit}}$ of each mass bin.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda(z)$ | Color- and radially-weighted, background-subtracted optical richness within $R_{500}$ | dimensionless |
| $f_{\mathrm{cont}}(\lambda_i, z_i)$ | Contamination probability estimator for richness peak $(\lambda_i, z_i)$ | dimensionless |
| $f_{\mathrm{cont}}^{\mathrm{max}}$ | Maximum $f_{\mathrm{cont}}$ threshold defining the confirmed cluster catalog | dimensionless |
| $f_{\mathrm{tSZE-cont}}$ | Initial contamination fraction of the tSZE candidate list | dimensionless |
| $f_{\mathrm{rand}}(\lambda, z)$ | Richness distribution along random lines of sight | dimensionless |
| $f_{\mathrm{obs}}(\lambda, z)$ | Observed richness distribution toward tSZE candidates | dimensionless |
| $\mathrm{SNR}$ | Thermal Sunyaev–Zel'dovich detection signal-to-noise ratio | dimensionless |
| $M_{500}$ | Halo mass enclosed within $R_{500}$ (critical density overdensity 500) | $\mathrm{M}_\odot$ |
| $R_{500}$ | Cluster radius enclosing mean density $500\,\rho_{\mathrm{c}}(z)$ | Mpc (physical) |
| $\kappa$ | CMB weak gravitational lensing convergence | dimensionless |
| $\Sigma_{\mathrm{crit}}$ | Critical surface mass density for gravitational lensing | $\mathrm{M}_\odot\,\mathrm{Mpc}^{-2}$ |
| $M_{\mathrm{5arcmin}}$ | Projected CMB lensing mass within a 5\,arcmin aperture | $\mathrm{M}_\odot$ |
| $z_{\mathrm{phot}}$ | Photometric cluster redshift | dimensionless |

## Data, Mocks & Tools Used
- [ACT](../entities/act.md) — ACT-DR5 98 and 150\,GHz mm-wave maps (13,211\,deg$^2$) for tSZE candidate detection and ACT-DR6 CMB lensing convergence maps for mass calibration.[^raw]
- **NEMO** (`entities/nemo`, candidate) — Multi-frequency matched-filter tSZE cluster detection pipeline using 16 universal pressure profile templates.[^raw]
- [MCMF](../entities/mcmf.md) — Multi-Component Matched Filter tool run in two instances (LS-DR10 optical and unWISE high-$z$ infrared) for cluster confirmation, photometric redshifts, richnesses, and contamination control.[^raw]
- **Legacy Survey DR10** (`entities/legacy-survey`, candidate) — Optical $g, r, z, i$ and WISE photometry from [DECaLS](../entities/decals.md), [DECam](../entities/decam.md), and [DES](../entities/des.md) covering 97\% of ACT-DR5 candidates.[^raw]
- [WISE](../entities/wise.md) — Nine-year unWISE mid-infrared coadd catalog ($w1, w2$) extending cluster confirmation to $z > 1$.[^raw]
- [SPTpol](../entities/sptpol.md) — SPTpol 500d deeper tSZE cluster catalog used to verify completeness and purity.[^raw]
- [RASS](../entities/rass.md) & [eROSITA](../entities/erosita.md) — RASS-MCMF all-sky and eRASS1 western Galactic hemisphere X-ray catalogs used for multiwavelength cross-matching.[^raw]

## Entities Mentioned
- [ACT](../entities/act.md) — Primary tSZE survey (ACT-DR5) and CMB lensing dataset (ACT-DR6).
- [MCMF](../entities/mcmf.md) — Cluster confirmation and contamination-control algorithm.
- **NEMO** (`entities/nemo`, candidate) — tSZE matched-filter source-detection pipeline.
- **Legacy Survey DR10** (`entities/legacy-survey`, candidate) — Optical imaging dataset for main MCMF confirmation.
- [DESI](../entities/desi.md) — Parent survey program of the Legacy Imaging Surveys.
- [DECaLS](../entities/decals.md) — DECam Legacy Survey component of LS-DR10.
- [DECam](../entities/decam.md) — Optical imager providing $g, r, z, i$ photometry in LS-DR10.
- [DES](../entities/des.md) — Dark Energy Survey imaging incorporated in LS-DR10.
- [WISE](../entities/wise.md) — Mid-infrared space telescope and unWISE catalog used for high-$z$ confirmation.
- [SPTpol](../entities/sptpol.md) — Deeper tSZE survey (500d) used to validate purity and completeness.
- [ROSAT](../entities/rosat.md) — X-ray mission underlying the 2RXS / RASS-MCMF catalog.
- [RASS](../entities/rass.md) — All-sky X-ray survey compared against ACT-DR5 MCMF.
- [eROSITA](../entities/erosita.md) — X-ray survey (eRASS1, eFEDS) compared for point-source vs. extent classification.
- [Planck](../entities/planck.md) — Previous tSZE cluster and cosmology benchmark.
- [redMaPPer](../entities/redmapper.md) — Red-sequence optical cluster-finding methodology referenced in context.
- [Euclid](../entities/euclid.md) — Upcoming near-infrared survey noted for future high-$z$ cluster follow-up.
- [Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming optical survey noted for cluster cosmology.

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for pure, well-characterized tSZE-selected cluster samples.
- [Cluster Richness](../concepts/cluster-richness.md) — Color- and radially-weighted optical richness $\lambda(z)$ within $R_{500}$.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — tSZE mass proxy and CMB lensing mass-to-$M_{500}$ scaling relation.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint tSZE, optical/IR, X-ray (RASS, eRASS1), and CMB lensing comparison.
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Contrast between ICM-based tSZE selection and optical overdensity selection.
- [Projection Effects](../concepts/projection-effects.md) — Quantified via random-line-of-sight richness distributions and $2\sigma$ lensing signal on random lines of sight.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Red-sequence peak-profile redshifts calibrated against spectroscopic clusters.
- [S8 Tension](../concepts/s8-tension.md) — Cosmological context for tSZE cluster abundance and weak-lensing studies.
- [CMB Lensing](../concepts/cmb-lensing.md) — Stacked ACT-DR6 convergence $\kappa$ and $M_{\mathrm{5arcmin}}$ cluster mass estimation.
- [NFW Profile](../concepts/nfw-profile.md) — Projected NFW radial weighting used in MCMF richness estimation.

## Limitations & Caveats
- Optical and IR follow-up covers 97\% of the 12,671 ACT-DR5 candidates, and high-redshift clusters (such as ACT-CL J1424.7+0642 at $\mathrm{SNR} = 7.3$) can still be missed due to LS-DR10 and unWISE depth limits.[^raw]
- The ACT-DR6 CMB lensing maps are not optimized for cluster lensing: imperfect tSZE modeling can bias $\kappa$ low and the $\sim 5$\,arcmin resolution blurs the signal, making the $16.4\sigma$ and $4.3\sigma$ detections conservative estimates.[^raw]
- Interpreting the normalization of the $M_{\mathrm{5arcmin}}$–$M_{500}$ scaling relation is limited by the fixed 5\,arcmin aperture approximation (corresponding to $\sim 2$\,Mpc only at the median redshift) and uncertainties in the tSZE observable–mass relation.[^raw]
- Random lines of sight passing the redshift-dependent MCMF richness cut retain a $2\sigma$ positive CMB lensing convergence signal ($M_{500} \approx 6 \times 10^{13}\,\mathrm{M}_\odot$), which must be modeled and subtracted when correcting stacked lensing profiles for contamination.[^raw]

## Key Figures
- `ACTDR5_nfalse_compvspurity.pdf` — Completeness versus purity trade-off for the ACT-DR5 MCMF catalog.[^raw]
- `ACTDR5_nfalse_fsnr.pdf` — Contamination fraction as a function of tSZE detection SNR.[^raw]
- `ACTDR5_nfalse_fsnr_lin.pdf` — Linear-scale comparison of measured contamination versus Gaussian noise expectation across SNR.[^raw]
- `ACTDR5_nfalse_fsnr_resid.pdf` — Residuals between measured contamination and Gaussian noise model versus SNR.[^raw]
- `ACTDR5_nfalse_methodsnr45.pdf` — Contamination estimation diagnostic at $\mathrm{SNR} > 4.5$.[^raw]
- `ACTDR5_nfalse_purity.pdf` — Catalog purity as a function of selection threshold.[^raw]
- `ACTDR5_Rassoffsets.pdf` — Angular positional offsets between ACT-DR5 MCMF and RASS-MCMF matched clusters.[^raw]
- `ACTMCMF_LensingmassVstszemass.pdf` — ACT-DR6 CMB lensing mass $M_{\mathrm{5arcmin}}$ versus tSZE-based halo mass $M_{500}$.[^raw]
- `ACTMCMF_kappaVSmsz.pdf` — Stacked CMB lensing convergence $\kappa$ versus tSZE mass.[^raw]
- `ACTMCMF_kappaVSmsz_v2.pdf` — Updated stacked CMB lensing convergence $\kappa$ versus tSZE mass.[^raw]
- `ACT-CLJ1416opt.png` — Optical cutout of ACT-CL J1416.[^raw]
- `ACT-CLJ1416xr.png` — X-ray cutout of ACT-CL J1416.[^raw]
- `ACTCLJ1424+0642_opt.png` — Optical cutout of the unconfirmed high-SNR candidate ACT-CL J1424.7+0642 ($\mathrm{SNR} = 7.3$).[^raw]
- `ACTCLJ1424+0642wise.png` — WISE mid-infrared cutout of ACT-CL J1424.7+0642.[^raw]
- `ACT-CLJ1424+0642_racs.png` — RACS radio cutout of ACT-CL J1424.7+0642.[^raw]

[^raw]: Klein, M. (2024). "The ACT-DR5 MCMF galaxy cluster catalog." 2024A&A...690A.322K.
