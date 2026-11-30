---
type: Source
title: "The intrinsic alignment of red galaxies in DES Y1 redMaPPer galaxy clusters"
description: "Measurement and NFW-based tidal modeling of intracluster intrinsic alignments of red-sequence central and satellite galaxies in DES Y1 redMaPPer clusters."
tags: ["weak-lensing", "intrinsic-alignments", "galaxy-clusters"]
aliases: ["2023MNRAS.526..323Z", "2302.12325"]
bibcode: "2023MNRAS.526..323Z"
arxiv: "2302.12325"
doi: "10.48550/arXiv.2302.12325"
year: 2023
first_author: "Zhou, C."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:13:38Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023MNRAS.526..323Z"
sources:
  - id: "raw"
    resource: "../../raw/2023MNRAS.526..323Z"
    title: "The intrinsic alignment of red galaxies in DES Y1 redMaPPer galaxy clusters"
    author: "human:zhou"
    last_modified: "2023-01-01T00:00:00Z"
---

# Zhou (2023): The intrinsic alignment of red galaxies in DES Y1 redMaPPer galaxy clusters

## Summary
This paper measures the intracluster [Intrinsic Alignments](../concepts/intrinsic-alignments.md) of red-sequence galaxies within [DES Year 1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) galaxy clusters over $z \in [0.1, 0.7]$ (extending nearly to $z=1$ in the full sample). Using the Y1A1 GOLD photometric catalog alongside the [metacalibration](../entities/metacalibration.md) and **im3shape** (`entities/im3shape`, candidate) shape catalogs, the author probes three alignment regimes: (1) alignment of the central galaxy with the host cluster dark matter halo orientation (traced by the satellite distribution via second moments and a quadrant grid method, as well as weak lensing convergence); (2) alignment of satellite galaxy position angles with the central galaxy; and (3) the mean radial shear alignment $\gamma_T$ of satellite galaxies relative to the cluster center.[^raw]

The study detects a significant non-zero radial alignment of cluster satellites at small radii ($< 0.2 R_\lambda$ or $< 0.25\,\mathrm{Mpc}/h$) at $\sim 6\sigma$ after correcting for a systematic bias in satellite ellipticities attributed to central galaxy flux and [Intracluster Light](../concepts/intracluster-light.md). Fitting a simple tidal intrinsic alignment model based on an [NFW Profile](../concepts/nfw-profile.md) halo mass distribution yields $A_{\mathrm{IA}} = 0.15 \pm 0.04$ ($p = 0.02$) when excluding the outer cluster edge. Central galaxies also exhibit significantly stronger alignment with the cluster halo at lower redshifts and at higher richness and central galaxy absolute magnitude, supporting a picture in which alignments build up over time as clusters evolve rather than being purely imprinted at formation.[^raw]

## Key Claims & Measurements
- **Cluster and shape samples:** The DES Y1 [redMaPPer](../entities/redmapper.md) sample ($\lambda > 20$) contains $16,966$ clusters ($7,066$ in the volume-limited catalog) with an effective number of $452,280$ ($248,670$ volume-limited) members. [metacalibration](../entities/metacalibration.md) matches $262,867$ members ($66\%$ of [redMaPPer](../entities/redmapper.md) members) with a residual multiplicative shear bias $m = 0.012 \pm 0.013$, while **im3shape** (`entities/im3shape`, candidate) provides secure shapes for $39\%$ of members.[^raw]
- **Photometric redshift precision:** Across the analyzed redshift range, [redMaPPer](../entities/redmapper.md) cluster redshifts are unbiased at $|\Delta z| \leq 0.003$ with median scatter $\sigma_z/(1+z) \approx 0.006$, while red-sequence cluster members have $\sigma_z/(1+z) \approx 0.035$.[^raw]
- **Galaxy morphology breakdown:** In **im3shape** (`entities/im3shape`, candidate) model fits, $\sim 80\%$ of central galaxies are better fit by a de Vaucouleurs (bulge) profile, whereas $\sim 60\%$ of satellite galaxies are better fit by an exponential (disk) profile.[^raw]
- **Satellite radial alignment ($\gamma_T$):** Below $0.2 R_\lambda$ (or $0.25\,\mathrm{Mpc}/h$), the mean radial shear of cluster satellites is non-zero with a signal-to-noise of $\sim 6$ after correcting for intracluster light and central galaxy flux systematics. Across the full cluster radial range, $\gamma_T$ is consistent with zero due to a cancellation between inner radial alignment and outer tangential alignment.[^raw]
- **Intrinsic alignment amplitude:** Fitting a tidal IA model derived from [NFW Profile](../concepts/nfw-profile.md) constraints (excluding data near the cluster edge) gives $A_{\mathrm{IA}} = 0.15 \pm 0.04$ ($p = 0.02$).[^raw]
- **Central galaxy–halo alignment trends:** Central galaxy alignment ($\Delta \eta$, $\theta_{\mathrm{cen}}$) strengthens significantly with increasing cluster richness $\lambda$, brighter central galaxy absolute magnitude (mass proxies), and decreasing redshift, while satellite position-angle alignment ($\phi_{\mathrm{sat}}$) shows no significant trend in the full population.[^raw]

