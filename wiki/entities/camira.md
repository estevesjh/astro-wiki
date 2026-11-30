---
type: Entity
title: "CAMIRA"
description: "Optical galaxy cluster-finding algorithm based on multi-band identification of red-sequence galaxies calibrated with stellar population synthesis models."
tags: ["code", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:21:55Z }
sources:
  - id: "chiu-2020"
    resource: "../sources/chiu-2020.md"
    title: "The richness-to-mass relation of CAMIRA galaxy clusters from weak-lensing magnification in the Subaru Hyper Suprime-Cam survey"
    author: "human:chiu-i-non"
    last_modified: 2020-01-01T00:00:00Z
  - id: "klein-2022"
    resource: "../sources/klein-2022.md"
    title: "The eROSITA Final Equatorial-Depth Survey (eFEDS). Optical confirmation, redshifts, and properties of the cluster and group catalog"
    author: "human:klein-m"
    last_modified: 2022-01-01T00:00:00Z
  - id: "murata-2019"
    resource: "../sources/murata-2019.md"
    title: "The mass-richness relation of optically selected clusters from weak gravitational lensing and abundance with Subaru HSC first-year data"
    author: "human:murata-ryoma"
    last_modified: 2019-01-01T00:00:00Z
  - id: "nishizawa-2018"
    resource: "../sources/nishizawa-2018.md"
    title: "First results on the cluster galaxy population from the Subaru Hyper Suprime-Cam survey. II. Faint end color-magnitude diagrams and radial profiles of red and blue galaxies at 0.1 &lt; z &lt; 1.1"
    author: "human:nishizawa-atsushi-j"
    last_modified: 2018-01-01T00:00:00Z
  - id: "oguri-2014"
    resource: "../sources/oguri-2014.md"
    title: "A cluster finding algorithm based on the multiband identification of red sequence galaxies"
    author: "human:oguri-masamune"
    last_modified: 2014-01-01T00:00:00Z
---

# CAMIRA

## Overview
**CAMIRA** (Cluster finding algorithm based on Multi-band Identification of Red-sequence gAlaxies) is an optical cluster-finding algorithm designed to operate with an arbitrary set of photometric bandpass filters.[^oguri-2014] It models red-sequence galaxy colors and stellar masses using the Bruzual & Charlot (2003) stellar population synthesis (SPS) model with a Salpeter initial mass function, empirically calibrating residual magnitude offsets and scatters against spectroscopic red-sequence galaxies.[^oguri-2014] Each galaxy is assigned a smooth "number" parameter from its $\chi^2$ fit to the calibrated SPS model, weighted by a stellar-mass filter and a compensated spatial filter that subtracts the local non-uniform background while explicitly correcting for survey masking.[^oguri-2014]

CAMIRA has been applied across wide-field optical surveys ranging from [SDSS](../entities/sdss.md) Data Release 8 (DR8) at $0.1 < z < 0.6$ to [Subaru](../entities/subaru.md) [Hyper Suprime-Cam (HSC)](../entities/hsc.md) Wide imaging extending to $z \sim 1.1$, as well as optical follow-up of [SRG/eROSITA](../entities/erosita.md) X-ray cluster candidates.[^oguri-2014][^nishizawa-2018][^murata-2019][^chiu-2020][^klein-2022]

