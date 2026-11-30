---
type: Source
title: "Cool Cores in Clusters of Galaxies in the Dark Energy Survey"
description: "An archival Chandra X-ray study of 99 DES Y3 redMaPPer galaxy clusters finding a ~20% cool-core fraction with no significant evolution across redshift or richness."
tags: ["cluster-astrophysics", "cool-cores", "x-ray-observations"]
aliases: ["2023RNAAS...7...86G", "2305.02365"]
bibcode: "2023RNAAS...7...86G"
arxiv: "2305.02365"
doi: "10.48550/arXiv.2305.02365"
year: 2023
first_author: "Graham, K."
journal: "RNAAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:20:21Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023RNAAS...7...86G"
sources:
  - id: "raw"
    resource: "../../raw/2023RNAAS...7...86G"
    title: "Cool Cores in Clusters of Galaxies in the Dark Energy Survey"
    author: "human:graham"
    last_modified: "2023-01-01T00:00:00Z"
---

# Graham (2023): Cool Cores in Clusters of Galaxies in the Dark Energy Survey

## Summary
This paper investigates the prevalence of cool cores in optically-selected galaxy clusters from the [Dark Energy Survey (DES)](../entities/des.md) as a function of redshift and optical richness.[^raw] Using the [redMaPPer](../entities/redmapper.md) v6.4.22+2 catalog from [DES Year 3](../entities/des-y3.md) cross-matched with archival [Chandra X-ray Observatory](../entities/chandra.md) observations, the authors assemble a sample of 99 clusters spanning $0.11 < z < 0.87$ and $25 < \lambda < 207$ after quality, contamination, and signal-to-noise filtering.[^raw]

X-ray temperatures are measured using an updated version of the **MATCha** (`entities/matcha`, candidate) pipeline that separately fits the core temperature $T_{\mathrm{core}}$ within $0.15\,r_{500}$ of the X-ray peak and the core-cropped outer temperature $T_{r500}$.[^raw] Defining cool-core clusters via the temperature ratio $T_{\mathrm{core}}/T_{r500} < 0.7$, the authors identify 21 cool-core clusters and 78 non-cool-core clusters (a cool-core fraction of $\sim 20\%$) and find no statistically significant variation in the $T_{\mathrm{core}}/T_{r500}$ distributions or cool-core fractions when splitting the sample by redshift ($z = 0.45$) or richness ($\lambda = 100$).[^raw]

## Key Claims & Measurements
- **Sample size and parameter range:** 99 DES Y3 redMaPPer clusters with archival Chandra imaging, spanning $0.11 < z < 0.87$ and $25 < \lambda < 207$, after requiring successful core and core-cropped $r_{500}$ temperature fits, no foreground/background contamination flags, imaging-mode data, and $\mathrm{S/N} \ge 9$ within 500 kpc.[^raw]
- **Overall cool-core fraction:** 21 cool-core clusters and 78 non-cool-core clusters are identified using $T_{\mathrm{core}}/T_{r500} < 0.7$, corresponding to an overall cool-core fraction of $\sim 20\%$.[^raw]
- **Temperature uncertainty:** Core temperatures have an average uncertainty of $\approx 20\%$, which has a negligible impact on the derived cool-core fractions relative to statistical errors.[^raw]
- **Redshift split ($z = 0.45$):** High-redshift clusters ($z \ge 0.45$, 32 clusters) yield a cool-core fraction of $0.25 \pm 0.09$, compared to $0.19 \pm 0.05$ for low-redshift clusters ($z < 0.45$, 67 clusters), with a two-sample KS test $p$-value of $0.74$ between the $T_{\mathrm{core}}/T_{r500}$ distributions.[^raw]
- **Richness split ($\lambda = 100$):** High-richness clusters ($\lambda \ge 100$, 54 clusters) yield a cool-core fraction of $0.22 \pm 0.06$, compared to $0.20 \pm 0.08$ for low-richness clusters ($\lambda < 100$, 45 clusters), with a two-sample KS test $p$-value of $0.75$ between the $T_{\mathrm{core}}/T_{r500}$ distributions.[^raw]
- **Sensitivity to bin thresholds:** Varying the redshift and richness split thresholds produces consistent cool-core fractions around $\sim 0.2$ in all cases.[^raw]

