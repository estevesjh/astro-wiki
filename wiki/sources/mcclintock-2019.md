---
type: Source
title: "Dark Energy Survey Year 1 results: weak lensing mass calibration of redMaPPer galaxy clusters"
description: "Stacked weak gravitational lensing mass calibration of DES Year 1 redMaPPer galaxy clusters across richness and redshift, constraining the mass-richness normalization to 5.0 per cent total precision."
tags: ["cluster-cosmology", "weak-lensing", "mass-calibration", "author-selection"]
author_selection: true
aliases: ["McClintock2019", "2019MNRAS.482.1352M", "1805.00039"]
bibcode: "2019MNRAS.482.1352M"
arxiv: "1805.00039"
doi: "10.1093/mnras/sty2711"
year: 2019
first_author: "McClintock, T."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T13:27:21Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019MNRAS.482.1352M"
sources:
  - id: "raw"
    resource: "../../raw/2019MNRAS.482.1352M"
    title: "Dark Energy Survey Year 1 results: weak lensing mass calibration of redMaPPer galaxy clusters"
    author: "human:mcclintock"
    last_modified: "2019-01-01T00:00:00Z"
---

# McClintock (2019): Dark Energy Survey Year 1 results: weak lensing mass calibration of redMaPPer galaxy clusters

## Summary
This paper presents the stacked weak gravitational lensing mass calibration of galaxy clusters identified by the redMaPPer algorithm (v6.4.17) in the Dark Energy Survey Year 1 (DES Y1) photometric data across roughly $1,500\,\mathrm{deg}^2$ (split between the SPT and S82 regions).[^raw] Using the locally volume-limited redMaPPer catalog (more than 6,500 clusters with $\lambda \ge 20$ out of over 76,000 down to $\lambda > 5$) and the METACALIBRATION shear catalog (effective source density $6.28\,\mathrm{arcmin}^{-2}$), the authors measure stacked excess surface mass density profiles $\Delta\Sigma(R)$ in $4 \times 3$ bins of richness ($\lambda \ge 20$) and redshift ($0.2 \le z \le 0.65$) out to $30\,h^{-1}\mathrm{Mpc}$ (in physical coordinates with assumed flat $\Lambda$CDM $\Omega_m = 0.3$, $H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$).[^raw]

The lensing profiles are modeled with a semi-analytic covariance matrix and a halo model combining a truncated Navarro-Frenk-White (NFW) 1-halo term, a linear-power-spectrum 2-halo term with Tinker et al. (2010) halo bias, and a Gamma-distributed cluster miscentering kernel calibrated against X-ray centers.[^raw] The full analysis was conducted blindly, incorporating corrections and systematic error budgets for shear calibration, source photometric redshift uncertainties, cluster member dilution (boost factors), cluster miscentering, model calibration, halo triaxiality, and line-of-sight projections.[^raw]

By fitting the mean cluster mass $M_{200\mathrm{m}}$ as a power-law function of richness and redshift, the study achieves a $5.0$ per cent total uncertainty on the mass-richness normalization ($2.4$ per cent statistical and $4.3$ per cent systematic), representing an improvement over the DES Science Verification (SV) calibration ($6.1$ per cent systematic and $9.4$ per cent statistical, $11.2$ per cent total).[^raw] This calibration provides the absolute mass anchor for DES Y1 cluster abundance cosmology.[^raw]

