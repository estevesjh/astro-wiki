---
type: Source
title: "The eROSITA Final Equatorial-Depth Survey (eFEDS). Optical confirmation, redshifts, and properties of the cluster and group catalog"
description: "Optical confirmation, redshift estimation, richnesses, and dynamical-state estimators for 542 X-ray extent-selected cluster and group candidates in the eROSITA eFEDS survey using HSC-SSP and Legacy Survey imaging."
tags: ["cluster-cosmology", "x-ray-clusters", "optical-confirmation"]
aliases: ["2022A&A...661A...4K", "2106.14519"]
bibcode: "2022A&A...661A...4K"
arxiv: "2106.14519"
doi: "10.48550/arXiv.2106.14519"
year: 2022
first_author: "Klein, M."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:11:21Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022A&A...661A...4K"
sources:
  - id: "raw"
    resource: "../../raw/2022A&A...661A...4K"
    title: "The eROSITA Final Equatorial-Depth Survey (eFEDS). Optical confirmation, redshifts, and properties of the cluster and group catalog"
    author: "human:klein"
    last_modified: "2022-01-01T00:00:00Z"
---

# Klein (2022): The eROSITA Final Equatorial-Depth Survey (eFEDS). Optical confirmation, redshifts, and properties of the cluster and group catalog

## Summary
This paper presents the optical follow-up, confirmation, redshift determination, and physical property characterization for the 542 X-ray extent-selected galaxy cluster and group candidates detected in the $\sim 140~\mathrm{deg}^2$ eROSITA Final Equatorial-Depth Survey (eFEDS).[^raw] Observed during eROSITA's Performance Verification phase in November 2019 with an average vignetting-corrected exposure of $\sim 1.3~\mathrm{ks}$ (comparable to the equatorial depth of the four-year all-sky survey), eFEDS serves as a testbed for validating cluster-confirmation tools and selection-function modeling.[^raw]

To identify optical counterparts and suppress non-cluster contaminants (expected at $\sim 19.3\%$--$20\%$ from simulations), the authors apply the multicomponent matched filter (MCMF) red-sequence tool and the CAMIRA optical cluster finder to deep multi-band imaging from the Hyper Suprime-Cam Subaru Strategic Program (HSC-SSP S19A/S20A) and the DESI Legacy Imaging Surveys (LS DR8 / DECaLS plus unWISE).[^raw] Using MCMF's random-superposition contamination estimator $f_{\mathrm{cont}} < 0.3$ alongside cross-matching with public spectroscopic group catalogs, they construct a clean, optically confirmed catalog of 477 clusters and groups out to $z = 1.3$, while also providing optical centers, richnesses, and red-sequence density-map estimators of cluster dynamical state.[^raw]

