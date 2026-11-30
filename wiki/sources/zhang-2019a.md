---
type: Source
title: "Dark Energy Survey Year 1 Results: Detection of Intracluster Light at Redshift ∼ 0.25"
description: "Detection and characterization of diffuse intracluster light (ICL) out to 1 Mpc at ~30 mag arcsec^-2 by stacking light profiles of ~280 DES Year 1 redMaPPer clusters at 0.2 < z < 0.3."
tags: ["cluster-astrophysics", "intracluster-light", "des-y1", "author-selection"]
author_selection: true
aliases: ["Zhang2019", "2019ApJ...874..165Z", "1812.04004"]
bibcode: "2019ApJ...874..165Z"
arxiv: "1812.04004"
doi: "10.3847/1538-4357/ab0dfd"
year: 2019
first_author: "Zhang, Y."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:17:13Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019ApJ...874..165Z"
sources:
  - id: "raw"
    resource: "../../raw/2019ApJ...874..165Z"
    title: "Dark Energy Survey Year 1 Results: Detection of Intracluster Light at Redshift ∼ 0.25"
    author: "human:zhang"
    last_modified: "2019-01-01T00:00:00Z"
---

# Zhang (2019): Dark Energy Survey Year 1 Results: Detection of Intracluster Light at Redshift ∼ 0.25

## Summary

This paper reports the detection and characterization of intracluster light (ICL) in galaxy clusters at $0.2 < z < 0.3$ using imaging data from the [Dark Energy Survey (DES)](../entities/des.md)[^raw]. Rather than attempting to separate central galaxies (CGs) from the surrounding diffuse envelope by parametric decomposition, the authors study the CG and ICL simultaneously and distinguish them quantitatively using radial cuts[^raw]. To overcome the low surface brightness of the ICL and ground-based observational systematics, they develop a profile-stacking pipeline that masks detected galaxies and stars in single-exposure (`FINALCUT`) images, averages the radial light profiles across $\sim 280$ clusters, and subtracts light profiles measured around random points to remove sky-subtraction residuals[^raw].

Using [DES Year 1](../entities/des-y1.md) [redMaPPer cluster finder](../entities/redmapper.md) clusters combined with improved sky-subtraction processing from [DES Year 3](../entities/des-y3.md) single-exposure images, the authors achieve a high signal-to-noise detection of the ICL extending to at least $1\,\mathrm{Mpc}$ from the cluster center at a surface brightness of $\sim 30\,\mathrm{mag\,arcsec^{-2}}$[^raw]. They find that the combined ICL and CG contribute $44\% \pm 17\%$ of the total cluster stellar luminosity within $1\,\mathrm{Mpc}$, that the ICL color matches cluster red-sequence galaxies overall while becoming bluer with increasing radius, and that the ICL radial profile exhibits self-similarity when scaled by $R_\mathrm{200m}$, closely tracing a theoretical cluster mass profile from $100\,\mathrm{kpc}$ out to $1\,\mathrm{Mpc}$[^raw].

## Key Claims & Measurements

- **Sample size and mean mass:** The selected subset comprises $\sim 280$ (quoted as $\sim 300$ in the abstract) [DES Year 1](../entities/des-y1.md) [redMaPPer cluster finder](../entities/redmapper.md) clusters at $0.2 < z < 0.3$ after bad-region and depth purging (removing $\sim 2/3$ of the parent sample), with a mean richness-inferred mass of $2.50 \times 10^{14}\,\mathrm{M_\odot}$ assuming a flat $\Lambda\mathrm{CDM}$ cosmology with $h = 0.7$[^raw].
- **Radial extent and surface brightness:** Diffuse ICL is detected out to at least $1\,\mathrm{Mpc}$ from the cluster center, reaching a surface brightness level of $30\,\mathrm{mag\,arcsec^{-2}}$[^raw].
- **Stellar luminosity fraction:** The combined ICL and cluster CG account for $44\% \pm 17\%$ of the total cluster stellar luminosity within $1\,\mathrm{Mpc}$[^raw].
- **ICL color gradient:** The ICL color is broadly consistent with that of cluster red-sequence galaxies, with a radial trend toward bluer colors at larger radii[^raw].
- **Self-similarity and mass tracing:** Across different cluster richness bins, the ICL radial profiles are self-similar after scaling by cluster $R_\mathrm{200m}$ (inferred from richness), and from $100\,\mathrm{kpc}$ to $1\,\mathrm{Mpc}$ the ICL radial profile traces a theoretical cluster mass profile model[^raw].