## Key Facts
- **Subtype:** code[^oguri-2014]
- **Domain:** [Cluster Cosmology](../concepts/cluster-cosmology.md), optical cluster finding, and cluster galaxy populations[^oguri-2014][^nishizawa-2018]
- **Key Specifications:** Multi-band red-sequence identification via calibrated Bruzual & Charlot (2003) SPS models, stellar-mass and compensated spatial filtering, explicit mask corrections, and smooth richness summation ($\hat{N}_{\rm cor}$, $\hat{N}_{\rm mem}$, or $N$).[^oguri-2014][^nishizawa-2018][^murata-2019]
- **Major Catalogs:**
  - [SDSS](../entities/sdss.md) DR8 ($\sim 11960~\mathrm{deg}^2$, calibrated with [SDSS](../entities/sdss.md) and [BOSS](../entities/boss.md)): $71743$ clusters at $0.1 < z < 0.6$ with $\hat{N}_{\rm cor} > 20$ ($M_{\rm vir} \gtrsim 1 \times 10^{14}\,h^{-1}\,M_\odot$).[^oguri-2014]
  - [HSC](../entities/hsc.md) S16A Wide ($\sim 232~\mathrm{deg}^2$): $1902$ clusters with $\hat{N}_{\rm mem} > 15$ over $0.1 < z < 1.1$ (and $1921$ clusters with $N \geq 15$ at $0.1 \leq z_{\rm cl} \leq 1.1$, including $1747$ clusters with $15 \leq N \leq 200$ over $0.1 \leq z_{\rm cl} \leq 1.0$).[^nishizawa-2018][^murata-2019]
  - [HSC](../entities/hsc.md) s17A Wide ($\approx 380~\mathrm{deg}^2$): $3029$ clusters with $N \geq 15$ across $0.2 \leq z < 1.1$.[^chiu-2020]

## Relevance
CAMIRA serves as a primary cluster-finding algorithm for deep multi-band optical surveys—particularly [Subaru](../entities/subaru.md) [HSC](../entities/hsc.md)—enabling optical cluster selection and [Mass-Richness Relation](../concepts/mass-richness-relation.md) calibration out to $z \sim 1.0$–$1.1$.[^nishizawa-2018][^murata-2019][^chiu-2020] In [SDSS](../entities/sdss.md) DR8, its completeness-corrected richness $\hat{N}_{\rm cor}$ exhibits low photometric redshift bias and scatter and tight correlations with X-ray luminosities and temperatures comparable to [redMaPPer](../entities/redmapper.md), while stacked [CFHTLenS](../entities/cfhtlens.md) weak lensing constrains its [Miscentering](../concepts/miscentering.md) fraction ($f_{\rm cen}$) and confirms consistency with the [Halo Mass Function](../concepts/halo-mass-function.md).[^oguri-2014]

On [HSC](../entities/hsc.md) imaging, CAMIRA samples have enabled joint cluster abundance and [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) ($\Delta\Sigma$) constraints on $P(\ln N|M, z)$ (reaching $S/N = 19$ in $0.7 \leq z_{\rm cl} \leq 1.0$ using [Dark Emulator](../entities/dark-emulator.md)), a $9.51\sigma$ weak-lensing magnification calibration of the $N$–$M_{500}$ scaling relation, measurements of faint-end cluster galaxy color-magnitude diagrams down to $m_z \sim 24$, and optical follow-up of [SRG/eROSITA](../entities/erosita.md) eFEDS cluster candidates alongside [MCMF](../entities/mcmf.md).[^murata-2019][^chiu-2020][^nishizawa-2018][^klein-2022]

