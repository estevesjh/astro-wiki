---
type: Source
title: "Weak-lensing mass calibration of redMaPPer galaxy clusters in Dark Energy Survey Science Verification data"
description: "Blinded stacked weak-lensing mass calibration of over 8,000 redMaPPer galaxy clusters in Dark Energy Survey Science Verification data across 5 <= lambda <= 180 and 0.2 <= z <= 0.8."
tags: ["cluster-cosmology", "weak-lensing", "mass-richness-relation", "author-selection"]
author_selection: true
aliases: ["2017MNRAS.469.4899M", "1610.06890"]
bibcode: "2017MNRAS.469.4899M"
arxiv: "1610.06890"
doi: "10.1093/mnras/stx1053"
year: 2017
first_author: "Melchior, P."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:15:49Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017MNRAS.469.4899M"
sources:
  - id: "raw"
    resource: "../../raw/2017MNRAS.469.4899M"
    title: "Weak-lensing mass calibration of redMaPPer galaxy clusters in Dark Energy Survey Science Verification data"
    author: "human:melchior"
    last_modified: "2017-01-01T00:00:00Z"
---

# Melchior (2017): Weak-lensing mass calibration of redMaPPer galaxy clusters in Dark Energy Survey Science Verification data

## Summary
This paper presents the first stacked weak-lensing mass calibration of optically selected galaxy clusters from Dark Energy Survey (DES) Science Verification (SV) data, covering the ~139 deg$^2$ SPT-East region.[^raw] Using a blinded analysis of more than 8,000 redMaPPer (v6.3.3) clusters split into 15 subsets across richness $5 \leq \lambda \leq 180$ and redshift $0.2 \leq z \leq 0.8$, the authors measure stacked excess surface mass density profiles $\widetilde{\Delta\Sigma}(R)$ with the `ngmix` multi-band ($r,i,z$) shear catalog and `SKYNET` photometric redshifts.[^raw]

The lensing profiles are modeled while accounting for seven distinct sources of systematic uncertainty: shear measurement errors, photometric redshift errors, cluster-member contamination (dilution), cluster miscentering, deviations from the NFW halo profile, halo triaxiality, and line-of-sight projections.[^raw] Combining the inferred subset masses yields a joint mass–richness–redshift scaling relation for $M_{200\mathrm{m}}(\lambda, z)$ in flat $\Lambda$CDM ($\Omega_{\rm m}=0.3$, $H_0=70\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$), extending weak-lensing calibration of redMaPPer clusters from $z \leq 0.3$ up to $z \leq 0.8$ and establishing a pipeline for future DES data sets.[^raw]

## Key Claims & Measurements
- **Sample & footprint:** Over 8,000 redMaPPer v6.3.3 clusters in the ~139 deg$^2$ SPT-East DES SV footprint, divided into 15 richness–redshift subsets spanning $5 \leq \lambda \leq 180$ and $0.2 \leq z \leq 0.8$.[^raw]
- **Mass–richness–redshift amplitude:** $M_0 \equiv \langle M_{200\mathrm{m}} \mid \lambda=30, z=0.5 \rangle = [2.35 \pm 0.22\ (\mathrm{stat}) \pm 0.12\ (\mathrm{sys})] \times 10^{14}\ M_\odot$.[^raw]
- **Richness slope:** $F = 1.12 \pm 0.20\ (\mathrm{stat}) \pm 0.06\ (\mathrm{sys})$.[^raw]
- **Redshift evolution slope:** $G = 0.18 \pm 0.75\ (\mathrm{stat}) \pm 0.24\ (\mathrm{sys})$.[^raw]
- **Total systematic error budget on mass–richness amplitude:** $5.1\%$ when modeling, triaxiality, and projection systematics are treated as uncorrelated across subsets ($6.1\%$ if all systematics are assumed perfectly correlated).[^raw]
- **Systematic breakdown on amplitude:** Shear measurement ($4\%$) and photometric redshifts ($3\%$) dominate, followed by modeling systematics ($1\%$ [$2\%$ correlated]), cluster triaxiality ($1\%$ [$2\%$ correlated]), line-of-sight projections ($1\%$ [$2\%$ correlated]), and membership dilution plus miscentering ($\leq 1\%$).[^raw]
- **Literature consistency:** The inferred mass–richness amplitude is in excellent agreement with the SDSS redMaPPer weak-lensing calibration of Simet et al. (2016) and the SPT abundance-matching calibration of Saro et al. (2015).[^raw]
- **redMaPPer centering & photo-$z$ performance:** Mean redMaPPer centering probability is $0.81$ (81% properly centered), and cluster photometric redshift scatter is $\sigma_{z_\lambda}/(1+z) \lesssim 0.01$.[^raw]

