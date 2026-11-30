---
type: Source
title: "Tidal Interactions and Mergers in Intermediate-redshift EDisCS Clusters"
description: "Measures the fraction of tidal interactions and mergers across 11 clusters, 7 groups, and field galaxies at 0.4 <= z <= 0.8 in the ESO Distant Cluster Survey (EDisCS) using HST-ACS imaging and calibrated G-M20 morphology."
tags: ["galaxy-evolution", "galaxy-mergers", "cluster-galaxies", "ediscs"]
aliases: ["2018ApJ...869....6D", "1810.01430"]
bibcode: "2018ApJ...869....6D"
arxiv: "1810.01430"
doi: "10.3847/1538-4357/aaeb87"
year: 2018
first_author: "Deger, Sinan"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:58:30Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018ApJ...869....6D"
sources:
  - id: "raw"
    resource: "../../raw/2018ApJ...869....6D"
    title: "Tidal Interactions and Mergers in Intermediate-redshift EDisCS Clusters"
    author: "human:deger"
    last_modified: "2018-01-01T00:00:00Z"
---

# Deger (2018): Tidal Interactions and Mergers in Intermediate-redshift EDisCS Clusters

## Summary

Deger et al. (2018) investigate the fraction of tidal interactions and mergers with well-identified observability timescales ($f_{\rm TIM}$) across galaxy clusters, groups, and the accompanying field at $0.4 \leq z \leq 0.8$ using Hubble Space Telescope (HST) Advanced Camera for Surveys (ACS) F814W imaging and photometric/spectroscopic catalogs from the ESO Distant Cluster Survey (EDisCS).[^raw] The sample comprises 11 clusters, 7 groups (defined as structures with velocity dispersion $\sigma < 400\ \mathrm{km\, s^{-1}}$), and field galaxies drawn from 10 EDisCS fields, with stellar masses derived via `iSEDfit` SED fitting.[^raw]

To measure $f_{\rm TIM}$ across both the spectroscopically confirmed sample and the combined photometric+spectroscopic (`phot+spec`) sample, the authors combine visual morphological classifications of the spectroscopic subsample with an automated $G-M_{20}$ classification.[^raw] They calibrate a linear tidal interaction and merger (TIM) decision boundary in $G-M_{20}$ space by maximizing purity ($\rho = 1.46$) against the visual classifications, and examine how $f_{\rm TIM}$ depends on redshift, cluster velocity dispersion, global environment, local density, and projected radius-velocity phase space.[^raw]

## Key Claims & Measurements