## Key Equations & Formalism
- Cool-core classification criterion based on the ratio of core X-ray temperature (within $0.15\,r_{500}$ of the X-ray peak) to the core-cropped $r_{500}$ temperature:
  $$\frac{T_{\mathrm{core}}}{T_{r500}} < 0.7$$
  where $r_{500}$ is the radius enclosing a mean density equal to 500 times the critical density.[^raw]
- Sample selection boundaries and nominal bin splits:
  $$0.11 < z < 0.87, \qquad 25 < \lambda < 207, \qquad z_{\mathrm{split}} = 0.45, \qquad \lambda_{\mathrm{split}} = 100$$
  where $z$ is cluster redshift and $\lambda$ is redMaPPer optical richness.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster redshift | dimensionless |
| $\lambda$ | redMaPPer optical richness | dimensionless |
| $r_{500}$ | Radius enclosing 500 times the critical density | physical distance (e.g., kpc) |
| $T_{\mathrm{core}}$ | X-ray temperature within $0.15\,r_{500}$ of the X-ray peak | keV |
| $T_{r500}$ | Core-cropped X-ray temperature within $r_{500}$ | keV |
| $T_{\mathrm{core}}/T_{r500}$ | Ratio of core temperature to outer core-cropped temperature | dimensionless |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3](../entities/des-y3.md) — optical imaging survey providing the parent cluster catalog.[^raw]
- [redMaPPer](../entities/redmapper.md) — optical cluster finder (Y3 v6.4.22+2 catalog) used to select clusters and assign richness $\lambda$.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — archival X-ray imaging observations used to measure cluster gas temperatures.[^raw]
- **MATCha** (`entities/matcha`, candidate) — Mass Analysis Tool for Chandra pipeline updated to fit $T_{\mathrm{core}}$ within $0.15\,r_{500}$ and core-cropped $T_{r500}$.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — optical survey whose Y3 cluster sample is analyzed.[^raw]
- [DES Year 3](../entities/des-y3.md) — specific data release of the redMaPPer cluster catalog (v6.4.22+2).[^raw]
- [redMaPPer](../entities/redmapper.md) — optical cluster-finding algorithm used for sample selection.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray telescope providing archival cluster observations.[^raw]
- **MATCha** (`entities/matcha`, candidate) — automated X-ray analysis pipeline for Chandra cluster temperatures and luminosities.[^raw]
- [eROSITA](../entities/erosita.md) — X-ray survey referenced for comparison regarding cool-core selection bias in the eFEDS sample.[^raw]

## Concepts Covered
- **Cool-Core Clusters** (`concepts/cool-core-clusters`, candidate) — clusters with central radiative cooling suppressed by feedback, identified here via $T_{\mathrm{core}}/T_{r500} < 0.7$.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — optical richness $\lambda$ used as a mass proxy to bin the cluster sample.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN feedback invoked to prevent runaway cooling flows in cluster cores.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — X-ray follow-up of optically-selected DES redMaPPer clusters.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — discussion of cool-core selection biases in X-ray versus SZ and optical cluster samples.[^raw]

## Limitations & Caveats
- The sample lacks a significant number of clusters at high redshifts ($z > 0.7$) and low richnesses ($\lambda < 60$), limiting sensitivity to trends in those regimes.[^raw]
- Clusters are primarily drawn from targeted archival Chandra observations, which may introduce selection biases toward cool-core systems compared to SZ-selected samples.[^raw]
- Defining cool cores solely via $T_{\mathrm{core}}/T_{r500} < 0.7$ is a simplification compared to full temperature-profile fitting out to the virial radius.[^raw]
- Bin uncertainties are estimated from Poisson $\sqrt{N_{\mathrm{CC}}}$ counts in each bin due to the modest total sample size of 99 clusters.[^raw]

## Key Figures
- `CC_Note_figure.png` — Two-panel histogram comparing $T_{\mathrm{core}}/T_{r500}$ distributions split by redshift ($z \ge 0.45$ vs. $z < 0.45$, left) and richness ($\lambda \ge 100$ vs. $\lambda < 100$, right), with a vertical blue line marking the $0.7$ cool-core threshold.[^raw]

[^raw]: Graham, K. (2023). "Cool Cores in Clusters of Galaxies in the Dark Energy Survey." 2023RNAAS...7...86G.
