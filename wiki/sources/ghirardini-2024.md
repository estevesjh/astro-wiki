---
type: Source
title: "The SRG/eROSITA all-sky survey: Cosmology constraints from cluster abundances in the western Galactic hemisphere"
description: "Presents cosmological constraints on LambdaCDM, neutrino masses, and dark energy from 5,259 X-ray-selected galaxy clusters in eRASS1 calibrated with DES, KiDS, and HSC weak lensing."
tags: ["cluster-cosmology", "x-ray-clusters", "weak-lensing", "author-selection"]
author_selection: true
aliases: ["2024A&A...689A.298G", "2402.08458"]
bibcode: "2024A&A...689A.298G"
arxiv: "2402.08458"
doi: "10.1051/0004-6361/202348852"
year: 2024
first_author: "Ghirardini, V."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T13:29:12Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024A&A...689A.298G"
sources:
  - id: "raw"
    resource: "../../raw/2024A&A...689A.298G"
    title: "The SRG/eROSITA all-sky survey: Cosmology constraints from cluster abundances in the western Galactic hemisphere"
    author: "human:ghirardini"
    last_modified: "2024-01-01T00:00:00Z"
---

# Ghirardini (2024): The SRG/eROSITA all-sky survey: Cosmology constraints from cluster abundances in the western Galactic hemisphere

## Summary

This work presents cosmological parameter constraints derived from galaxy cluster abundances in the first SRG/eROSITA All-Sky Survey (eRASS1) across the western Galactic hemisphere ($179.9442^\circ < l < 359.9442^\circ$).[^raw] From the primary eRASS1 catalog of 12,247 optically confirmed groups and clusters, the authors construct a high-purity ($\approx 94\%$) cosmology subsample of 5,259 clusters detected in the 0.2–2.3 keV band with extent likelihood $> 6$ and optically confirmed with eROMaPPer using DESI Legacy Survey DR10-South ($g$, $r$, $z$ bands) over a common footprint of $12,791~\mathrm{deg}^2$ and photometric redshift range $0.1 < z_\lambda < 0.8$.[^raw]

To calibrate the scaling relation between the observed X-ray count rate and total cluster mass $M_{500}$, the analysis uses weak gravitational lensing measurements for 2,588 clusters in a $4,968~\mathrm{deg}^2$ overlapping footprint with DES Y3, KiDS, and HSC Y3.[^raw] Selection effects are forward-modeled within a Bayesian likelihood framework using end-to-end eROSITA sky simulations, while residual $\sim 6\%$ contamination is modeled statistically with a mixture model and weak-lensing biases (miscentering, baryonic feedback, and correlated large-scale structure) are explicitly accounted for.[^raw]

The resulting flat $\Lambda$CDM constraints achieve a factor of 5 to 9 improvement over previous cluster abundance surveys and reach precision comparable to state-of-the-art cosmic microwave background (CMB) experiments, while finding no statistically significant preference for extensions beyond canonical $\Lambda$CDM.[^raw]

## Key Claims & Measurements

- **Cosmology sample size and purity:** 5,259 optically confirmed clusters over $12,791~\mathrm{deg}^2$ ($0.1 < z_\lambda < 0.8$) with $\sim 94\%$ purity (selected from 8,129 extended X-ray candidates in the Legacy Survey DR10-South overlap), representing the largest ICM-selected cluster sample used for cosmology.[^raw]
- **Weak-lensing mass calibration overlap:** 2,588 clusters across $4,968~\mathrm{deg}^2$ overlapping with DES Y3, KiDS, and HSC Y3.[^raw]
- **Flat $\Lambda$CDM constraints (eRASS1 alone):** $\Omega_{\mathrm{m}} = 0.29^{+0.01}_{-0.02}$, $\sigma_8 = 0.88 \pm 0.02$, and $S_8 = \sigma_8 (\Omega_{\mathrm{m}}/0.3)^{0.5} = 0.86 \pm 0.01$, consistent with Planck CMB measurements at comparable precision.[^raw]
- **Neutrino mass upper limits:** $\sum m_\nu < 0.43~\mathrm{eV}$ (95% confidence level) from eRASS1 cluster counts alone, tightening to $\sum m_\nu < 0.11~\mathrm{eV}$ when combined with Planck CMB 2020 chains (excluding the inverted mass hierarchy at the 93% level).[^raw]
- **Neutrino mass measurements with oscillation priors:** Combining eRASS1, Planck CMB, and ground-based neutrino oscillation experiments yields $\sum m_\nu = 0.09^{+0.04}_{-0.02}~\mathrm{eV}$ (normal hierarchy) or $\sum m_\nu = 0.12^{+0.03}_{-0.02}~\mathrm{eV}$ (inverted hierarchy).[^raw]
- **Dark energy equation of state:** Allowing $w$ to vary gives $w = -1.12 \pm 0.12$ (10% precision, consistent at $1\sigma$ with $w = -1$) from eRASS1 alone, tightening to $w = -1.06 \pm 0.03$ (3% precision) when combined with Planck CMB, BAO, and Pantheon+ SNe Ia.[^raw]
- **Joint $w + \sum m_\nu$ extension:** Leaving both parameters free yields $\sum m_\nu < 0.23~\mathrm{eV}$ and $w = -1.09 \pm 0.15$, with Bayesian model comparison showing no clear preference over canonical $\Lambda$CDM.[^raw]
- **Scaling-parameter sensitivities:** $S_8$ depends primarily on the normalization of the X-ray count-rate–mass scaling relation, whereas $\Omega_{\mathrm{m}}$ and $\sigma_8$ depend mainly on its mass slope and redshift evolution.[^raw]