## Key Claims & Measurements
- **eFEDS survey parameters:** Covers $\sim 140~\mathrm{deg}^2$ with $\sim 350~\mathrm{ks}$ total observing time, corresponding to an average exposure of $\sim 2.3~\mathrm{ks}$ ($\sim 1.3~\mathrm{ks}$ after vignetting correction).[^raw]
- **X-ray candidate sample:** 542 extent-selected sources with extent likelihood $> 6$, detection likelihood $> 5$, and minimum source extent of 2 pixels ($8\arcsec$), predicted by simulations to contain $\sim 80.3\%$ genuine galaxy clusters ($\sim 19.3\%$--$20\%$ non-cluster contaminants).[^raw]
- **Optically confirmed catalog:** Provides redshift estimates for all 542 candidates and defines an optically confirmed sample of 477 clusters and groups reaching $z = 1.3$ (confirming groups out to $z \sim 0.3$), consisting of 470 systems ($98.5\%$) confirmed via MCMF ($f_{\mathrm{cont}} < 0.3$) and 7 additional systems recovered by cross-matching with spectroscopic group catalogs.[^raw]
- **Completeness and optical incompleteness:** MCMF confirms $> 98\%$ of true clusters and groups from photometry alone, rising to $> 99\%$ when including the 7 cross-matched systems; scaling-relation modeling predicts $2\%$ optical incompleteness ($8 \pm 2$ real systems excluded) at $f_{\mathrm{cont}} < 0.3$ and $5\%$ at $f_{\mathrm{cont}} < 0.2$, in good agreement with the 7 recovered systems.[^raw]
- **Contamination measurements:** Cutting at $f_{\mathrm{cont}} < 0.3$ reduces candidate contamination by $70\%$ to an expected $6\%$ residual level; an independent scaling-relation scatter and point-source modeling method measures $6 \pm 3\%$ contamination in the confirmed sample ($28.4 \pm 3.9$ contaminants in the $f_{\mathrm{cont}} < 0.3$, `p_any` $> 0.5$ subset) and $17 \pm 3\%$ in the full 542-candidate list, consistent with $\sim 17\%$ from the confirmed fraction and $\sim 20\%$ from simulations.[^raw]
- **Counterpart ambiguity:** Multiple optical peaks with very low $f_{\mathrm{cont}}$ along the same line of sight occur for $\sim 2\%$ of the X-ray candidates.[^raw]
- **Optical imaging coverage and depth:** HSC-SSP S20A covers $\sim 95\%$ of the eFEDS footprint in $griz$ (analysis uses galaxies brighter than $z = 24~\mathrm{mag}$ at $10\sigma$ extended-source significance with errors $< 0.1~\mathrm{mag}$); LS DR8 DECaLS provides $grz$ imaging at median $5\sigma$ depths of 23.72, 23.27, and 22.22~mag, supplemented by unWISE $W1$ ($3.4~\mu\mathrm{m}$) with star-galaxy separation to $z = 21.7~\mathrm{mag}$.[^raw]

## Key Equations & Formalism
- **X-ray luminosity--mass scaling relation** (used to estimate $r_{500}$ apertures from X-ray count rates):
  $$L_{500,0.5\text{--}2.0\,\mathrm{keV}} = A_\mathrm{X}\left( \frac{M_{500}}{M_\mathrm{piv}} \right)^{B_\mathrm{X}} \left(\frac{E(z)}{E(z_\mathrm{piv})}\right)^2 \left( \frac{1+z}{1+z_\mathrm{piv}} \right)^{\gamma_\mathrm{X}}$$
  with $A_\mathrm{X} = 4.15 \times 10^{44}~\mathrm{erg\,s^{-1}}$, $B_\mathrm{X} = 1.91$, $\gamma_\mathrm{X} = 0.252$, $M_\mathrm{piv} = 6.35 \times 10^{14}~M_\odot$, and $z_\mathrm{piv} = 0.45$, converted from count rate using a MEKAL model ($T = 3~\mathrm{keV}$, $Z = 0.3~Z_\odot$) and $\Omega_M = 0.3$, $\Omega_\Lambda = 0.7$, $H_0 = 70~\mathrm{km\,s^{-1}\,Mpc^{-1}}$.[^raw]
- **Chance-superposition contamination estimator** ($f_{\mathrm{cont},i}$):
  $$f_{\mathrm{cont},i}=\frac{\int_{\lambda_i}^{\infty} f_\mathrm{rand}(\lambda,z_i)\,d\lambda}{\int_{\lambda_i}^{\infty} f_\mathrm{obs}(\lambda,z_i)\,d\lambda}$$
  where $\lambda_i$ and $z_i$ are the richness and redshift of candidate $i$, $f_\mathrm{rand}(\lambda, z_i)$ is the richness distribution along random lines of sight, and $f_\mathrm{obs}(\lambda, z_i)$ is the observed richness distribution of cluster candidates.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Cluster optical richness (weighted excess of red-sequence galaxies) | dimensionless |