## Key Equations & Formalism
- **Sensitivity-corrected shear estimator** (`ngmix` ensemble calibration):
  $$\tilde{\boldsymbol{g}}_\mu = \frac{\sum_i \boldsymbol{e}_{i,\mu}}{\sum_i s_{i,\mu}}, \qquad s_i = \frac{1}{2}(s_{i,1} + s_{i,2})$$
  where $\boldsymbol{e}_{i,\mu}$ is the two-component galaxy ellipticity and $s_i$ is the averaged shear sensitivity.[^raw]
- **Excess surface mass density and tangential shear:**
  $$\Delta\Sigma(R) \equiv \overline{\Sigma}(<R) - \overline{\Sigma}(R) = \Sigma_{\rm crit}\, \gamma_{\rm t}(R)$$
  where $\overline{\Sigma}(<R)$ is the mean surface density within radius $R$, $\overline{\Sigma}(R)$ is the azimuthally averaged surface density at $R$, and $\Sigma_{\rm crit} = \frac{c^2}{4\pi G}\frac{D_{\rm s}}{D_{\rm l} D_{\rm ls}}$ is the critical surface density.[^raw]
- **Effective inverse critical surface density:**
  $$\langle\Sigma_{\rm crit}^{-1}\rangle_{j,i} = \int \mathrm{d}z_{\mathrm{s},i}\, p(z_{\mathrm{s},i})\, \Sigma_{\rm crit}^{-1}(z_{\mathrm{s},i}, z_{\mathrm{l},j})$$
  averaging over the photometric redshift probability distribution $p(z_{\mathrm{s},i})$ of source $i$ for lens $j$.[^raw]
- **Stacked $\Delta\Sigma$ estimator:**
  $$\widetilde{\Delta\Sigma} = \frac{\sum_{j}^{\mathrm{lens}} \sum_{i}^{\mathrm{src}} w_{j,i}\, e_{\mathrm{t}; j,i} \big/ \langle\Sigma_{\rm crit}^{-1}\rangle_{j,i}}{\sum_{j,i} w_{j,i}}$$
  with lens–source pair weights $w_{j,i}$ and tangential ellipticity $e_{\mathrm{t}; j,i}$.[^raw]
- **Mass–richness–redshift scaling relation:**
  $$\mathcal{M}(\lambda, z) \propto M_0\, \lambda^{F}\, (1+z)^{G}$$
  parameterizing mean halo mass $M_{200\mathrm{m}}$ as a power law in richness and $(1+z)$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | redMaPPer optical cluster richness | dimensionless |
| $R_\lambda$ | Richness-dependent cluster aperture radius | $1.0(\lambda/100)^{0.2}\ h^{-1}\ \mathrm{Mpc}$ |
| $z_\lambda$ | Cluster photometric redshift | dimensionless |
| $M_{200\mathrm{m}}$ | Halo mass within $200\times$ mean matter density | $M_\odot$ (physical, $H_0=70\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$) |
| $M_0$ | Mass–richness normalization at $\lambda=30, z=0.5$ | $10^{14}\ M_\odot$ |
| $F$ | Power-law slope of mass with richness $\lambda$ | dimensionless |
| $G$ | Power-law slope of mass with $(1+z)$ | dimensionless |
| $\Delta\Sigma(R)$ | Excess surface mass density | $M_\odot\ \mathrm{pc}^{-2}$ (physical) |
| $\Sigma_{\rm crit}$ | Critical surface mass density | $M_\odot\ \mathrm{pc}^{-2}$ |
| $\gamma_{\rm t}$ | Tangential gravitational shear | dimensionless |
| $\boldsymbol{e}_\mu$ | Two-component galaxy ellipticity | dimensionless |
| $s_i$ | Mean shear sensitivity correction for source $i$ | dimensionless |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) — DES Science Verification (SV) imaging over ~139 deg$^2$ in SPT-East, using the `ngmix` ($r,i,z$) shear catalog (with `imshape` as a cross-check) and `SKYNET` photometric redshifts (cross-checked with `ANNz2`, `TPZ`, and `BPZ` shifted by $+0.05$).[^raw]
- [redMaPPer](../entities/redmapper.md) — Version 6.3.3 optical cluster catalog of >8,000 clusters in DES SV.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SPT-East footprint overlap and external SPT cluster abundance-matching mass calibration comparison.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — External SDSS redMaPPer weak-lensing mass calibration comparison.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Primary survey providing SV imaging, shear catalogs, and photometric redshifts.[^raw]
- [DES Year 1](../entities/des-y1.md) — Forthcoming DES dataset discussed as the next target for the pipeline, projected to be photo-$z$ limited.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder producing the v6.3.3 cluster catalog and centering probabilities.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Defines the SPT-East SV footprint and provides SZ cluster centering/abundance-matching comparisons.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Literature benchmark for redMaPPer weak-lensing mass calibration at $z \leq 0.3$.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray data used in prior redMaPPer centering probability validation.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray data used in prior redMaPPer centering probability validation.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Referenced in context of CMB lensing / SZ cluster cosmology mass-observable challenges.[^raw]

