---
type: Source
title: "Spectroscopic quantification of projection effects in the SDSS redMaPPer galaxy cluster catalogue"
description: "Empirical measurement of line-of-sight projection effects in the low-redshift SDSS DR8 redMaPPer cluster catalogue using spectroscopic redshifts of candidate members."
tags: ["cluster-cosmology", "projection-effects", "sdss-redmapper", "author-selection"]
author_selection: true
aliases: ["2021MNRAS.505...33M", "2011.07070"]
bibcode: "2021MNRAS.505...33M"
arxiv: "2011.07070"
doi: "10.1093/mnras/stab1243"
year: 2021
first_author: "Myles, J."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:19:09Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021MNRAS.505...33M"
sources:
  - id: "raw"
    resource: "../../raw/2021MNRAS.505...33M"
    title: "Spectroscopic quantification of projection effects in the SDSS redMaPPer galaxy cluster catalogue"
    author: "human:myles"
    last_modified: "2021-01-01T00:00:00Z"
---

# Myles (2021): Spectroscopic quantification of projection effects in the SDSS redMaPPer galaxy cluster catalogue

## Summary
This paper empirically quantifies line-of-sight projection effects in the Sloan Digital Sky Survey (SDSS) Data Release 8 (DR8) redMaPPer galaxy cluster catalogue at low redshift ($0.08 \leq z \leq 0.12$). Because photometric redshift uncertainties ($\sigma_z \approx 0.006$ at $z \approx 0.1$, corresponding to a comoving line-of-sight distance of $\approx 24.5\text{ Mpc}$) prevent optical imaging alone from distinguishing virialized cluster members from foreground and background galaxies, the authors leverage statistically representative SDSS spectroscopy down to $L \geq 0.55\,L_*$ in the $i$-band across clusters with $\lambda \geq 5$.[^raw]

By modeling the distribution of member line-of-sight velocities relative to the Bright Central Galaxy (BCG), $\Delta z / (1+z) = (z_{\mathrm{mem}} - z_{\mathrm{BCG}}) / (1 + z_{\mathrm{BCG}})$, as a double-Gaussian mixture—one narrow component for true virialized cluster members and one broad component for projected galaxies—the authors measure the projected member fraction $f_{\mathrm{proj}}$ and construct a spectroscopically informed richness estimator $\lambda_{\mathrm{spec}}$.[^raw]

The authors find that projection effects are substantial at low richness and decrease steeply toward high richness, matching the overall amplitude of state-of-the-art projection models while exhibiting a steeper richness dependence. Correcting the observed velocity dispersion–richness relation for projection effects yields a slope consistent with an approximately linear relation between three-dimensional richness and three-dimensional halo mass, with implications for interpreting optical cluster cosmology tensions such as DES Y1 vs. *Planck*.[^raw]

## Key Claims & Measurements
- **Sample size:** Across six richness bins spanning $5 \leq \lambda \leq 140$ at $0.08 \leq z \leq 0.12$ ($L \geq 0.55\,L_*$), the analysis uses $2849$ clusters and $15556$ non-BCG candidate member galaxies with spectroscopic redshifts (after removing $15$ outliers out of $15571$ with $|\Delta z / (1+z)| > 0.1$).[^raw]
- **Double-Gaussian velocity model:** A two-component Gaussian mixture (with cluster mean $\mu_{\mathrm{cl}} = 0$ and richness-independent projected parameters $\mu_{\mathrm{proj}}, \sigma_{\mathrm{proj}}$) accurately describes the line-of-sight velocity distribution of candidate redMaPPer members.[^raw]
- **Amplitude of projection effects at low richness:** In the lowest richness bin ($5 \leq \lambda < 20$), projection effects account for $\sim 40$ per cent of candidate member galaxies and $\sim 16$ per cent of the weighted richness.[^raw]
- **Richness dependence:** The incidence of projection effects is a strong function of richness, with the contribution in the highest richness bin ($69.3 \leq \lambda \leq 140$) being several times smaller than for low-richness objects; this richness dependence is steeper than predictions from state-of-the-art projection models despite having a similar overall amplitude.[^raw]
- **Absence of luminosity dependence:** Splitting the spectroscopic member sample into $0.55 \leq L/L_* < 0.9$ and $L > 0.9\,L_*$ sub-samples reveals no clear galaxy luminosity dependence in the measured projection signal.[^raw]
- **Velocity dispersion–richness slope:** The slope of the observed velocity dispersion–$\lambda_{\mathrm{spec}}$ relation, corrected for projection effects, is $\alpha = 0.98 \pm 0.11$, which is significantly steeper than the DES Y1 value and implies an approximately linear relationship between true three-dimensional richness and three-dimensional halo mass.[^raw]
- **Cosmological implications:** Because field galaxies have $5$–$10\times$ lower mass-to-light ratios than cluster haloes, projection-induced weak-lensing boosts are modest ($\sim$ few per cent), meaning projection effects bias low-richness systems high in richness and low in mass at fixed richness; a richness–mass slope closer to unity would shift DES Y1 $\Omega_m$ constraints toward concordance cosmology.[^raw]