## Key Equations & Formalism

No explicit displayed equations appear in the provided text excerpt (the middle methodology and results sections are truncated in the source text)[^raw]. Key formal conventions stated in the provided text include:

- **Cosmological convention:** Flat $\Lambda\mathrm{CDM}$ with dimensionless Hubble parameter $h = 0.7$[^raw].
- **Operational CG–ICL separation:** Following an approach analogous to Pillepich et al. (2018), CG and ICL are treated as a continuous light distribution and separated quantitatively via radial cuts, with "ICL" qualitatively referring to diffuse light outside a few $\mathrm{kpc}$ of the CG center[^raw].
- **Random-field background subtraction:** Light profiles measured at 2000 [redMaPPer cluster finder](../entities/redmapper.md) random points ($\sim 7$ times the cluster sample size) are subtracted from the stacked cluster light profiles to cancel sky-subtraction residuals and selection-masking biases[^raw].

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster redshift | dimensionless |
| $h$ | Dimensionless Hubble parameter | $0.7$ (flat $\Lambda\mathrm{CDM}$) |
| $\lambda$ | Cluster optical richness | dimensionless |
| $R_\mathrm{200m}$ | Cluster overdensity radius enclosing 200 times mean matter density | $\mathrm{Mpc}$ (inferred from $\lambda$) |
| $M$ | Cluster halo mass | $\mathrm{M_\odot}$ |
| $\mu$ | Surface brightness (reported to $30\,\mathrm{mag\,arcsec^{-2}}$) | $\mathrm{mag\,arcsec^{-2}}$ |
| $g, r, i, z$ | DES broadband optical filters | AB magnitudes |

## Data, Mocks & Tools Used

- [Dark Energy Survey (DES)](../entities/des.md) — Wide-field optical imaging survey ($5000\,\mathrm{deg^2}$ planned footprint) providing the imaging and cluster data[^raw].
- [DES Year 1](../entities/des-y1.md) — Source of the internal DESDM coadd-based [redMaPPer cluster finder](../entities/redmapper.md) cluster catalog and random-point catalog at $0.2 < z < 0.3$[^raw].
- [DES Year 3](../entities/des-y3.md) — Data processing campaign providing `FINALCUT` single-exposure images with improved sky-background subtraction over the Y1 cluster footprint[^raw].
- [redMaPPer cluster finder](../entities/redmapper.md) — Red-sequence cluster-finding algorithm providing cluster positions, photometric redshifts, richnesses $\lambda$, and random-point catalogs[^raw].

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Primary imaging survey and collaboration[^raw].
- [DES Year 1](../entities/des-y1.md) — Epoch of the cluster and coadd object catalogs[^raw].
- [DES Year 3](../entities/des-y3.md) — Epoch of the improved `FINALCUT` single-exposure sky-subtraction processing[^raw].
- [redMaPPer cluster finder](../entities/redmapper.md) — Cluster catalog and random-point catalog used for sample selection and background subtraction[^raw].
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Prior wide-field survey used for stacked ICL detection (e.g., Zibetti et al. 2005)[^raw].
- [Hubble Space Telescope (HST)](../entities/hst.md) — Space-based observatory used in prior pointed and Frontier Fields ICL studies[^raw].
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future wide-field cosmic survey for which ICL contamination of weak-lensing source fluxes is noted as a potential systematic[^raw].

## Concepts Covered