## Key Equations & Formalism

- **Cluster lensing/structure-growth parameter $S_8$:**
  $$S_8 = \sigma_8 \left(\frac{\Omega_{\mathrm{m}}}{0.3}\right)^{0.5}$$
  where $\sigma_8$ is the linear matter fluctuation amplitude on $8~h^{-1}\,\mathrm{Mpc}$ scales and $\Omega_{\mathrm{m}}$ is the present-day total matter density parameter.[^raw]
- **Matter density parameter definition:**
  $$\Omega_{\mathrm{m}} = \frac{\rho_{\mathrm{m}}}{\rho_c}$$
  where $\rho_{\mathrm{m}}$ is the matter density and $\rho_c$ is the critical density of the Universe.[^raw]
- **Halo mass function and forward-modeled count rate:** The cosmology inference models the cluster abundance $dn/dM$ as a function of mass $M_{500}$ (enclosed within $R_{500}$, where the mean density is 500 times the critical density at the cluster redshift) and redshift, forward-modeling the X-ray count rate selection function and weak-lensing mass calibration in a Bayesian likelihood framework.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_{\mathrm{m}}$ | Present-day total matter density parameter ($\rho_{\mathrm{m}}/\rho_c$) | dimensionless |
| $\sigma_8$ | Linear matter density fluctuation amplitude on $8~h^{-1}\,\mathrm{Mpc}$ scales | dimensionless |
| $S_8$ | Structure growth parameter combination $\sigma_8 (\Omega_{\mathrm{m}}/0.3)^{0.5}$ | dimensionless |
| $w$ | Dark energy equation of state parameter | dimensionless |
| $\sum m_\nu$ | Sum of the three left-handed neutrino masses | `eV` |
| $M_{500}$ | Cluster mass within a sphere of radius $R_{500}$ | overdensity $500\rho_c(z)$ |
| $R_{500}$ | Overdensity radius with mean interior density $500\rho_c(z)$ | physical/comoving length |
| $dn/dM$ | Halo mass function | comoving number density per unit mass |
| $\hat{z}_\lambda$ | Cluster photometric redshift measured by eROMaPPer | dimensionless |
| $\hat{\lambda}$ | Observed optical richness measured by eROMaPPer | dimensionless |
| $g(z)$ | Linear growth suppression factor | dimensionless |

## Data, Mocks & Tools Used

- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — Soft X-ray (0.2–2.3 keV) all-sky survey providing the 5,259-cluster cosmology subsample in the western Galactic hemisphere.[^raw]
- **DESI Legacy Survey DR10-South** (`entities/desi-ls-dr10`, candidate) — $g$, $r$, $z$ optical photometry used for cluster confirmation, photometric redshifts, and richness measurements over $12,791~\mathrm{deg}^2$.[^raw]
- **eROMaPPer** (`entities/erompper`, candidate) — Red-sequence cluster finder used to optically confirm X-ray candidates and measure $\hat{z}_\lambda$ and $\hat{\lambda}$.[^raw]
- [DES Year 3](../entities/des-y3.md), [KiDS](../entities/kids.md), and [HSC Y3](../entities/hsc-y3.md) — Weak-lensing shear datasets across $4,968~\mathrm{deg}^2$ (2,588 clusters) used to calibrate the X-ray count-rate–mass scaling relation.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — External CMB chains combined with eRASS1 to tighten $\sum m_\nu$ and $w$ constraints.[^raw]
- [Core Cosmology Library (CCL)](../entities/ccl.md), [CAMB](../entities/camb.md), **UltraNest** (`entities/ultranest`, candidate), [eSASS](../entities/esass.md), [GetDist](../entities/getdist.md), **GPy**, **climin**, **Astropy**, **NumPy**, **SciPy**, **Matplotlib** — Analysis, cosmology calculation, nested sampling, and data-processing software packages used in the pipeline.[^raw]

## Entities Mentioned

- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — Primary X-ray survey providing the cluster sample and count-rate observable.
- [Dark Energy Survey (DES)](../entities/des.md) — Weak-lensing survey collaboration contributing to mass calibration.
- [DES Year 3](../entities/des-y3.md) — DES Y3 weak-lensing shape catalog used in the $4,968~\mathrm{deg}^2$ calibration overlap.
- **eROMaPPer** (`entities/erompper`, candidate) — Optical confirmation, richness, and photometric redshift algorithm.
- [Planck Collaboration / CMB](../entities/planck.md) — Primary CMB reference and joint-fit dataset.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Earlier SZ cluster survey benchmarked for $\sum m_\nu$ and $w$ precision.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future wide-field optical survey discussed in the outlook.
- [Core Cosmology Library (CCL)](../entities/ccl.md) — Cosmological calculation library (`pyCCL`) used in the analysis.