## Key Equations & Formalism
- **Normalized line-of-sight velocity offset relative to the BCG:**
  $$\frac{\Delta z}{1+z} = \frac{z_{\mathrm{mem}} - z_{\mathrm{BCG}}}{1 + z_{\mathrm{BCG}}}$$
  where $z_{\mathrm{mem}}$ is the member spectroscopic redshift and $z_{\mathrm{BCG}}$ is the BCG spectroscopic redshift (used instead of the cluster photometric redshift, whose $\sigma_z \approx 0.006$ corresponds to $\sim 1800\text{ km s}^{-1}$).[^raw]

- **Double-Gaussian velocity mixture likelihood:**
  $$p\!\left(\frac{\Delta z}{1+z}\right) = f_{\mathrm{cl}}\,\mathcal{N}\!\left(\frac{\Delta z}{1+z} \,\middle|\, \mu_{\mathrm{cl}}, \sigma_{\mathrm{cl}}\right) + f_{\mathrm{proj}}\,\mathcal{N}\!\left(\frac{\Delta z}{1+z} \,\middle|\, \mu_{\mathrm{proj}}, \sigma_{\mathrm{proj}}\right)$$
  where $f_{\mathrm{cl}}$ and $f_{\mathrm{proj}} \equiv 1 - f_{\mathrm{cl}}$ are the true cluster and projected member fractions, respectively, and $\mathcal{N}(x|\mu,\sigma)$ is a normal density.[^raw]

- **Spectroscopic membership probability:**
  $$p_{\mathrm{spec}} \equiv \frac{f_{\mathrm{cl},j}\,\mathcal{N}\!\left(\frac{\Delta z}{1+z} \,\middle|\, 0, \sigma_{\mathrm{cl},j}\right)}{p\!\left(\frac{\Delta z}{1+z}\right)}$$
  evaluated in richness bin $j$ for non-BCG candidate members, with $p_{\mathrm{spec}} \equiv 1$ for the BCG.[^raw]

- **Photometric redMaPPer richness ($\lambda_{\mathrm{obs}}$) vs. spectroscopic richness ($\lambda_{\mathrm{spec}}$):**
  $$\lambda_{\mathrm{obs}} \equiv \sum_{\mathrm{mem}} p_{\mathrm{mem}} = \sum_{\mathrm{mem}} p(\vec{x}|\lambda)\,p_{\mathrm{free}}\,\theta_r\,\theta_i$$
  $$\lambda_{\mathrm{spec}} \equiv \sum_{\mathrm{mem}} p_{\mathrm{spec}}\,p_{\mathrm{red}}\,p_{\mathrm{free}}\,\theta_r\,\theta_i$$
  where $p(\vec{x}|\lambda)$ is the matched-filter membership probability, $p_{\mathrm{free}}$ is the percolation probability that a galaxy does not belong to another cluster, $\theta_r$ and $\theta_i$ are smooth radial and $i$-band luminosity ($0.2\,L_*$) weight functions, and $p_{\mathrm{red}}(\chi_{\mathrm{s}}) = \frac{1}{2}\left[1 - \mathrm{erf}\left(\frac{\ln(\chi_{\mathrm{s}}/\chi_{\mathrm{ref}})}{\sqrt{2}\sigma}\right)\right]$ with $\ln\chi_{\mathrm{ref}} = 2.44 \pm 0.08$ and $\sigma = 0.28 \pm 0.11$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda_{\mathrm{obs}}$ | Photometric redMaPPer cluster richness | dimensionless |