## Key Claims & Measurements
- **Mass-richness normalization ($M_0$):** At pivot richness $\lambda_0 = 40$ and pivot redshift $z_0 = 0.35$, the mean cluster mass is $M_0 = [3.081 \pm 0.075\,(\mathrm{stat}) \pm 0.133\,(\mathrm{sys})] \times 10^{14}\,\mathrm{M}_\odot$ (5.0 per cent total precision; 2.4 per cent statistical, 4.3 per cent systematic).[^raw]
- **Richness scaling index ($F_\lambda$):** $F_\lambda = 1.356 \pm 0.051\,(\mathrm{stat}) \pm 0.008\,(\mathrm{sys})$.[^raw]
- **Redshift evolution index ($G_z$):** $G_z = -0.30 \pm 0.30\,(\mathrm{stat}) \pm 0.06\,(\mathrm{sys})$, consistent with no redshift evolution.[^raw]
- **Cluster sample size:** The volume-limited DES Y1 redMaPPer catalog contains $> 76,000$ clusters down to $\lambda > 5$ and $> 6,500$ clusters with $\lambda \ge 20$; clusters are grouped into 21 richness-redshift subsets overall, with $4 \times 3$ bins ($\lambda \ge 20$, $0.2 \le z \le 0.65$) used for the scaling-relation fit.[^raw]
- **Photometric redshift performance:** Across 333 clusters with spectroscopic central galaxies, the median scatter is $\sigma_z / (1+z) \approx 0.006$, with an upper limit on photometric redshift bias of $0.003$.[^raw]
- **Miscentering fraction:** While redMaPPer centering probabilities suggest $\approx 80$ per cent centered clusters, X-ray center comparisons indicate $\approx 70$ per cent are correctly centered.[^raw]
- **Systematic error budget on $M_0$:** Total systematic uncertainty is $4.3$ per cent, broken down into photometric redshifts ($2.6$ per cent), cluster triaxiality ($2.0$ per cent), line-of-sight projections ($2.0$ per cent), shear measurement ($1.7$ per cent), membership dilution plus miscentering ($0.78$ per cent), and modeling systematics ($0.73$ per cent).[^raw]

## Key Equations & Formalism
- **Mean mass-richness-redshift scaling relation:**
  $$\langle M_{200\mathrm{m}} \mid \lambda, z \rangle = M_0 \left(\frac{\lambda}{40}\right)^{F_\lambda} \left(\frac{1+z}{1.35}\right)^{G_z}$$
  where $M_{200\mathrm{m}}$ is the mass enclosed within a sphere of mean density $200\bar{\rho}_m(z)$, $\lambda$ is optical richness, $z$ is cluster redshift, $M_0$ is the normalization at $\lambda_0 = 40$ and $z_0 = 0.35$, $F_\lambda$ is the richness slope, and $G_z$ is the redshift evolution index.[^raw]

- **METACALIBRATION response-corrected mean shear:**
  $$\langle \boldsymbol{\gamma} \rangle \approx \langle \mathsf{R} \rangle^{-1} \langle \mathsf{R} \cdot \boldsymbol{\gamma}_{\mathrm{true}} \rangle \approx \langle \mathsf{R} \rangle^{-1} \langle \mathbf{e} \rangle$$
  where $\mathbf{e}$ is the measured galaxy ellipticity and $\mathsf{R} \approx \mathsf{R}_\gamma + \mathsf{R}_{\mathrm{sel}}$ is the $2 \times 2$ joint shear and selection response matrix, rotated into the tangential frame around each cluster.[^raw]

- **Weak lensing excess surface mass density estimator:**
  $$\Delta\Sigma(R) = \bar{\Sigma}(<R) - \Sigma(R) = \Sigma_{\mathrm{crit}}\,\gamma_t(R), \qquad \widehat{\Delta\Sigma}(R) = \frac{\sum_i w_i e_{t,i}}{\sum_i w_i \langle \Sigma_{\mathrm{crit}}^{-1} \rangle_i} \frac{1}{1+m}$$
  where $\gamma_t(R)$ is the azimuthally averaged tangential shear, $\langle \Sigma_{\mathrm{crit}}^{-1} \rangle$ is the effective inverse critical surface mass density integrated over source $P(z_s)$, $w_i$ are shear weights, and $m$ is the multiplicative shear bias.[^raw]

- **Centered + miscentered + 2-halo surface mass density model:**
  $$\Sigma_{\mathrm{total}}(R \mid M) = (1 - f_{\mathrm{mis}})\,\Sigma_{1h}(R \mid M) + f_{\mathrm{mis}}\,\Sigma_{\mathrm{mis}}(R \mid M) + \Sigma_{2h}(R \mid M)$$
  where $f_{\mathrm{mis}}$ is the miscentered fraction, $\Sigma_{1h}$ is the truncated NFW 1-halo profile, $\Sigma_{\mathrm{mis}}$ is the 1-halo profile convolved with the Gamma miscentering offset distribution $P(R_{\mathrm{mis}}) = (R_{\mathrm{mis}}/\tau_{\mathrm{mis}}^2)\exp(-R_{\mathrm{mis}}/\tau_{\mathrm{mis}})$, and $\Sigma_{2h}$ is the 2-halo large-scale structure term.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Cluster optical richness | dimensionless |