- [Optical richness estimator](../concepts/cluster-richness.md) — Used to bin clusters, infer $R_\mathrm{200m}$, and test ICL profile self-similarity[^raw].
- [Mass-observable / richness-mass scaling relation](../concepts/mass-richness-relation.md) — Used to estimate the mean cluster mass ($2.50 \times 10^{14}\,\mathrm{M_\odot}$) from richness via Melchior et al. (2017)[^raw].
- [Optical cluster selection bias](../concepts/optical-selection-bias.md) — Cluster selection avoids bright stars and nearby galaxies, accounted for via random-point subtraction and systematic checks[^raw].
- [Stacked cluster weak lensing excess surface mass density](../concepts/weak-lensing-deltasigma.md) — Discussed in context of ICL tracing cluster mass and future LSST weak-lensing source-flux contamination[^raw].
- [PSF, brighter-fatter effect, and focal-plane sensor systematics](../concepts/psf-and-sensor-effects.md) — Instrumental DECam PSF wings and CCD/coadd discontinuities affect low-surface-brightness ICL interpretation at large radii[^raw].

## Limitations & Caveats

- **CG–ICL separation ambiguity:** The outskirts of CGs blend smoothly into the ICL; the analysis does not physically dissect them and instead relies on radial cuts[^raw].
- **Large uncertainty on total luminosity fraction:** The combined ICL + CG luminosity fraction within $1\,\mathrm{Mpc}$ has a substantial relative uncertainty ($44\% \pm 17\%$)[^raw].
- **Aggressive sample purging:** Eliminating clusters within $526^{\prime\prime}$ (2000 coadd pixels) of bright stars, bright galaxies, or the LMC, plus depth cuts, removes $\sim 2/3$ of the parent $0.2 < z < 0.3$ sample[^raw].
- **Low-surface-brightness systematics and noise spikes:** Unmasked outskirts of bright stars/nearby galaxies ($z < 0.05$), coadding sky-flux discontinuities across single exposures or CCD readouts, and uncataloged transients (such as asteroids, especially in $g$-band where object detection uses $r, i, z$) contribute correlated pixel noise and spikes, requiring stacking and random-point subtraction[^raw].
- **Satellite galaxy comparison limited by errors:** With the current sample size, uncertainties are too large to determine whether the ICL traces the theoretical cluster mass profile better or worse than cluster satellite galaxies[^raw].

## Key Figures

- `lambda_vs_z.png` — Redshift and richness ($\lambda$) distribution of the DES Y1 redMaPPer clusters at $0.2 < z < 0.3$, highlighting the selected subset with mean mass $2.50 \times 10^{14}\,\mathrm{M_\odot}$[^raw].
- `cluster_process.png` — Additional figure in raw directory (caption/details truncated in provided text).
- `clusters_lcen_r500.png` — Additional figure in raw directory (caption/details truncated in provided text).
- `decampsf.png` — Additional figure in raw directory (caption/details truncated in provided text).
- `flowchart.pdf` — Additional figure in raw directory (caption/details truncated in provided text).
- `flowchart.png` — Additional figure in raw directory (caption/details truncated in provided text).
- `gr_icl.png` — Additional figure in raw directory (caption/details truncated in provided text).
- `icl.png` — Additional figure in raw directory (caption/details truncated in provided text).
- `individual.png` — Additional figure in raw directory (caption/details truncated in provided text).
- `integration2.png` — Additional figure in raw directory (caption/details truncated in provided text).
- `integration2_mass_v2.png` — Additional figure in raw directory (caption/details truncated in provided text).
- `integration2_v2.png` — Additional figure in raw directory (caption/details truncated in provided text).
- `integration2_v2_clustergalaxy.png` — Additional figure in raw directory (caption/details truncated in provided text).
- `lambda.png` — Additional figure in raw directory (caption/details truncated in provided text).
- `lambda_sigma_rebin.png` — Additional figure in raw directory (caption/details truncated in provided text).

[^raw]: Zhang, Y. (2019). "Dark Energy Survey Year 1 Results: Detection of Intracluster Light at Redshift ∼ 0.25." 2019ApJ...874..165Z.