| $\lambda_{\mathrm{spec}}$ | Spectroscopically informed cluster richness | dimensionless |
| $p_{\mathrm{mem}}$ | Photometric redMaPPer member probability | dimensionless |
| $p_{\mathrm{spec}}$ | Spectroscopic virialized-halo membership probability | dimensionless |
| $p_{\mathrm{red}}$ | Red-sequence color membership probability from $\chi_{\mathrm{s}}^2$ | dimensionless |
| $p_{\mathrm{free}}$ | Probability a galaxy does not belong to another cluster | dimensionless |
| $\theta_r, \theta_i$ | Smooth radial and $i$-band luminosity ($0.2\,L_*$) weight functions | dimensionless |
| $f_{\mathrm{cl}}$ | Fraction of candidate members within the virialized halo | dimensionless |
| $f_{\mathrm{proj}}$ | Fraction of candidate members viewed in projection ($1 - f_{\mathrm{cl}}$) | dimensionless |
| $\Delta z / (1+z)$ | Line-of-sight velocity offset relative to the BCG | dimensionless |
| $\sigma_{\mathrm{cl}}, \sigma_{\mathrm{proj}}$ | Velocity dispersion of cluster and projected Gaussian components | dimensionless in $\Delta z/(1+z)$ |
| $L_*$ | Characteristic galaxy luminosity in the SDSS $i$-band | $L_\odot$ |
| $\alpha$ | Slope of the velocity dispersion–richness relation | dimensionless |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 imaging ($10{,}500\text{ deg}^2$ after quality cuts) and spectroscopic redshifts ($>1.3$ million redshifts from Legacy, Special, SEGUE-1, and SEGUE-2, complete to $m_r = 17.77$).[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — SDSS DR8 cluster catalogue ($\sim 25{,}000$ clusters over $0.08 \leq z \leq 0.55$, restricted here to $0.08 \leq z \leq 0.12$ and $\lambda \geq 5$).[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — primary imaging and spectroscopic dataset (DR8).
- [redMaPPer cluster finder](../entities/redmapper.md) — optical cluster-finding algorithm and catalogue analyzed.
- [Dark Energy Survey (DES)](../entities/des.md) — optical survey whose cluster cosmology and projection models are compared.
- [DES Year 1](../entities/des-y1.md) — source of the $5.6\sigma$ $\sigma_8$–$\Omega_m$ tension with *Planck* and baseline richness–mass slope comparison.
- [Planck Collaboration / CMB](../entities/planck.md) — primary CMB cosmological constraints compared against DES Y1.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — upcoming survey expected to benefit from spectroscopic projection calibration.
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray follow-up observations noted for future mass–richness calibration of this sample.
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — future low-redshift spectroscopic survey to extend coverage to $L > 0.2\,L_*$.
- **HeCS-red** (`entities/hecs-red`, candidate) — archival spectroscopic survey of high-richness ($\lambda \geq 64$) redMaPPer clusters complete to $0.2\,L_*$ at $z = 0.12$.

## Concepts Covered
- [Projection Effects](../concepts/projection-effects.md) — central subject quantified via spectroscopic velocity distributions.
- [Optical Richness Estimator](../concepts/cluster-richness.md) — defines both $\lambda_{\mathrm{obs}}$ and the new low-scatter proxy $\lambda_{\mathrm{spec}}$.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — constrains the richness–mass slope via the projection-corrected velocity dispersion–richness relation.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — discusses implications of projection bias for $\Omega_m$ and $\sigma_8$ constraints.
- [Stacked Cluster Weak Lensing](../concepts/weak-lensing-deltasigma.md) — notes modest lensing boost ($\sim$ few per cent) from projected field galaxies relative to richness bias.
- [Percolation](../concepts/percolation.md) — incorporated via $p_{\mathrm{free}}$ in both $\lambda_{\mathrm{obs}}$ and $\lambda_{\mathrm{spec}}$.
- [Cluster Miscentering](../concepts/miscentering.md) — identified as a potential systematic when referencing velocities to the nominal BCG.
- [S8 Tension](../concepts/s8-tension.md) — discusses the $5.6\sigma$ DES Y1 vs. *Planck* tension in the $\sigma_8$–$\Omega_m$ plane.
- [Halo Mass Function](../concepts/halo-mass-function.md) — theoretical underpinning connecting cluster counts to cosmology.

## Limitations & Caveats
- Spectroscopic completeness restricts the analysis to bright galaxies ($L \geq 0.55\,L_*$ in the SDSS $i$-band) at low redshift ($0.08 \leq z \leq 0.12$), rather than the full redMaPPer luminosity threshold of $0.2\,L_*$.[^raw]
- Due to sparse spectroscopy per cluster, $f_{\mathrm{proj}}$ and $\sigma_{\mathrm{cl}}$ are constrained in six richness bins rather than cluster-by-cluster, leaving cluster-to-cluster variation and radial dependence unexplored.[^raw]
- The analysis assumes the most likely redMaPPer BCG is the true cluster center, which can introduce velocity-offset contamination in miscentered clusters (though most nominal BCGs remain cluster members).[^raw]
- The SDSS spectroscopic sample has a $\sim 0.9$ per cent redshift failure rate, and $15$ extreme velocity outliers ($|\Delta z / (1+z)| > 0.1$) were excluded from the fit.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Myles, J. (2021). "Spectroscopic quantification of projection effects in the SDSS redMaPPer galaxy cluster catalogue." 2021MNRAS.505...33M.