| $M_{200\mathrm{m}}$ | Spherical overdensity mass within $200\bar{\rho}_m(z)$ | $\mathrm{M}_\odot$ ($H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) |
| $M_0$ | Mass-richness relation normalization at $\lambda_0=40, z_0=0.35$ | $10^{14}\,\mathrm{M}_\odot$ |
| $F_\lambda$ | Power-law richness slope of $\langle M_{200\mathrm{m}} \mid \lambda, z \rangle$ | dimensionless |
| $G_z$ | Power-law redshift evolution index of $\langle M_{200\mathrm{m}} \mid \lambda, z \rangle$ | dimensionless |
| $\Delta\Sigma(R)$ | Excess surface mass density profile | $\mathrm{M}_\odot\,\mathrm{pc}^{-2}$ (physical coordinates) |
| $\Sigma_{\mathrm{crit}}$ | Critical surface mass density | $\mathrm{M}_\odot\,\mathrm{pc}^{-2}$ |
| $\gamma_t(R)$ | Azimuthally averaged tangential shear | dimensionless |
| $e_{\mathrm{T}}$ | Tangential ellipticity component | dimensionless |
| $\mathsf{R}_\gamma, \mathsf{R}_{\mathrm{sel}}$ | METACALIBRATION shear and selection response matrices | dimensionless |
| $R_\lambda$ | redMaPPer cluster aperture radius, $1.0(\lambda/100)^{0.2}$ | $h^{-1}\,\mathrm{Mpc}$ |
| $f_{\mathrm{mis}}, \tau_{\mathrm{mis}}$ | Miscentered cluster fraction and Gamma offset scale | dimensionless; $h^{-1}\,\mathrm{Mpc}$ |
| $B(R)$ | Boost factor correcting for cluster member dilution | dimensionless |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 1](../entities/des-y1.md) — Source of the Y1A1 Gold photometric catalog (MOF `CM` photometry across $g,r,i,z$), the volume-limited cluster catalog, and the METACALIBRATION weak lensing shear catalog over $\sim 1,500\,\mathrm{deg}^2$.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Algorithm v6.4.17 used to construct the locally volume-limited cluster catalog.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Footprint overlap defining the $1,321\,\mathrm{deg}^2$ DES Y1 "SPT" field.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Stripe-82 deep field overlap defining the $116\,\mathrm{deg}^2$ DES Y1 "S82" field.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — 5,000 $\mathrm{deg}^2$ southern-sky photometric survey on the Blanco 4m telescope / DECam.[^raw]
- [DES Year 1](../entities/des-y1.md) — Primary observational dataset analyzed in this work.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical red-sequence cluster finder (v6.4.17) providing cluster positions, richness $\lambda$, and photometric redshifts $z_\lambda$.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Survey whose footprint overlaps the main DES Y1 SPT region.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Survey whose Stripe-82 region overlaps the DES Y1 S82 field.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Referenced in context of prior cluster cosmology mass-calibration constraints.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming Stage-IV survey for which this systematic error reduction sets a path forward.[^raw]