| $f_{\mathrm{cont},i}$ | Chance-superposition contamination estimator for candidate $i$ | dimensionless |
| $f_{\mathrm{rand}}(\lambda, z_i)$ | Richness distribution along random lines of sight at $z_i$ | dimensionless |
| $f_{\mathrm{obs}}(\lambda, z_i)$ | Observed richness distribution of cluster candidates at $z_i$ | dimensionless |
| $L_{500,0.5\text{--}2.0\,\mathrm{keV}}$ | X-ray luminosity within $r_{500}$ in $0.5$--$2.0~\mathrm{keV}$ | $\mathrm{erg\,s^{-1}}$ |
| $M_{500}$ | Approximate halo mass within $r_{500}$ | $M_\odot$ |
| $r_{500}$ | Radius enclosing mean density $500\,\rho_{\mathrm{crit}}(z)$ | $\mathrm{Mpc}$ |
| $A_\mathrm{X}, B_\mathrm{X}, \gamma_\mathrm{X}$ | Amplitude, mass slope, and redshift slope of $L_{500}$--$M_{500}$ | $\mathrm{erg\,s^{-1}}$, dimensionless, dimensionless |
| $M_\mathrm{piv}, z_\mathrm{piv}$ | Pivot mass and pivot redshift of the scaling relation | $M_\odot$, dimensionless |
| $E(z)$ | Dimensionless Hubble parameter $H(z)/H_0$ | dimensionless |
| $\texttt{p\_any}$ | Point-source counterpart probability from NWAY | dimensionless |

## Data, Mocks & Tools Used
- [eROSITA](../entities/erosita.md) — X-ray survey telescope providing the eFEDS 542-candidate extent-selected catalog.[^raw]
- [eSASS](../entities/esass.md) — eROSITA Standard Analysis Software System used to process the eFEDS X-ray data.[^raw]
- [HSC](../entities/hsc.md) — Hyper Suprime-Cam Subaru Strategic Program (S19A/S20A $griz$ imaging) used for optical confirmation and richnesses across $\sim 95\%$ of eFEDS.[^raw]
- [DECaLS](../entities/decals.md) — Dark Energy Camera Legacy Survey ($grz$ imaging within Legacy Survey DR8) used for optical follow-up across the eFEDS footprint.[^raw]
- [WISE](../entities/wise.md) — unWISE $W1$ ($3.4~\mu\mathrm{m}$) mid-IR forced photometry combined with LS DR8 $grz$ to improve high-redshift MCMF performance.[^raw]
- [MCMF](../entities/mcmf.md) — Multicomponent matched filter red-sequence confirmation and redshift estimation tool.[^raw]
- [CAMIRA](../entities/camira.md) — Optical cluster finder run in forced mode and cross-matched against eFEDS candidates on HSC-SSP data.[^raw]
- [SDSS](../entities/sdss.md) and [GAMA](../entities/gama.md) — Overlapping spectroscopic surveys used for redshift calibration and group-catalog cross-matching.[^raw]

