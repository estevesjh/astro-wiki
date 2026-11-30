---
type: Source
title: "Cosmological constraints from DES Y1 cluster abundances and SPT multiwavelength data"
description: "Joint cosmological analysis of DES Y1 redMaPPer cluster counts and SPT-SZ multiwavelength follow-up data, resolving the DES Y1 optical cluster S8 tension and validating projection-effect modeling."
tags: ["cluster-cosmology", "multiwavelength-calibration", "projection-effects", "author-selection"]
author_selection: true
aliases: ["Costanzi2021", "2021PhRvD.103d3522C", "2010.13800"]
bibcode: "2021PhRvD.103d3522C"
arxiv: "2010.13800"
doi: "10.48550/arXiv.2010.13800"
year: 2021
first_author: "Costanzi, M."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T13:28:33Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021PhRvD.103d3522C"
sources:
  - id: "raw"
    resource: "../../raw/2021PhRvD.103d3522C"
    title: "Cosmological constraints from DES Y1 cluster abundances and SPT multiwavelength data"
    author: "human:costanzi"
    last_modified: "2021-01-01T00:00:00Z"
---

# Costanzi (2021): Cosmological constraints from DES Y1 cluster abundances and SPT multiwavelength data

## Summary

The Dark Energy Survey Year 1 (DES Y1) optical cluster cosmology analysis (Abbott et al. 2020; DES20) found a low structure-growth parameter $S_8 = 0.65 \pm 0.04$ when combining **redMaPPer** cluster counts with stacked weak gravitational lensing, creating a $2.4\sigma$ tension with DES Y1 cosmic shear and a $> 5\sigma$ tension with Planck 2018 CMB measurements.[^raw] To test whether this discrepancy arises from systematics in the stacked weak lensing calibration of low-richness optical clusters, this study reanalyzes the DES Y1 cluster abundance data ($\sim 6500$ clusters with $\lambda > 20$ over $0.2 < z < 0.65$) using multi-wavelength follow-up data from the $2500 \deg^2$ South Pole Telescope Sunyaev-Zel'dovich (SPT-SZ) survey to calibrate the richness--mass scaling relation.[^raw]

Because thermal Sunyaev-Zel'dovich (SZ) selection is nearly mass-limited and largely immune to line-of-sight optical projection effects, cross-matching SPT-SZ clusters with the DES Y1 **redMaPPer** catalog provides an independent mass anchor.[^raw] The authors evaluate two calibrations of the observational scatter on richness: a Gaussian background-only noise model (**BKG**) and a full projection-effect model (**PRJ**) that accounts for line-of-sight contamination and incompleteness.[^raw] Under both $\Lambda\text{CDM}+\sum m_\nu$ and $w\text{CDM}+\sum m_\nu$, the resulting cosmological constraints agree with external low- and high-redshift probes, supporting the interpretation that unmodeled optical selection and weak-lensing systematics at low richness drove the DES20 tension.[^raw]

Finally, the paper performs a joint cosmological analysis of a combined optically- and SZ-selected cluster catalog by adding SPT-SZ number counts at $z > 0.65$ (**SPT-NC**) to the DES cluster counts (**DES-NC**) and SPT follow-up (**SPT-OMR**) data.[^raw] Including **SPT-NC** tightens uncertainties on $\sigma_8$ and $\Omega_m$ and provides a stricter internal consistency test of the richness scatter models, revealing a preference for the **PRJ** model over **BKG** in the full combined dataset.[^raw]

## Key Claims & Measurements