- **Sample sizes:** After quality cuts, the EDisCS-HST sample contains 11 clusters (429 `phot+spec` members across 7 clusters with reliable photo-$z$'s, and 163 spectroscopic members across all 10 tabulated clusters—note CL1227.9-1138a is excluded), 7 groups (34 spectroscopic members), and field galaxies (178 `phot+spec`, 69 spectroscopic) at $0.4 \leq z \leq 0.8$.[^raw]
- **Redshift and velocity dispersion trends:** There is marginal evidence for higher $f_{\rm TIM}$ at higher redshift $z$, though the null hypothesis of no correlation cannot be ruled out at higher than 68% confidence; no trend is found between $f_{\rm TIM}$ and cluster velocity dispersion $\sigma$.[^raw]
- **Environmental dependence:** $f_{\rm TIM}$ exhibits suggestive peaks in galaxy groups and tentatively in cluster outskirts at $R > 0.5 \times R_{200}$, indicating that intermediate-density environments boost tidal interactions and mergers.[^raw]
- **Local density:** Analysis of local densities for spectroscopic cluster members reveals no overall trend between $f_{\rm TIM}$ and local density, except for a potential enhancement at the very highest densities.[^raw]
- **Projected phase space:** In projected radius-velocity phase space for cluster members, TIM galaxies and undisturbed galaxies have only a 6% probability of being drawn from the same parent population in their velocity distribution and a 37% probability in their radial distribution.[^raw]
- **Discriminatory power of $G$ and $M_{20}$:** Kolmogorov-Smirnov (KS) tests on the spectroscopic sample yield $p = 0.0003$ ($0.03\%$) for $G$ and $p = 10^{-10}$ for $M_{20}$ between visually classified TIM and undisturbed galaxies, showing that $M_{20}$ is particularly effective at separating TIM galaxies.[^raw]

## Key Equations & Formalism

- **Group vs. cluster velocity dispersion threshold:**
  $$\sigma < 400\ \mathrm{km\, s^{-1}}$$
  where $\sigma$ is the structure velocity dispersion used to classify galaxy groups following Poggianti et al. (2009).[^raw]
- **Field galaxy selection slice:**
  $$|\Delta z| \leq 0.2$$
  around each cluster redshift (excluding cluster members), restricted to $z > 0.5$ for photometric field and cluster samples where EDisCS photometry brackets the $4000\ \mathrm{\AA}$ break.[^raw]
- **Cluster radial boundary for outskirt enhancement:**
  $$R > 0.5 \times R_{200}$$
  where $R$ is the projected cluster-centric radius from the brightest cluster galaxy (BCG) and $R_{200}$ is the cluster virial-scale radius.[^raw]
- **Calibrated $G-M_{20}$ decision boundary:** A linear boundary in $G-M_{20}$ space parameterized by y-intercept and slope is selected at maximum purity $\rho = 1.46$ (with accepted high-purity lines spanning $\rho > 1.35$; the explicit equation in Section 3 is omitted in the truncated text).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $f_{\rm TIM}$ | Fraction of tidal interactions and mergers | dimensionless |
| $z$ | Redshift | dimensionless |
| $\sigma$ | Cluster or group line-of-sight velocity dispersion | $\mathrm{km\, s^{-1}}$ |
| $R_{200}$ | Cluster characteristic radius | Mpc |
| $G$ | Gini coefficient of galaxy light distribution | dimensionless |
| $M_{20}$ | Second-order moment of the brightest 20% of galaxy flux | dimensionless |
| $\rho$ | Purity of the $G-M_{20}$ TIM decision line | dimensionless |
| $N_{\rm phot+spec}$ | Number of combined photometric and spectroscopic members | count |
| $N_{\rm spec}$ | Number of spectroscopically confirmed members | count |
| $\Delta z$ | Redshift slice width for field selection | dimensionless |
| $H_0$ | Hubble constant ($70$) | $\mathrm{km\, s^{-1}\, Mpc^{-1}}$ |

## Data, Mocks & Tools Used

- [Hubble Space Telescope (HST)](../entities/hst.md) — ACS F814W imaging (1 orbit in cluster outskirts, 5 orbits in cluster cores) across 10 EDisCS fields.[^raw]
- **ESO Distant Cluster Survey (EDisCS)** (`entities/ediscs`, candidate) — Photometric (`BVIK`, `BVIJK`, or `VRIJK`) and spectroscopic catalogs of clusters, groups, and field galaxies at $0.4 \leq z \leq 0.8$.[^raw]
- **VLT FORS2** (`entities/vlt-fors2`, candidate) — Extensive optical spectroscopy providing spectroscopic redshifts for cluster, group, and field galaxies.[^raw]
- **Las Campanas Distant Cluster Survey (LCDCS)** (`entities/lcdcs`, candidate) — Parent survey from which EDisCS cluster candidates were drawn.[^raw]
- **iSEDfit** (`entities/isedfit`, candidate) — SED-fitting suite used to derive galaxy stellar masses from photometry and redshifts.[^raw]

## Entities Mentioned

- [Hubble Space Telescope (HST)](../entities/hst.md) — Space-based F814W imaging for galaxy morphology and $G-M_{20}$ measurements.[^raw]
- **ESO Distant Cluster Survey (EDisCS)** (`entities/ediscs`, candidate) — Primary cluster, group, and field galaxy survey analyzed in this study.[^raw]
- **VLT FORS2** (`entities/vlt-fors2`, candidate) — Spectrograph used for EDisCS redshift follow-up.[^raw]
- **Las Campanas Distant Cluster Survey (LCDCS)** (`entities/lcdcs`, candidate) — Source catalog for EDisCS cluster selection.[^raw]
- **iSEDfit** (`entities/isedfit`, candidate) — Stellar mass estimation code.[^raw]

## Concepts Covered

- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Examines galaxy mergers as a driver of morphological transformation from late-type to early-type/S0 galaxies across global and local environments.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Discusses environmental quenching mechanisms (strangulation/starvation, ram-pressure stripping, harassment) alongside merger-driven evolution.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Contrasted with tidal interactions and mergers as an alternative cluster environmental process.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Used to extend cluster and field membership (`phot+spec` sample) at $z > 0.5$ with 90% completeness.[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Used as the cluster centers for projected radial profiles ($R/R_{200}$) and galactic cannibalism context.[^raw]
- [Galaxy Stellar Mass Function](../concepts/stellar-mass-function.md) — Stellar masses ($\log M_* / M_\odot$) are computed for the sample to define mass-complete galaxy selections.[^raw]
- **Tidal Interactions and Mergers** (`concepts/tidal-interactions-and-mergers`, candidate) — Central phenomenon quantified via $f_{\rm TIM}$ across clusters, groups, and field.[^raw]
- **$G-M_{20}$ Morphology** (`concepts/g-m20-morphology`, candidate) — Automated non-parametric structural classification calibrated against visual TIM identifications.[^raw]

## Limitations & Caveats

- **Statistical significance of redshift trend:** The sample cannot rule out the null hypothesis of no correlation between $f_{\rm TIM}$ and $z$ at greater than 68% confidence.[^raw]
- **Automated classification limits:** The $G-M_{20}$ method can miss diffuse, low-surface-brightness tidal features (incompleteness) and suffer from noise-induced contamination at low signal-to-noise ratios, necessitating visual calibration.[^raw]
- **Photometric redshift reliability:** Photometric redshifts are unreliable at $z < 0.5$ because the photometry does not extend shortward of the $4000\ \mathrm{\AA}$ break; consequently, CL1138.2-1133, CL1138.2-1133a, and $z < 0.5$ field galaxies rely solely on spectroscopy.[^raw]
- **Group and poor-cluster contamination:** Galaxy groups ($\sigma < 400\ \mathrm{km\, s^{-1}}$) and CL1354.2-1230a are restricted to spectroscopic members only to avoid photometric contamination, and CL1227.9-1138a is excluded entirely because only 2 spectroscopic members remain after selection cuts.[^raw]
- **Spatial coverage:** CL1138.2-1133a and CL1354.2-1230a are too off-center in spectroscopic observations to probe out to $0.5 \times R_{200}$ (excluded from radial and velocity analyses), and some clusters (such as CL1232.5-1250) lack HST-ACS coverage out to the full $R_{200}$.[^raw]

## Key Figures

- `Cluster+Group-G-M20.pdf` — $G-M_{20}$ parameter space distribution for cluster and group galaxies.[^raw]
- `3bins-After-EDisCS-Comments.pdf` — Three-bin comparison plot from the EDisCS analysis.[^raw]
- `EDCSNJ1037535-1244006-M.png`, `EDCSNJ1040355-1156537-m.png`, `EDCSNJ1054198-1146337-M.png`, `EDCSNJ1054247-1146238-0.png`, `EDCSNJ1054259-1148307-0.png`, `EDCSNJ1054297-1148146-T.png`, `EDCSNJ1054303-1149132-i.png`, `EDCSNJ1103355-1244515-T.png`, `EDCSNJ1103373-1246364-0.png`, `EDCSNJ1138102-1133379-0.png`, `EDCSNJ1216387-1203120-T.png`, `EDCSNJ1216447-1201282-M.png`, `EDCSNJ1232297-1250080-0.png` — HST-ACS F814W galaxy cutout images for individual EDisCS galaxies.[^raw]

[^raw]: Deger, Sinan (2018). "Tidal Interactions and Mergers in Intermediate-redshift EDisCS Clusters." 2018ApJ...869....6D.