## Related
- [redMaPPer](../entities/redmapper.md) — Optical red-sequence cluster finder with comparable richness–X-ray correlations and shared abundance–lensing mass-richness methodology[^oguri-2014][^murata-2019]
- [MCMF](../entities/mcmf.md) — Red-sequence confirmation tool applied alongside CAMIRA to [SRG/eROSITA](../entities/erosita.md) eFEDS candidates[^klein-2022]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Primary deep multi-band optical survey used to build high-redshift CAMIRA catalogs up to $z \sim 1.1$[^nishizawa-2018][^murata-2019][^chiu-2020]
- [SDSS](../entities/sdss.md) — Wide-field imaging and spectroscopic survey used for CAMIRA calibration and its 71,743-cluster DR8 catalog[^oguri-2014]
- [BOSS](../entities/boss.md) — Spectroscopic galaxy sample used with [SDSS](../entities/sdss.md) to calibrate CAMIRA's SPS red-sequence model[^oguri-2014]
- [CFHTLenS](../entities/cfhtlens.md) — Weak-lensing shear catalog used for the initial mass-richness and miscentering calibration of CAMIRA[^oguri-2014]
- [Dark Emulator](../entities/dark-emulator.md) — Halo emulator used to model CAMIRA cluster abundance and stacked weak lensing in HSC S16A[^murata-2019]
- [SRG/eROSITA](../entities/erosita.md) — X-ray survey whose eFEDS cluster and group candidates were followed up with CAMIRA and [MCMF](../entities/mcmf.md)[^klein-2022]
- [Cluster Richness](../concepts/cluster-richness.md) — Smooth SPS-weighted cluster richness estimator ($\hat{N}_{\rm cor}$, $\hat{N}_{\rm mem}$, $N$) defined by CAMIRA[^oguri-2014][^nishizawa-2018][^murata-2019]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Scaling relation $P(\ln N|M, z)$ calibrated for CAMIRA using weak-lensing shear, magnification, and cluster abundance[^oguri-2014][^murata-2019][^chiu-2020]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Stacked $\Delta\Sigma$ observable used to calibrate CAMIRA cluster masses[^oguri-2014][^murata-2019]
- [Miscentering](../concepts/miscentering.md) — Central fraction $f_{\rm cen}$ constrained from stacked weak lensing around CAMIRA clusters[^oguri-2014]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Cluster redshifts estimated from CAMIRA's calibrated multi-band red-sequence model[^oguri-2014]

## Source History
- [oguri-2014](../sources/oguri-2014.md) — Introduced the CAMIRA algorithm, constructed the 71,743-cluster SDSS DR8 catalog ($0.1 < z < 0.6$), and calibrated its mass-richness relation via CFHTLenS stacked weak lensing.[^oguri-2014]
- [nishizawa-2018](../sources/nishizawa-2018.md) — Used 1902 HSC S16A CAMIRA clusters ($0.1 < z < 1.1$) to study faint-end color-magnitude diagrams and red/blue galaxy radial profiles.[^nishizawa-2018]
- [murata-2019](../sources/murata-2019.md) — Constrained the richness-mass relation $P(\ln N|M, z)$ of 1747 HSC S16A CAMIRA clusters ($0.1 \leq z_{\rm cl} \leq 1.0$) from joint cluster abundance and stacked weak lensing.[^murata-2019]
- [chiu-2020](../sources/chiu-2020.md) — Calibrated the richness-to-mass ($N$–$M_{500}$) relation of 3029 HSC s17A CAMIRA clusters ($0.2 \leq z < 1.1$) using a $9.51\sigma$ weak-lensing magnification signal.[^chiu-2020]
- [klein-2022](../sources/klein-2022.md) — Applied CAMIRA alongside MCMF to HSC-SSP and DESI Legacy Survey imaging for optical confirmation and redshift estimation of eROSITA eFEDS X-ray cluster candidates.[^klein-2022]

[^chiu-2020]: The richness-to-mass relation of CAMIRA galaxy clusters from weak-lensing magnification in the Subaru Hyper Suprime-Cam survey. human:chiu-i-non. 2020.
[^klein-2022]: The eROSITA Final Equatorial-Depth Survey (eFEDS). Optical confirmation, redshifts, and properties of the cluster and group catalog. human:klein-m. 2022.
[^murata-2019]: The mass-richness relation of optically selected clusters from weak gravitational lensing and abundance with Subaru HSC first-year data. human:murata-ryoma. 2019.
[^nishizawa-2018]: First results on the cluster galaxy population from the Subaru Hyper Suprime-Cam survey. II. Faint end color-magnitude diagrams and radial profiles of red and blue galaxies at 0.1 &lt; z &lt; 1.1. human:nishizawa-atsushi-j. 2018.
[^oguri-2014]: A cluster finding algorithm based on the multiband identification of red sequence galaxies. human:oguri-masamune. 2014.