## Concepts Covered
- [Stacked cluster weak lensing excess surface mass density (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — Core observable $\widetilde{\Delta\Sigma}(R)$ measured and modeled across 15 cluster subsets.[^raw]
- [Mass-observable / richness-mass scaling relation P(lambda|M,z)](../concepts/mass-richness-relation.md) — Primary scientific output constraining $M_0$, $F$, and $G$.[^raw]
- [Optical richness estimator (lambda)](../concepts/cluster-richness.md) — Self-consistent red-sequence richness $\lambda$ within $R_\lambda$.[^raw]
- [Cluster miscentering offset P(R_mis) and f_cen](../concepts/miscentering.md) — Modeled in the $\Delta\Sigma$ fits alongside redMaPPer's 81% centering probability.[^raw]
- [Line-of-sight projection effects (uncorrelated + correlated LSS)](../concepts/projection-effects.md) — Included in the seven-component systematic error budget ($1\%$–$2\%$).[^raw]
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Overarching motivation requiring accurate mass-observable calibration.[^raw]
- [Halo mass function dn/dM](../concepts/halo-mass-function.md) — Theoretical ingredient paired with the mass-observable relation for cluster abundance cosmology.[^raw]
- [PSF, brighter-fatter effect, and focal-plane sensor systematics](../concepts/psf-and-sensor-effects.md) — Discussed as motivations for improved shear estimation algorithms less sensitive to PSF assumptions and noise.[^raw]

## Limitations & Caveats
- **Systematics floor:** Shear measurement ($4\%$) and photometric redshift ($3\%$) calibration uncertainties dominate the $5.1\%$ ($6.1\%$ correlated) systematic error budget on $M_0$, indicating future larger DES datasets will be systematics-limited without improved calibrations.[^raw]
- **Photo-$z$ template & COSMOS reliance:** Discrepant behavior among photo-$z$ codes is linked to reliance on the small COSMOS field, and `BPZ` required a $+0.05$ shift to counteract template-set biases.[^raw]
- **Radial exclusions:** Data points below $200\ \mathrm{kpc}$ (to avoid strong/high shear and crowded-region photometry/shape issues) and above $1\ \mathrm{deg}$ are excluded from the fits.[^raw]
- **Fixed cosmology:** Analysis assumes a fixed flat $\Lambda$CDM cosmology ($\Omega_{\rm m}=0.3$, $H_0=70\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$) and treats cluster photo-$z$ errors ($\Delta z \approx 0.01$) as negligible relative to bin widths.[^raw]

## Key Figures
- `sv_redmapper_lensing.pdf` — Spatial distribution of redMaPPer clusters in the DES SV SPT-East footprint overlaid on the weak-lensing source galaxy density.[^raw]
- `rm_z_lambda.pdf` — Redshift–richness ($z_\lambda$–$\lambda$) distribution of DES SV redMaPPer clusters with density contours and projected histograms.[^raw]
- `clusters-randoms_noqc_bestfit_unblinded.pdf` — Mean $\widetilde{\Delta\Sigma}$ profiles across the 15 $(z_\mathrm{l}, \lambda)$ subsets with jackknife uncertainties, random-point subtraction, and best-fit models.[^raw]
- Additional figure files present in the raw directory (captions not included in the provided text excerpt): `bias_plot.pdf`, `clusters-randoms_noqc_correlation_subset2_highl.pdf`, `comparison.pdf`, `correction_comparison_highr.pdf`, `delta_sigma_best_fit_z0_l3.pdf`, `fcl1.pdf`, `fcl2.pdf`, `jackknifed_delta_sigma.pdf`, `mass_model_fit.pdf`, `mr_corner.pdf`, `pzcomp.pdf`, `topcorner_z0_l3.pdf`.[^raw]

[^raw]: Melchior, P. (2017). "Weak-lensing mass calibration of redMaPPer galaxy clusters in Dark Energy Survey Science Verification data." 2017MNRAS.469.4899M.