## Concepts Covered
- [Weak lensing excess surface mass density (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — Primary stacked observable $\Delta\Sigma(R)$ measured out to $30\,h^{-1}\mathrm{Mpc}$ to infer mean cluster masses.[^raw]
- [Mass-richness scaling relation](../concepts/mass-richness-relation.md) — Main calibrated relation $\langle M_{200\mathrm{m}} \mid \lambda, z \rangle$ parameterized by $M_0$, $F_\lambda$, and $G_z$.[^raw]
- [Cluster richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ defined by redMaPPer within $R_\lambda = 1.0(\lambda/100)^{0.2}\,h^{-1}\mathrm{Mpc}$.[^raw]
- [Cluster miscentering](../concepts/miscentering.md) — Modeled via a fraction $f_{\mathrm{mis}}$ of clusters offset by a Gamma-distributed $R_{\mathrm{mis}}$ calibrated against X-ray centers.[^raw]
- [Halo model](../concepts/halo-model.md) — Decomposition into truncated NFW 1-halo, miscentered 1-halo, and linear-theory 2-halo terms.[^raw]
- [Line-of-sight projection effects](../concepts/projection-effects.md) — Included as a $2.0$ per cent systematic uncertainty on the mass-richness amplitude.[^raw]
- [Cluster cosmology](../concepts/cluster-cosmology.md) — Downstream cosmological application motivated by the 5.0 per cent mass calibration.[^raw]

## Limitations & Caveats
- **Systematics-dominated error budget:** The $5.0$ per cent uncertainty on $M_0$ is dominated by systematics ($4.3$ per cent vs. $2.4$ per cent statistical), led by source photometric redshift uncertainty ($2.6$ per cent), halo triaxiality ($2.0$ per cent), and line-of-sight projections ($2.0$ per cent).[^raw]
- **Isotropic 2-halo / unmodeled selection bias:** The halo model assumes an isotropic 2-halo term without an explicit anisotropic optical selection bias kernel, treating triaxiality and projections as a combined amplitude systematic budget.[^raw]
- **Unmodeled sub-dominant effects:** Intrinsic alignments of cluster member galaxies and baryonic physics impacts on the weak lensing profile are not explicitly modeled in the fit, though expected to be sub-dominant at DES Y1 precision.[^raw]
- **Sparse spectroscopic validation at high redshift:** Spectroscopic redshift validation of central galaxies is limited to 333 clusters, with only 34 at $z \ge 0.6$ and 6 at $z \ge 0.65$.[^raw]

## Key Figures
- `y1_footprint_v2_compressed.pdf` — Surface density of METACALIBRATION source galaxies within the DES Y1 S82 (top) and SPT (bottom) footprints.[^raw]
- `y1_footprint_v2.pdf` — Full-resolution version of the DES Y1 footprint source density map.[^raw]
- `rm_z_lambda_v3.pdf` — Redshift-richness ($z_\lambda$ vs. $\lambda$) distribution and density contours of the volume-limited DES Y1 redMaPPer catalog.[^raw]
- `ry1p_y1a1_photoz_lgt20_plot.pdf` — Photometric redshift validation against 333 spectroscopic central galaxies, showing $3\sigma$ contours, two $4\sigma$ miscentered outliers, and $z$-dependent bias/uncertainty.[^raw]
- `fourpanel_z0_l3.pdf` — Stacked $\Delta\Sigma(R)$ weak lensing profile and multi-component halo model fit (1-halo, miscentered, and 2-halo terms) for a representative richness-redshift bin.[^raw]
- `MORcomparison.pdf` — Comparison of the DES Y1 mass-richness scaling relation against prior literature calibrations.[^raw]
- `covariance_component_panels_z0_l6.pdf` — Decomposition of the semi-analytic covariance matrix into shape noise and large-scale structure cosmic variance components.[^raw]
- `MORcorner.pdf` — Posterior parameter contours for the mass-richness-redshift scaling relation parameters ($M_0, F_\lambda, G_z$).[^raw]
- `calibration.pdf` — Mass calibration summary plot from the DES Y1 analysis.[^raw]
- `comparison_summary.pdf` — Summary comparison of mass calibration constraints across analyses.[^raw]
- `corner_full_z0_l3.pdf` — Full parameter posterior corner plot for an individual richness-redshift bin fit.[^raw]
- `mass_likelihoods.pdf` — Marginalized mass likelihood distributions for the stacked cluster bins.[^raw]
- `scritinv_ratio_z20-65.pdf` — Inverse critical surface mass density ratio across the lens redshift range $0.20 \le z \le 0.65$.[^raw]
- `second_four_panels_z0_l6.pdf` — Stacked weak lensing profile and model fit panels for the $\lambda$ bin `l6` at `z0`.[^raw]
- `y1_clust_grid.pdf` — Grid of stacked $\Delta\Sigma(R)$ measurements and fits across DES Y1 richness and redshift bins.[^raw]

[^raw]: McClintock, T. (2019). "Dark Energy Survey Year 1 results: weak lensing mass calibration of redMaPPer galaxy clusters." 2019MNRAS.482.1352M.