## Concepts Covered

- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Core methodology constraining $\Omega_{\mathrm{m}}$, $\sigma_8$, $S_8$, $w$, and $\sum m_\nu$ from eRASS1 abundances.
- [Halo mass function](../concepts/halo-mass-function.md) — $dn/dM$ theoretical prediction linking cosmological parameters to cluster number density.
- [Mass-observable / richness-mass scaling relation](../concepts/mass-richness-relation.md) — Calibration of the X-ray count-rate–mass relation (and optical richness $\hat{\lambda}$ confirmation).
- [Stacked cluster weak lensing excess surface mass density](../concepts/weak-lensing-deltasigma.md) — Weak gravitational lensing tangential shear signal used for bias-free mass calibration without hydrostatic equilibrium assumptions.
- [Optical richness estimator](../concepts/cluster-richness.md) — Photometric richness $\hat{\lambda}$ measured by eROMaPPer during optical confirmation.
- [Optical cluster selection bias](../concepts/optical-selection-bias.md) — Eddington, Malmquist, and optical-confirmation selection effects modeled in the forward likelihood.
- [Line-of-sight projection effects](../concepts/projection-effects.md) — Correlated large-scale structure along the line of sight accounted for in weak-lensing mass calibration (contrasted with X-ray count rates, which are less affected by projection).
- [Cluster miscentering](../concepts/miscentering.md) — Weak-lensing offset systematic accounted for in the mass calibration model.
- [$S_8$ / $\sigma_8$ cosmological tension](../concepts/s8-tension.md) — Context for comparing eRASS1 $S_8 = 0.86 \pm 0.01$ with early-time Planck CMB and late-time cosmic shear probes.

## Limitations & Caveats

- **Residual sample contamination:** Even after the conservative extent likelihood cut ($\text{extent likelihood} > 6$) and optical confirmation, $\sim 6\%$ residual contamination remains in the cosmology subsample and must be accounted for statistically via a mixture model.[^raw]
- **Selection function modeling:** X-ray selection suffers from Eddington and Malmquist biases, and optical confirmation introduces additional selection effects that must be accurately captured by end-to-end sky simulations.[^raw]
- **Weak-lensing mass calibration systematics:** Although WL avoids hydrostatic equilibrium bias, it remains sensitive to correlated large-scale structure along the line of sight, halo triaxiality, assumed dark matter density profiles, baryonic feedback, and cluster miscentering, requiring simulation-based bias calibration.[^raw]
- **Dependence on scaling-relation parameters:** Cosmological constraints on $S_8$ depend on the scaling-relation normalization, while $\Omega_{\mathrm{m}}$ and $\sigma_8$ rely on the mass slope and redshift evolution.[^raw]
- **Homogeneity restriction:** Restricting optical confirmation to DESI Legacy Survey DR10-South ($\mathrm{Dec.} \lesssim 32.5^\circ$) is required to maintain homogeneous photometric redshift and richness systematics.[^raw]

## Key Figures

- `fig1.pdf` — Sky distribution in equatorial coordinates of the 5,259 confirmed clusters in the eRASS1 cosmology subsample ($0.1 < z < 0.8$), color-coded by redshift with marker size proportional to X-ray count rate, overlaid on the 0.2–2.3 keV eRASS1 exposure map and the $4,968~\mathrm{deg}^2$ DES (blue), KiDS (red), and HSC Y3 (green) weak-lensing footprints.[^raw]
- `fig2.pdf` — Extracted figure file in raw directory (caption not present in provided text excerpt).
- `fig3.pdf` — Extracted figure file in raw directory (caption not present in provided text excerpt).
- `fig4.pdf` — Extracted figure file in raw directory (caption not present in provided text excerpt).
- `fig5.pdf` — Extracted figure file in raw directory (caption not present in provided text excerpt).
- `fig6a.pdf` — Extracted figure file in raw directory (caption not present in provided text excerpt).
- `fig6b.pdf` — Extracted figure file in raw directory (caption not present in provided text excerpt).
- `fig6c.pdf` — Extracted figure file in raw directory (caption not present in provided text excerpt).
- `fig7a.pdf` — Extracted figure file in raw directory (caption not present in provided text excerpt).
- `fig7b.pdf` — Extracted figure file in raw directory (caption not present in provided text excerpt).
- `fig10.pdf` — Extracted figure file in raw directory (caption not present in provided text excerpt).
- `fig11.pdf` — Extracted figure file in raw directory (caption not present in provided text excerpt).
- `fig12.pdf` — Extracted figure file in raw directory (caption not present in provided text excerpt).
- `fig13.pdf` — Extracted figure file in raw directory (caption not present in provided text excerpt).
- `fig14.pdf` — Extracted figure file in raw directory (caption not present in provided text excerpt).

[^raw]: Ghirardini, V. (2024). "The SRG/eROSITA all-sky survey: Cosmology constraints from cluster abundances in the western Galactic hemisphere." 2024A&A...689A.298G.