## Entities Mentioned
- [eROSITA](../entities/erosita.md) — Primary X-ray instrument aboard SRG.[^raw]
- [eSASS](../entities/esass.md) — X-ray data reduction and source detection pipeline.[^raw]
- [HSC](../entities/hsc.md) — Deep optical imaging survey on the [Subaru Telescope](../entities/subaru.md).[^raw]
- [Subaru Telescope](../entities/subaru.md) — 8.2 m telescope hosting HSC.[^raw]
- [DECaLS](../entities/decals.md) — Optical component of the [DESI](../entities/desi.md) Legacy Imaging Surveys using [DECam](../entities/decam.md).[^raw]
- [DECam](../entities/decam.md) — Wide-field camera constructed by [DES](../entities/des.md) and used for DECaLS.[^raw]
- [DES](../entities/des.md) — Dark Energy Survey (prior MCMF $griz$ benchmark).[^raw]
- [DESI](../entities/desi.md) — Legacy Imaging Surveys parent program.[^raw]
- [WISE](../entities/wise.md) — Mid-IR survey providing $W1$ photometry via unWISE.[^raw]
- [SDSS](../entities/sdss.md) — Overlapping optical/spectroscopic survey.[^raw]
- [GAMA](../entities/gama.md) — Overlapping spectroscopic galaxy survey.[^raw]
- [MCMF](../entities/mcmf.md) — Primary optical cluster confirmation tool.[^raw]
- [ROSAT](../entities/rosat.md) / [RASS](../entities/rass.md) — Prior all-sky X-ray survey context.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Effective-area comparison benchmark for eROSITA.[^raw]
- [COSMOS](../entities/cosmos.md) — Prior deep X-ray cluster survey context.[^raw]
- [MCXC](../entities/mcxc.md) — Prior X-ray cluster catalog context.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — Referenced in optical survey acknowledgements.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for controlled X-ray selection functions and low-contamination cluster catalogs.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Red-sequence richness $\lambda$ measured within $r_{500}$ across 230 redshift bins out to $z = 1.3$.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Richness-to-X-ray mass proxy scaling used to model optical incompleteness and sample contamination.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight chance superpositions quantified via $f_{\mathrm{cont},i}$ and random-position runs.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Completeness loss ($2\%$ at $f_{\mathrm{cont}} < 0.3$, $5\%$ at $f_{\mathrm{cont}} < 0.2$) induced by optical confirmation cuts.[^raw]
- [Miscentering](../concepts/miscentering.md) — X-ray-to-BCG positional offsets used in contamination and point-source modeling.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint X-ray count-rate, optical red-sequence, and mid-IR $W1$ follow-up.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Red-sequence photometric redshift estimation out to $z = 1.3$.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF-matched aperture photometry ($1\farcs3$ target PSF, $1\farcs5$ aperture) to mitigate crowded-field deblending failures and bright-star masking flags.[^raw]
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — BCG identification and X-ray-to-BCG offset behavior in cool-core vs. contaminated systems.[^raw]

## Limitations & Caveats
- The approximate $M_{500}$ and $r_{500}$ values used inside MCMF rely on a fixed MEKAL model ($T = 3~\mathrm{keV}$, $Z = 0.3~Z_\odot$) and the \citet{bulbul19} $L_{500}$--$M_{500}$ relation, which can introduce mass- and redshift-dependent biases in $\lambda$ (though $f_{\mathrm{cont}}$ and redshifts remain robust).[^raw]
- Optical confirmation at $f_{\mathrm{cont}} < 0.3$ excludes $\sim 2\%$ ($8 \pm 2$) of genuine clusters/groups, while low-redshift groups are primarily confirmed out to $z \sim 0.3$.[^raw]
- Around $\sim 2\%$ of X-ray candidates exhibit ambiguous multiple optical peaks with similarly low $f_{\mathrm{cont}}$.[^raw]
- In the $f_{\mathrm{cont}} < 0.3$ and `p_any` $> 0.5$ subsample, cool-core clusters with small X-ray-to-BCG offsets or genuine X-ray point-source contamination can cause NWAY to flag the BCG as a point-source candidate, complicating the offset-distribution fit.[^raw]

## Key Figures
- `ACTeFEDSoutlier.png`
- `ID_SRC_2636_141.916_-1.074trim.pdf`
- `cammcmfcomp_lambdac.pdf`
- `compcammcmfreds.pdf`
- `dynesttriangle.pdf`
- `dyns_betaaalpha_2.pdf`
- `dyns_deltaalpha_2.pdf`
- `dyns_xrayoptneighbour_2.pdf`
- `eFEDS137.027_3.437lzplot.pdf`
- `eFEDS_131.128_2.294lamzplot.pdf`
- `eFEDS_138.790_5.256_lzplot.pdf`
- `eFEDS_139.196_1.925.lzplot.pdf`
- `eFEDScontMOldelALLc.pdf`
- `eFEDScontMOldelfc03c.pdf`
- `eFEDScontMOldelfc03pag05c.pdf`

[^raw]: Klein, M. (2022). "The eROSITA Final Equatorial-Depth Survey (eFEDS). Optical confirmation, redshifts, and properties of the cluster and group catalog." 2022A&A...661A...4K.