## Key Equations & Formalism
- **Perturbative intrinsic shear expansion** (up to second order in the linear density field $\delta$):
  $$\gamma^I(\bm{x}) = C_1 s_{ij}+C_2\left(s_{ik}s_{kj}-\frac{1}{3}\delta_{ij}s^2\right)+C_{1\delta}(\delta s_{ij})+C_t t_{ij}+\cdots$$
  where $C_i$ are alignment bias parameters, $s_{ij}$ is the normalized tidal tensor, $t_{ij}$ is the velocity-shear tensor, and $\delta_{ij}$ is the Kronecker delta.[^raw]
- **Cluster radius scaling in redMaPPer:**
  $$R_\lambda = 1.0\,h^{-1}\mathrm{Mpc}\,(\lambda/100)^{0.2}$$
  where $\lambda$ is the cluster optical richness.[^raw]
- **Reduced second moments of satellite positions** (using satellites with $p_{\mathrm{mem}} \geq 0.2$):
  $$M_{xx} \equiv \frac{\sum_i p_{i,\mathrm{mem}} \frac{x_i^2}{r_i^2}}{\sum_i p_{i,\mathrm{mem}}}, \quad M_{xy} \equiv \frac{\sum_i p_{i,\mathrm{mem}} \frac{x_i y_i}{r_i^2}}{\sum_i p_{i,\mathrm{mem}}}, \quad M_{yy} \equiv \frac{\sum_i p_{i,\mathrm{mem}} \frac{y_i^2}{r_i^2}}{\sum_i p_{i,\mathrm{mem}}}$$
  where $x_i, y_i$ are RA/Dec offsets from the central galaxy and $r_i$ is the Cartesian separation.[^raw]
- **Cluster Stokes parameters** from second moments:
  $$(Q, U) = \frac{1-b^2/a^2}{1+b^2/a^2} (\cos 2\beta, \sin 2\beta) = (M_{xx} - M_{yy}, 2M_{xy})$$
  where $b/a$ is the cluster minor-to-major axis ratio and $\beta$ is the cluster position angle.[^raw]
- **Quadrant grid count-difference model** for elliptical satellite distributions:
  $$m(\theta) = \frac{N}{2\pi}\left[ \arctan\left(\frac{\tan(\beta - \theta)}{r}\right) + 2 \arctan\left(\frac{\cot(\beta - \theta)}{r}\right) \right]$$
  where $N$ is the effective number of satellites, $\theta$ is the grid rotation angle relative to the central galaxy position angle, and $r = b/a$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Cluster optical richness | dimensionless |
| $R_\lambda$ | Cluster richness-scaled radius | $h^{-1}\,\mathrm{Mpc}$ |
| $A_{\mathrm{IA}}$ | Intrinsic alignment amplitude | dimensionless |
| $\gamma_T$ | Mean tangential (radial) shear profile | dimensionless |
| $\gamma^I$ | Intrinsic galaxy shear field | dimensionless |
| $p_{\mathrm{mem}}$ | redMaPPer cluster membership probability | dimensionless |
| $\Delta \eta$ | Position angle difference between central galaxy and cluster halo | $\mathrm{deg}$, $[0^\circ, 90^\circ]$ |
| $\theta_{\mathrm{cen}}$ | Angle between central–satellite vector and central PA | $\mathrm{deg}$, $[0^\circ, 90^\circ]$ |
| $\phi_{\mathrm{sat}}$ | Angle between central–satellite vector and satellite PA | $\mathrm{deg}$, $[0^\circ, 90^\circ]$ |
| $m$ | Residual multiplicative shear bias | dimensionless |
| $\boldsymbol{R}_{11}, \boldsymbol{R}_{22}$ | Diagonal shear response elements in metacalibration | dimensionless |
| $b/a$ | Cluster minor-to-major axis ratio (also $r$ in quadrant grid) | dimensionless |

