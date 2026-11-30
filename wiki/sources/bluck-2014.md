---
type: Source
title: "Bulge mass is king: the dominant role of the bulge in determining the fraction of passive galaxies in the Sloan Digital Sky Survey"
description: "Quantifies the relative roles of bulge mass, total stellar mass, halo mass, bulge-to-total ratio, and local environment in quenching star formation across 538,046 SDSS DR7 galaxies, demonstrating that bulge mass is the tightest predictor of the passive fraction for central galaxies."
tags: ["galaxy-evolution", "galaxy-quenching", "sdss"]
aliases: ["2014MNRAS.441..599B", "1403.5269"]
bibcode: "2014MNRAS.441..599B"
arxiv: "1403.5269"
doi: "10.48550/arXiv.1403.5269"
year: 2014
first_author: "Bluck, Asa F. L."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:02:00Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014MNRAS.441..599B"
sources:
  - id: "raw"
    resource: "../../raw/2014MNRAS.441..599B"
    title: "Bulge mass is king: the dominant role of the bulge in determining the fraction of passive galaxies in the Sloan Digital Sky Survey"
    author: "human:bluck"
    last_modified: "2014-01-01T00:00:00Z"
---

# Bluck (2014): Bulge mass is king: the dominant role of the bulge in determining the fraction of passive galaxies in the Sloan Digital Sky Survey