- **DES Y1 + SPT-OMR restores $S_8$ concordance:** Adopting SPT-OMR mass calibration in flat $\Lambda$CDM yields cosmological constraints consistent with Planck CMB and low-redshift probes, with projection corrections shifting $S_8$ from $0.68 \pm 0.04$ (`wo_PRJ`) up to $0.76 \pm 0.04$ (`w_PRJ`, DES+SPT) and $0.79 \pm 0.03$ when combined with SPT-SZ abundance priors, resolving the DES20 tension ($S_8 = 0.65 \pm 0.04$).[^raw]
- **Shift in mass--richness normalization:** Including the projection-effect kernel shifts the inferred optical mass--richness scale $A_\lambda$ systematically by $\approx 18\%$ ($\sim 15\text{--}20\%$).[^raw]
- **Tension with DES20 stacked weak lensing:** The mass--richness relations derived here using the BKG and PRJ models are in tension with the DES20 stacked weak-lensing relation below $\lambda^{\rm ob} \sim 60$ and $\lambda^{\rm ob} \sim 40$, respectively.[^raw]
- **Precision gain from joint optical + SZ catalog:** Adding SPT-NC ($z > 0.65$) to DES-NC + SPT-OMR reduces uncertainties on $\sigma_8$ by $30\%$ and on $\Omega_m$ by $20\%$.[^raw]
- **Model selection (DIC) between BKG and PRJ:** Using the Deviance Information Criterion (DIC), the data show a "positive" preference for BKG on DES-NC + SPT-OMR alone, but a "positive" preference for PRJ on the full combined dataset (DES-NC + SPT-[OMR,NC]), where PRJ resolves tension between the abundance-preferred and follow-up-preferred scaling relations at $\sigma_8 \sim 0.75, \Omega_m \sim 0.3$.[^raw]
- **$w$CDM constraints (BKG model):** Both DES-NC + SPT-OMR and DES-NC + SPT-[OMR,NC] show a $>1\sigma$ preference for $w < -1$ while remaining consistent with a cosmological constant ($w = -1$), with DIC strongly favoring $w$CDM over $\Lambda$CDM ($\mathrm{DIC}^{\Lambda\mathrm{CDM}} - \mathrm{DIC}^{w\mathrm{CDM}} = -5.3$ for DES-NC + SPT-OMR and $-11.3$ for the full combination), though degeneracies between $w$ and scaling-relation evolution remain.[^raw]

## Key Equations & Formalism

- **Bivariate intrinsic observable--mass scaling relation:**
  $$P(\ln \lambda^{\rm tr}, \ln \zeta \mid M, z) = \frac{1}{2\pi \sigma_{\ln \lambda} \sigma_{\ln \zeta} \sqrt{1 - r^2}} \exp\left( - \frac{\mathcal{Q}}{2(1 - r^2)} \right)$$
  with $\mathcal{Q} = \left(\frac{\delta \ln \lambda}{\sigma_{\ln \lambda}}\right)^2 - 2r \left(\frac{\delta \ln \lambda}{\sigma_{\ln \lambda}}\right)\left(\frac{\delta \ln \zeta}{\sigma_{\ln \zeta}}\right) + \left(\frac{\delta \ln \zeta}{\sigma_{\ln \zeta}}\right)^2$, where $\lambda^{\rm tr}$ is true intrinsic richness, $\zeta$ is SPT-SZ detection significance, $M \equiv M_{500c}$, $\sigma_{\ln \lambda}$ and $\sigma_{\ln \zeta}$ are intrinsic scatters, and $r = \mathrm{Corr}(\ln \lambda^{\rm tr}, \ln \zeta \mid M)$ is the intrinsic correlation coefficient.[^raw]

- **Mean observable--mass scaling relations:**
  $$\langle \ln \lambda^{\rm tr} \mid M, z \rangle = \ln A_\lambda + B_\lambda \ln\left(\frac{M}{M_0}\right) + C_\lambda \ln\left(\frac{E(z)}{E(z_0)}\right)$$
  $$\langle \ln \zeta \mid M, z \rangle = \ln A_{\rm SZ} + B_{\rm SZ} \ln\left(\frac{M}{M_0}\right) + C_{\rm SZ} \ln\left(\frac{E(z)}{E(z_0)}\right)$$
  where $(A_\lambda, B_\lambda, C_\lambda)$ and $(A_{\rm SZ}, B_{\rm SZ}, C_{\rm SZ})$ parameterize the normalization, mass slope, and redshift evolution around pivot $(M_0, z_0)$, and $E(z) = H(z)/H_0$.[^raw]

- **Projection-effect convolution for observed richness:**
  $$P(\lambda^{\rm ob}, \zeta \mid M, z) = \int_0^\infty d\lambda^{\rm tr} \, P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z) \, P(\lambda^{\rm tr}, \zeta \mid M, z)$$
  where $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$ is the Costanzi et al. (2019a) projection kernel mapping intrinsic richness $\lambda^{\rm tr}$ to observed richness $\lambda^{\rm ob}$.[^raw]

- **Observed richness distribution for SZ-selected clusters:**
  $$P(\lambda^{\rm ob} \mid \xi \ge 5) = \frac{\int dM \, \frac{dn}{dM} \, P(\lambda^{\rm ob} \mid M, z) \int_5^\infty d\xi \, P(\xi \mid M, z)}{\int dM \, \frac{dn}{dM} \int_5^\infty d\xi \, P(\xi \mid M, z)}$$
  where $dn/dM$ is the halo mass function and $\xi$ is the observed SPT-SZ detection significance.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M \equiv M_{500c}$ | Halo mass within overdensity $500\rho_c(z)$ | $M_\odot$ |