## Data, Mocks & Tools Used
- [DES Year 1](../entities/des-y1.md) — Y1A1 GOLD photometric catalog ($\sim 1800\,\mathrm{deg}^2$, $\sim 137$ million objects) providing multi-band $g,r,i,z,Y$ photometry.[^raw]
- [redMaPPer](../entities/redmapper.md) — Cluster and red-sequence member catalogs ($\lambda > 20$), including the full ($16,966$ clusters) and volume-limited ($7,066$ clusters) samples.[^raw]
- [metacalibration](../entities/metacalibration.md) — Fiducial DES Y1 shape catalog ($35$ million objects, $262,867$ matched to cluster members).[^raw]
- **im3shape** (`entities/im3shape`, candidate) — Secondary DES Y1 shape catalog ($39\%$ match rate to cluster members) providing bulge/disk model fits.[^raw]
- [DECam](../entities/decam.md) — Camera on the Blanco 4m telescope used for DES observations.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Host survey for Y1 data and future full-survey forecasts.
- [DES Year 1](../entities/des-y1.md) — Primary observational dataset analyzed.
- [DECam](../entities/decam.md) — Imaging instrument on the Blanco 4m telescope.
- [redMaPPer](../entities/redmapper.md) — Cluster-finding algorithm used in DES Y1 and prior SDSS studies.
- [metacalibration](../entities/metacalibration.md) — Fiducial self-calibrating weak lensing shape measurement method.
- **im3shape** (`entities/im3shape`, candidate) — Simulation-calibrated shape measurement catalog used for comparison.
- [SDSS](../entities/sdss.md) — Survey used in earlier redMaPPer intracluster alignment studies.
- [CFHTLenS](../entities/cfhtlens.md) — Deeper survey used to benchmark Y1A1 GOLD completeness ($>99\%$ for $m < 21.5$).
- [KiDS](../entities/kids.md) — Stage III weak lensing survey mentioned for context.
- [HSC](../entities/hsc.md) — Stage III weak lensing survey mentioned for context.
- [Euclid](../entities/euclid.md) — Future Stage IV survey expected to improve small-scale IA constraints.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future Stage IV survey expected to improve small-scale IA constraints.
- [Roman Space Telescope](../entities/roman.md) — Future Stage IV space mission mentioned for future IA studies.

## Concepts Covered
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Primary physical phenomenon measured in the 1-halo cluster regime ($A_{\mathrm{IA}}$, $\gamma_T$, $\Delta\eta$, $\theta_{\mathrm{cen}}$, $\phi_{\mathrm{sat}}$).
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Context in which intracluster IA contaminates cluster weak lensing mass inference.
- [Cluster Richness](../concepts/cluster-richness.md) — $\lambda$ selection ($\lambda > 20$) and richness-binned central alignment trends.
- [Halo Model](../concepts/halo-model.md) — 1-halo intrinsic alignment regime where perturbative linear/NLA models break down.
- [NFW Profile](../concepts/nfw-profile.md) — Halo mass profile used to construct the tidal IA model fit to $\gamma_T$.
- [Intracluster Light](../concepts/intracluster-light.md) — Central galaxy flux and diffuse light identified as a major systematic in satellite ellipticity measurements.
- [Miscentering](../concepts/miscentering.md) — [redMaPPer](../entities/redmapper.md) miscentering ($\gtrsim 75\%$ well-centered) noted as a subdominant suppressor of small-scale IA signal.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Cluster ($\sigma_z/(1+z) \approx 0.006$) and member ($\sigma_z/(1+z) \approx 0.035$) photo-$z$ performance and background contamination.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak lensing probe affected by 1-halo IA modeling uncertainties.

## Limitations & Caveats
- **Unmodeled redMaPPer selection in metacalibration:** Matching the [metacalibration](../entities/metacalibration.md) shape catalog to [redMaPPer](../entities/redmapper.md) members introduces an additional selection that is not incorporated into the [metacalibration](../entities/metacalibration.md) selection-bias response correction (assumed negligible at current precision).[^raw]
- **Full vs. volume-limited selection bias:** The full cluster catalog suffers from systematic selection bias in the probed cluster population around $z \gtrsim 0.7$ compared to the volume-limited sample.[^raw]
- **Limber approximation in the 1-halo regime:** Applying the Limber projection within a single cluster halo breaks down when the effective projection length varies with radial separation and is comparable to the cluster radius.[^raw]
- **Membership-weight and background-lensing effects:** Weighting by $p_{\mathrm{mem}}$ alters the effective line-of-sight weighting, and any background galaxies misidentified as members contribute unmodeled gravitational lensing shear rather than IA.[^raw]
- **Simple tidal ansatz, virialization, and miscentering:** A fixed linear tidal response to the nonlinear field may miss scale-dependent IA physics, radial variations in the virialized fraction, and small-scale suppression from [Miscentering](../concepts/miscentering.md) (though $\gtrsim 75\%$ of clusters are well-centered).[^raw]

## Key Figures
- `central_angle.pdf` — Schematic defining $\Delta\eta$ (position angle difference between central galaxy and cluster halo) and $\theta_{\mathrm{cen}}$ (alignment angle of central–satellite line relative to central PA).[^raw]
- `satellite_angle.pdf` — Schematic defining $\phi_{\mathrm{sat}}$ (alignment angle of central–satellite line relative to satellite PA).[^raw]
- `z_hist.pdf` — Redshift distribution of the [DES Year 1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) cluster members used in this work.[^raw]
- `ellipse.pdf`, `ia_rel.pdf`, `jk_cov.pdf`, `lam_binned.pdf`, `massmap3.pdf`, `model_fit_3lin.pdf`, `padif_2mom_stacked_diff.pdf`, `padif_2mom_stacked_vlim_diff.pdf`, `padif_methods_splitcatalogs_vlim.pdf`, `systematic.pdf`, `theta_cen_vlim.pdf`, `z_binned.pdf` — Additional extracted figure files from the manuscript (captions not included in the provided text excerpt).[^raw]

[^raw]: Zhou, C. (2023). "The intrinsic alignment of red galaxies in DES Y1 redMaPPer galaxy clusters." 2023MNRAS.526..323Z.