## Summary
Bluck et al. (2014) investigate the physical origin of galaxy bimodality by measuring how the passive galaxy fraction varies with intrinsic structural properties and local environment across 538,046 local galaxies in [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR7 at $z = 0.02\text{--}0.2$ and $8 < \log(M_*/M_\odot) < 12$.[^raw] Combining aperture-corrected star formation rates with `ugriz` GIM2D bulge+disk decompositions, group/halo mass catalogs, and local galaxy over-densities spanning over four orders of magnitude, the authors define passivity via $\Delta\mathrm{SFR}$, the logarithmic offset from the star-forming main sequence at fixed stellar mass and redshift, classifying galaxies forming stars at least a factor of ten below the main sequence as passive.[^raw]

For the full sample, satellite galaxies exhibit higher passive fractions than central galaxies at fixed stellar mass and bulge-to-total stellar mass ratio ($B/T$), particularly at low stellar masses, whereas centrals are more passive than satellites at fixed halo mass, indicating that intrinsic quenching drivers dominate over environmental mechanisms.[^raw] Restricting to central galaxies where environmental effects beyond halo mass are negligible, the authors test which single variable minimizes the spread in passive fraction when other properties are varied, finding significantly less variation at fixed bulge mass ($M_{\rm bulge}$) than at fixed total stellar mass, halo mass, or $B/T$, with disk mass acting as the next most important secondary variable.[^raw]

Because the passive fraction of central galaxies correlates more tightly with bulge mass than with halo mass or morphology ($B/T$), the authors argue against halo-mass virial shock heating and morphological quenching as the dominant cessation routes.[^raw] Furthermore, the existence of substantial intact passive disks rules out major mergers and quasar-mode AGN blowouts as the sole primary driver, leading to the conclusion that radio-mode AGN feedback—whose total available energy scales with black hole mass and hence bulge mass—provides the most plausible physical explanation for the observed trends.[^raw]

## Key Claims & Measurements
- **Sample size and dynamic range:** The parent [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR7 sample comprises 538,046 galaxies with spectroscopic redshifts $z = 0.02\text{--}0.2$ and stellar masses $8 < \log(M_*/M_\odot) < 12$, spanning pure disks to pure spheroids ($B/T = 0\text{--}1$) and over four orders of magnitude in halo mass and local galaxy density.[^raw]
- **Star-forming main sequence invariance:** For actively star-forming galaxies, the $\mathrm{SFR}\text{--}M_*$ relation does not depend on $B/T$ structure or local galaxy density, leaving stellar mass and redshift as its sole drivers.[^raw]
- **Central vs. satellite separation:** Satellites have higher passive fractions than centrals at fixed $M_*$ and $B/T$ (most pronounced at low $M_*$), whereas centrals are more passive than satellites at fixed halo mass.[^raw]
- **Bulge mass dominance in centrals:** Quantifying residual spread via the maximum passive fraction difference $\delta f_p^{\rm max}$ and enclosed area $A(\delta f_p)$ between extreme bins of secondary variables, the passive fraction–bulge mass relation shows significantly less variation than relations with total stellar mass, halo mass, or $B/T$.[^raw]
- **Secondary role of disk mass:** At fixed bulge mass, disk mass produces larger variations in the passive fraction than halo mass or local galaxy over-density.[^raw]
- **Fibre aperture and AGN robustness:** At the sample median ($z = 0.1$, $\log(M_*/M_\odot) = 10.8$), the SDSS spectroscopic fibre captures $\sim 1/3$ of the galaxy light; replacing aperture-corrected SFRs with global photometric colours (red fraction) or removing BPT-selected AGN/composites leaves all qualitative conclusions unchanged.[^raw]
- **Adopted cosmology:** Calculations assume a concordance $\Lambda$CDM cosmology with $H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_m = 0.3$, $\Omega_\Lambda = 0.7$, and AB magnitudes.[^raw]

## Key Equations & Formalism
- **Dual Sérsic surface-brightness profile** (used in GIM2D `ugriz` bulge+disk decomposition with $n_s = 4$ for the bulge and $n_s = 1$ for the disk):
  $$I_{r} = I_{e} \exp\left(-b_{n_{s}}\left[\left(\frac{r}{r_{e}}\right)^{1/n_{s}} - 1\right]\right)$$
  where $I_r$ is the light intensity at projected radius $r$, $I_e$ is the intensity at the projected effective radius $r_e$, $n_s$ is the Sérsic index, and $b_{n_s}$ is a profile normalization constant.[^raw]
- *(Note: Additional equations from the middle sections—including the formal $\Delta\mathrm{SFR}$ and $1/V_{\max}$ passive fraction estimators and Eq. 10 relating radio-mode AGN feedback energy to black hole and bulge mass—are referenced in the Conclusions but omitted from the available text excerpt.)*[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_*$ | Total galaxy stellar mass | $M_\odot$ ($8 < \log(M_*/M_\odot) < 12$) |
| $M_{\rm bulge}$ | Bulge component stellar mass | $M_\odot$ |
| $B/T$ | Bulge-to-total stellar mass ratio | dimensionless ($0 \le B/T \le 1$) |
| $z$ | Spectroscopic redshift | dimensionless ($0.02 \le z \le 0.2$) |
| $\mathrm{SFR}$ | Global star formation rate | $M_\odot\,\mathrm{yr}^{-1}$ (fibre-corrected) |
| $\mathrm{sSFR}$ | Specific star formation rate ($\mathrm{SFR}/M_*$) | $\mathrm{yr}^{-1}$ |
| $\Delta\mathrm{SFR}$ | Offset from the star-forming main sequence at fixed $M_*$ and $z$ | dex (passive if factor of 10 below) |
| $f_{\rm passive}$ | Passive galaxy fraction | dimensionless ($1/V_{\max}$-weighted) |
| $\delta f_p^{\rm max}$ | Maximum difference in passive fraction across bins of a secondary variable | dimensionless |
| $A(\delta f_p)$ | Area enclosed between highest and lowest passive fraction binnings | dimensionless |
| $I_r$ | Light intensity at projected radius $r$ | flux per unit area |
| $r_e$ | Projected effective radius | angular / physical length |
| $n_s$ | Sérsic index | dimensionless ($n_s = 4$ bulge, $n_s = 1$ disk) |
| $D_n 4000$ | $4000\,\text{\AA}$ spectral break strength | dimensionless |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR7 `ugriz` photometry and $3800\text{--}9200\,\text{\AA}$ spectroscopy for 538,046 galaxies at $z = 0.02\text{--}0.2$.[^raw]
- **GIM2D** (`entities/gim2d`, candidate) — Two-component ($n_s = 4$ bulge + $n_s = 1$ disk) photometric decomposition software applied to SDSS `ugriz` imaging (Simard et al. 2011; Mendel et al. 2014).[^raw]
- **MPA-JHU SDSS DR7 Catalog** (`entities/mpa-jhu`, candidate) — Emission-line (BPT) and $D_n 4000$ fibre SFRs with stochastic photometric aperture corrections (Brinchmann et al. 2004; Salim et al. 2007).[^raw]
- **Yang et al. SDSS Group Catalog** (`entities/yang-group-catalog`, candidate) — Central/satellite classification and halo mass assignments (Yang et al. 2007, 2009).[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary imaging and spectroscopic survey (DR7).[^raw]
- **GIM2D** (`entities/gim2d`, candidate) — Photometric bulge+disk decomposition pipeline.[^raw]

## Concepts Covered
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Central focus of the paper, comparing intrinsic (bulge/AGN/halo) vs. environmental quenching channels.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Evaluates radio-mode vs. quasar-mode AGN feedback and supernova/stellar feedback as quenching drivers.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Notes the correlation of higher $B/T$ and Sérsic index with denser environments and tests its role in quenching.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Discussed as an environmental mechanism affecting satellite galaxies.[^raw]

## Limitations & Caveats
- **Fibre aperture corrections:** Spectral SFRs are measured within the SDSS fibre ($\sim 1/3$ of light at median $z = 0.1$, $\log(M_*/M_\odot) = 10.8$) and rely on photometric outer-region aperture corrections, though checks using global photometric colours confirm the main trends.[^raw]
- **AGN contamination in SFRs:** Approximately 40% of the sample has $\mathrm{S/N} > 3$ in all four BPT lines; BPT-classified AGN/composites and low-S/N galaxies rely on the empirical $D_n 4000\text{--}\mathrm{sSFR}$ relation rather than emission-line modeling, though excluding AGN does not alter the conclusions.[^raw]
- **Fixed dual-Sérsic profiles:** The GIM2D decompositions assume fixed $n_s = 4$ (classical bulge) and $n_s = 1$ (exponential disk) profiles, which may not distinguish pseudo-bulges from classical bulges in individual fits.[^raw]
- **Correlation vs. causation:** While $f_{\rm passive}$ correlates most tightly with $M_{\rm bulge}$, the physical attribution to radio-mode AGN feedback is a theoretical plausibility argument rather than a direct measurement of AGN jet heating.[^raw]

## Key Figures
- `col_plot_paper.pdf` — Colour-based passive/red fraction diagnostic plot.[^raw]
- `ff_hist_BT_mass_nm_paper.pdf` — Normalized distribution of $B/T$ split by stellar mass range, showing higher-$M_*$ galaxies skew toward higher $B/T$.[^raw]
- `ff_hist_mass_BT_nm_paper.pdf` — Normalized distribution of stellar mass split by $B/T$ bin.[^raw]
- `ff_hist_DSFR_BT_nm_paper.pdf` — Normalized $\Delta\mathrm{SFR}$ distributions split by $B/T$.[^raw]
- `ff_hist_DSFR_Mh_nm_paper.pdf` — Normalized $\Delta\mathrm{SFR}$ distributions split by halo mass.[^raw]
- `ff_hist_DSFR_den_nm_paper.pdf` — Normalized $\Delta\mathrm{SFR}$ distributions split by local galaxy over-density.[^raw]
- `ff_hist_DSFR_nm_paper.pdf` — Overall $\Delta\mathrm{SFR}$ distribution separating star-forming and passive peaks.[^raw]
- `ff_hist_SFR_nm_paper.pdf` — Normalized SFR distribution across the sample.[^raw]
- `ff_hist_den_nm_paper2.pdf` — Normalized local galaxy over-density distribution.[^raw]
- `ff_hist_mass_halo_nm_paper.pdf` — Normalized stellar mass / halo mass distribution.[^raw]
- `ff_hist_sSFR_nm_paper.pdf` — Normalized specific star formation rate ($\mathrm{sSFR}$) distribution.[^raw]
- `ff_msplot_PM3_paper.pdf` — Multi-panel passive fraction / main-sequence comparison plot.[^raw]
- `ff_msplot_PM4_paper.pdf` — Multi-panel passive fraction / main-sequence comparison plot.[^raw]
- `ff_msplot_split2_paper.pdf` — Passive fraction scaling split by galaxy structural/environmental bins.[^raw]
- `ff_msplot_split3_paper.pdf` — Passive fraction scaling split by galaxy structural/environmental bins.[^raw]

[^raw]: Bluck, Asa F. L. (2014). "Bulge mass is king: the dominant role of the bulge in determining the fraction of passive galaxies in the Sloan Digital Sky Survey." 2014MNRAS.441..599B.