| $\lambda^{\rm tr}$ | True intrinsic redMaPPer optical richness | dimensionless |
| $\lambda^{\rm ob}$ | Observed redMaPPer optical richness | dimensionless |
| $\zeta$ | Unbiased SPT-SZ detection significance | dimensionless |
| $\xi$ | Observed SPT-SZ detection significance | dimensionless |
| $A_\lambda, B_\lambda, C_\lambda$ | Normalization, mass slope, and redshift evolution of $\lambda^{\rm tr}\text{--}M$ | dimensionless |
| $A_{\rm SZ}, B_{\rm SZ}, C_{\rm SZ}$ | Normalization, mass slope, and redshift evolution of $\zeta\text{--}M$ | dimensionless |
| $\sigma_{\ln \lambda}, \sigma_{\ln \zeta}$ | Intrinsic log-normal scatter in $\ln \lambda^{\rm tr}$ and $\ln \zeta$ | dimensionless |
| $r$ | Intrinsic correlation coefficient between $\ln \lambda^{\rm tr}$ and $\ln \zeta$ at fixed $M$ | dimensionless |
| $S_8$ | Structure growth parameter $\sigma_8 (\Omega_m / 0.3)^{0.5}$ | dimensionless |
| $\Omega_m, \sigma_8$ | Matter density parameter and linear fluctuation amplitude at $8\,h^{-1}\mathrm{Mpc}$ | dimensionless |
| $w$ | Dark energy equation-of-state parameter ($w$CDM) | dimensionless |

## Data, Mocks & Tools Used

- [Dark Energy Survey Year 1](../entities/des-y1.md) — Provides the DES-NC cluster catalog ($\sim 6500$ clusters, $\lambda^{\rm ob} > 20$, $0.2 < z < 0.65$) binned in 4 richness and 3 redshift bins.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Provides the $2500 \deg^2$ SZ-selected cluster sample, 129 cross-matched DES Y1 systems, and high-redshift ($z > 0.65$) SPT-NC number counts across 10 $\xi$ bins.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster finder used to construct the DES Y1 cluster catalog.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Provides X-ray follow-up observations for the 121-cluster SPT-OMR calibration sample.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Provides optical weak-lensing imaging for clusters in the SPT-OMR follow-up sample (alongside Megacam).[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Optical imaging survey providing the footprint and cluster catalog.
- [DES Year 1](../entities/des-y1.md) — Specific data release analyzed for optical cluster counts.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Millimeter-wave survey providing SZ cluster counts and multi-wavelength follow-up data.
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster finding algorithm defining $\lambda^{\rm ob}$.
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray telescope used for SPT-OMR mass calibration.
- [Hubble Space Telescope (HST)](../entities/hst.md) — Space telescope used for weak-lensing follow-up of SPT-OMR clusters.
- [Planck Collaboration / CMB](../entities/planck.md) — External CMB probe used for cosmological $S_8$ and $w$ comparison.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Wide-area optical survey referenced in the cluster cosmology context.
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — X-ray survey highlighted for future low-mass cluster follow-up.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future optical survey highlighted for breaking scaling-relation degeneracies.

## Concepts Covered

- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Core methodology extracting $(\Omega_m, \sigma_8, S_8, w)$ from DES-NC and SPT-NC abundances.
- [Optical richness estimator (lambda)](../concepts/cluster-richness.md) — Optical mass proxy $\lambda^{\rm ob}$ and its intrinsic counterpart $\lambda^{\rm tr}$.
- [Mass-observable / richness-mass scaling relation P(lambda|M,z)](../concepts/mass-richness-relation.md) — Bivariate log-normal scaling relations calibrated jointly with SPT-SZ $\zeta$.
- [Line-of-sight projection effects (uncorrelated + correlated LSS)](../concepts/projection-effects.md) — Modeled via the Costanzi et al. (2019a) projection kernel $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$ in the PRJ branch.
- [Optical cluster selection bias (b_sel / DeltaSigma boost)](../concepts/optical-selection-bias.md) — Explains the DES20 stacked weak-lensing discrepancy at low richness via orientation and environmental selection.
- [Joint optical + SZ / X-ray mass calibration](../concepts/multiwavelength-calibration.md) — Central technique combining DES optical counts with SPT-SZ, Chandra, and HST/Megacam follow-up.
- [S_8 / sigma_8 cosmological tension across probes](../concepts/s8-tension.md) — Directly addressed and resolved for DES Y1 clusters using SPT-OMR calibration.
- [Stacked cluster weak lensing excess surface mass density (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — Method used in DES20 whose low-richness systematics are diagnosed here.
- [Halo mass function dn/dM](../concepts/halo-mass-function.md) — Theoretical abundance kernel convolved with observable--mass relations.

## Limitations & Caveats

- **Extrapolation to low richness:** SPT-OMR follow-up data are primarily available for $\lambda^{\rm ob} \gtrsim 40$, requiring extrapolation of the calibrated $\lambda^{\rm ob}\text{--}M$ relation down to $\lambda^{\rm ob} = 20$ when fitting DES-NC.[^raw]
- **Discrimination between BKG and PRJ:** Current data provide only a "positive" DIC preference rather than decisive discrimination between the BKG and PRJ scatter models; additional low-richness follow-up (e.g., from SPT-3G and eROSITA down to $\sim 10^{14}\,M_\odot$) is needed.[^raw]
- **$w$CDM scaling-relation degeneracy:** While DIC strongly favors $w$CDM over $\Lambda$CDM, strong degeneracies between $w$ and scaling-relation parameters mean that unmodeled scaling-relation evolution could be absorbed into $w$, and a $>2\sigma$ tension remains in the highest richness/redshift bin.[^raw]

## Key Figures

- `NC_4lbin_3zbin_BF_36_vs_34_vs_38_vs_55.pdf` — Best-fit DES **redMaPPer** cluster number counts across 4 richness bins and 3 redshift bins comparing models with and without projection effects (`w_PRJ` vs `wo_PRJ`).[^raw]
- `SPT_NC_10xibin_1zbin_36_vs_34.pdf` — SPT-SZ cluster number counts across 10 detection significance ($\xi$) bins in the joint footprint.[^raw]
- `SPTxRM_Al_ASZ_w_wo_PRJ_comparison.pdf` — Joint posterior constraints on $A_\lambda$ versus $A_{\rm SZ}$ comparing `w_PRJ` and `wo_PRJ` models.[^raw]
- `SPTxRM_comparison_PRJ.pdf` — Fractional shift in calibrated cluster mass scale $\Delta \ln M$ across richness and redshift bins induced by the projection model.[^raw]
- `SPTxRM_LCDM_w_corr.pdf` — Flat $\Lambda$CDM cosmological constraints in the $\Omega_m\text{--}\sigma_8$ plane from DES Y1 **redMaPPer** $\times$ SPT-SZ with projection corrections.[^raw]
- `SPTxRM_PRJ_s8_om_comparison.pdf` — Posterior contours comparing $S_8\text{--}\Omega_m$ constraints under the projection model.[^raw]
- `SPTxRM_s8_om_comparison.pdf` — Comparison of $S_8\text{--}\Omega_m$ posterior constraints across analysis variants.[^raw]
- `SPTxRM_w_PRJ_s8_om_comparisonSPTSZ.pdf` — $S_8\text{--}\Omega_m$ comparison against SPT-SZ 2500 $\deg^2$ results with projection effects included.[^raw]
- `SPTxRM_wo_PRJ_s8_om_comparisonSPTSZ.pdf` — $S_8\text{--}\Omega_m$ comparison against SPT-SZ 2500 $\deg^2$ results without projection effects.[^raw]
- `SPTxRM_wCDM_w_corr.pdf` — $w$CDM cosmological parameter constraints with correlated observables.[^raw]
- `SPTxRM_comparison_wCDM.pdf` — Comparison of $w$CDM cosmological and scaling-relation posteriors across data combinations.[^raw]
- `M500c_l_rel_ratios.pdf` — Ratios of the $M_{500c}\text{--}\lambda$ scaling relation across models.[^raw]
- `Mwl_4lbin_3zbin_BF_36_vs_38.pdf` — Comparison of weak-lensing mass predictions across 4 richness and 3 redshift bins.[^raw]
- `cl_density_full_map_lam_gt_20_x_SPT_cut.pdf` — Sky density map of $\lambda > 20$ DES Y1 clusters overlaid with the SPT-SZ footprint cut.[^raw]
- `lob_vs_xi_SPTRM_36_38_v3.pdf` — Observed richness $\lambda^{\rm ob}$ versus SPT-SZ detection significance $\xi$ for cross-matched clusters.[^raw]

[^raw]: Costanzi, M. (2021). "Cosmological constraints from DES Y1 cluster abundances and SPT multiwavelength data." 2021PhRvD.103d3522C.
