---
type: Source
title: "Measuring the dynamical state of Planck SZ-selected clusters: X-ray peak - BCG offset"
description: "Measures the projected X-ray peak-BCG offset for 132 high signal-to-noise Planck SZ-selected clusters, finding a smaller relaxed fraction (52 ± 4%) than in X-ray selected samples (~74%) due to cool-core selection bias."
tags: ["cluster-cosmology", "sz-selection", "dynamical-state"]
aliases: ["2016MNRAS.457.4515R", "1512.00410"]
bibcode: "2016MNRAS.457.4515R"
arxiv: "1512.00410"
doi: "10.1093/mnras/stw265"
year: 2016
first_author: "Rossetti, M."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:03:27Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016MNRAS.457.4515R"
sources:
  - id: "raw"
    resource: "../../raw/2016MNRAS.457.4515R"
    title: "Measuring the dynamical state of Planck SZ-selected clusters: X-ray peak - BCG offset"
    author: "human:rossetti"
    last_modified: "2016-01-01T00:00:00Z"
---

# Rossetti (2016): Measuring the dynamical state of Planck SZ-selected clusters: X-ray peak - BCG offset

## Summary
Rossetti (2016) investigates whether galaxy clusters selected via the Sunyaev-Zeldovich (SZ) effect by Planck differ in dynamical state from clusters selected in X-ray surveys.[^raw] Starting from the 189-cluster PSZ1 cosmology sample (`PSZ1-cosmo`, $S/N > 7$), the author applies a stricter signal-to-noise cut of $S/N > 8$ to construct a representative subsample of 136 clusters and measures the projected offset between the X-ray emission peak and the brightest cluster galaxy (BCG), $D_{X-\mathrm{BCG}}$, for 132 objects using archival Chandra (125 clusters) and XMM-Newton (7 clusters) imaging paired with optical BCG catalogs and NED/2MASS/DSS identifications.[^raw]

The $D_{X-\mathrm{BCG}}$ distribution in the Planck sample is roughly lognormal and skewed toward large separations, with a median of $0.017\,R_{500}$ ($21.5\ \mathrm{kpc}$) and an interquartile range of $0.066\,R_{500}$ ($82.4\ \mathrm{kpc}$).[^raw] Adopting the $D_{X-\mathrm{BCG}} < 0.02\,R_{500}$ threshold for relaxed systems, the Planck sample exhibits a relaxed fraction of $52 \pm 4\%$, significantly lower ($> 3\sigma$) than the $\simeq 74\%$ relaxed fraction found in the X-ray selected HIFLUGCS, MACS, and REXCESS catalogs.[^raw] Two-sample Kolmogorov-Smirnov (KS) and Mann-Whitney-Wilcoxon $U$-tests confirm that the Planck offset distribution differs significantly from X-ray samples even when matching mass and redshift cuts, supporting the interpretation that X-ray surveys suffer from a "cool core bias" whereas SZ selection is less biased toward relaxed systems.[^raw]

## Key Claims & Measurements
- **Representative sample:** Cutting PSZ1-cosmo ($S/N > 7$, 189 clusters) at $S/N > 8$ yields 136 clusters (132 with X-ray peak–BCG offsets); KS tests against the parent PSZ1-cosmo sample give $p_0 = 0.97$ in redshift and $p_0 = 0.82$ in mass.[^raw]
- **Planck offset distribution:** $D_{X-\mathrm{BCG}}$ has a median of $0.017\,R_{500}$ ($21.5\ \mathrm{kpc}$) and an interquartile range (IQR) of $0.066\,R_{500}$ ($82.4\ \mathrm{kpc}$).[^raw]
- **Relaxed fraction in Planck:** Using $D_{X-\mathrm{BCG}} < 0.02\,R_{500}$, 68 of 132 clusters are classified as relaxed, giving a relaxed fraction of $52 \pm 4\%$ (bootstrap error); 50 clusters ($38\%$) exceed the $42\ \mathrm{kpc}$ "extreme merger" threshold.[^raw]
- **Projection-corrected relaxed fraction:** Correcting for line-of-sight projection effects reduces the estimated true relaxed fraction in the Planck sample from $52\%$ to $45\%$.[^raw]
- **Mass and redshift trends:** Splitting at the medians ($z = 0.16$, $M_{500} = 6.4 \times 10^{14}\,M_\odot$) yields relaxed fractions of $64\%$ (low-$z$) vs. $39\%$ (high-$z$, $2.8\sigma$ difference) and $62\%$ (low-mass) vs. $41\%$ (high-mass, $2.5\sigma$ difference), each with $6\%$ uncertainty.[^raw]
- **Comparison with X-ray samples:** The Planck relaxed fraction ($52 \pm 4\%$) is significantly lower than in X-ray selected samples ($\simeq 74\%$): $3.4\sigma$ from HIFLUGCS, $3.7\sigma$ from MACS, and $3.1\sigma$ from REXCESS; KS and MWW $U$-test null-hypothesis probabilities are $< 0.4\%$ against MACS and HIFLUGCS and $2$–$4\%$ against REXCESS.[^raw]
- **Mass/redshift-matched MACS check:** Comparing high-$z$ ($z > 0.16$) and high-mass ($M_{500} > 6.4 \times 10^{14}\,M_\odot$) Planck subsamples against matched MACS subsamples still yields $p_0 < 1\%$, indicating the discrepancy is driven by selection effects rather than mass or redshift coverage.[^raw]
- **HIFLUGCS-unbiased comparison:** In the cool-core-bias-corrected HIFLUGCS-unbiased subsample, the relaxed fraction is $68 \pm 7\%$, lower than full HIFLUGCS but still higher than the Planck sample.[^raw]

## Key Equations & Formalism
- **Relaxed vs. disturbed classification threshold** (following Sanderson et al. 2009):
  $$D_{X-\mathrm{BCG}} < 0.02\,R_{500}$$
  where $D_{X-\mathrm{BCG}}$ is the projected offset between the X-ray emission peak and the BCG position, and $R_{500}$ is the cluster radius corresponding to angular size $\Theta_{500}$ derived from the updated PSZ1 $Y$–$M$ scaling relation.[^raw]
- **Sample selection threshold** applied to the PSZ1-cosmo catalog:
  $$S/N > 8$$
  where $S/N$ is the Planck SZ detection signal-to-noise ratio (tightened from the parent PSZ1-cosmo threshold of $S/N > 7$).[^raw]
- **Assumed flat $\Lambda$CDM cosmology** for distance and physical-scale conversions:
  $$H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}, \quad \Omega_m = 0.3, \quad \Omega_\Lambda = 0.7$$
  used to convert angular offsets into physical units ($\mathrm{kpc}$) and fractions of $R_{500}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $D_{X-\mathrm{BCG}}$ | Projected offset between X-ray peak and BCG (also written $D_{X,BCG}$) | arcsec, kpc, or $R_{500}$ |
| $R_{500}$ | Cluster radius enclosing mean density 500 times critical density | kpc or Mpc |
| $\Theta_{500}$ | Angular radius corresponding to $R_{500}$ | arcmin / arcsec |
| $M_{500}$ | Cluster mass within $R_{500}$ from PSZ1 $Y$–$M$ scaling | $M_\odot$ |
| $S/N$ | Planck SZ detection signal-to-noise ratio | dimensionless |
| $z$ | Cluster redshift | dimensionless |
| $y$ | Comptonization parameter (line-of-sight ICM pressure integral) | dimensionless |
| $\mathrm{IQR}$ | Interquartile range (75th minus 25th percentile) | $R_{500}$ or kpc |
| $p_0$ | Null-hypothesis probability (KS or MWW $U$-test) | dimensionless |
| $H_0, \Omega_m, \Omega_\Lambda$ | Background $\Lambda$CDM cosmological parameters | $70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}, 0.3, 0.7$ |

## Data, Mocks & Tools Used
- [Planck Collaboration / CMB](../entities/planck.md) — PSZ1 cosmology sample (`PSZ1-cosmo`) cut at $S/N > 8$ (136 clusters, 132 measured) and updated PSZ1 $Y$–$M$ masses.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — high-angular-resolution ($< 0.3\ \mathrm{arcsec}$) X-ray imaging used to locate the X-ray peak for 125 clusters.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — archival X-ray imaging used to locate the X-ray peak for 7 clusters without public Chandra data.[^raw]
- [MaxBCG](../entities/maxbcg.md), [redMaPPer cluster finder](../entities/redmapper.md), and **Wen12** (`entities/wen12`, candidate) — optical cluster catalogs cross-matched for BCG positions.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md), [2MASS](../entities/2mass.md), **NED** (`entities/ned`, candidate), and **DSS** (`entities/dss`, candidate) — optical/NIR databases and imaging used to resolve ambiguous BCGs and identify BCGs for 16 clusters outside the SDSS footprint.[^raw]
- **TOPCAT** (`entities/topcat`, candidate) — used to cross-match the Planck sample with literature BCG catalogs.[^raw]

## Entities Mentioned
- [Planck Collaboration / CMB](../entities/planck.md) — PSZ1 and PSZ2 SZ cluster catalogs and cosmology analyses.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — primary X-ray imaging facility for peak determination and SPT/MACS follow-up.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — secondary X-ray imaging facility for 7 clusters.[^raw]
- [ROSAT](../entities/rosat.md) — ROSAT-BCS BCG catalog and parent survey for X-ray comparison samples.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — optical survey footprint for BCG catalogs.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SPT BCG and Chandra cool-core comparison studies.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — ACT BCG catalog used in cross-matching.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — probabilistic optical cluster centering catalog.[^raw]
- [MaxBCG](../entities/maxbcg.md) — optical BCG catalog.[^raw]
- [2MASS](../entities/2mass.md) — near-infrared magnitudes for non-SDSS BCG selection.[^raw]
- **HIFLUGCS** (`entities/hiflugcs`, candidate) — local X-ray flux-limited comparison sample (and its cool-core-unbiased subsample).[^raw]
- **MACS** (`entities/macs`, candidate) — high-mass, $z > 0.1$ X-ray selected comparison sample.[^raw]
- [REXCESS](../entities/rexcess.md) — intermediate X-ray selected comparison sample.[^raw]
- **ACCEPT** (`entities/accept`, candidate) — archival Chandra cluster sample used for BCG cross-matching.[^raw]

## Concepts Covered
- [Miscentering](../concepts/miscentering.md) — uses the projected X-ray peak–BCG offset $D_{X-\mathrm{BCG}}$ as a dynamical-state diagnostic ($< 0.02\,R_{500}$ relaxed vs. $> 0.02\,R_{500}$ disturbed).[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — examines how dynamical state and selection effects (cool-core bias vs. SZ selection) affect cluster count samples and scaling relations.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — compares SZ-selected (`Planck`, `SPT-SZ`) and X-ray-selected (`HIFLUGCS`, `MACS`, `REXCESS`) cluster populations.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — accounts for line-of-sight projection of 3D BCG–X-ray offsets, revising the Planck relaxed fraction from $52\%$ to $45\%$.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — notes that selection biases tied to baryonic core physics alter observed counts relative to theoretical mass-function expectations.[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — central galaxy tracer of the gravitational potential well ("central galaxy paradigm").[^raw]

## Limitations & Caveats
- **Projection effects:** Mergers separating the BCG and X-ray peak mainly along the line of sight yield underestimated $D_{X-\mathrm{BCG}}$, misclassifying disturbed clusters as relaxed and inflating observed relaxed fractions in all samples (projection-corrected Planck relaxed fraction is estimated at $45\%$).[^raw]
- **Heterogeneous BCG catalogs:** Literature BCG positions have varying astrometric accuracy, search apertures (e.g., $5^\prime \times 5^\prime$ in ACCEPT, smaller than $R_{500}$ at low $z$), and selection rules that may underestimate offsets in a few clusters (affecting Planck, MACS, and REXCESS).[^raw]
- **Incomplete X-ray coverage and resolution:** Four of the 136 $S/N > 8$ clusters lacked public Chandra data and were excluded, and 7 clusters used lower-resolution XMM-Newton data (verified not to alter conclusions).[^raw]
- **Indirect cool-core proxy:** $D_{X-\mathrm{BCG}}$ is a dynamical indicator rather than a direct thermodynamic cool-core metric, so translating relaxed fractions to cool-core fractions requires assumptions.[^raw]
- **Residual HIFLUGCS-unbiased offset:** Present data cannot distinguish whether the difference between Planck ($52 \pm 4\%$) and HIFLUGCS-unbiased ($68 \pm 7\%$) arises from mass/redshift differences, incompleteness of the unbiased subset, or an opposite SZ bias toward disturbed systems.[^raw]

## Key Figures
- `boxplot_mass.eps` — mass distribution comparison across cluster samples.[^raw]
- `boxplot_redshift.eps` — redshift distribution comparison across cluster samples.[^raw]
- `planck5_histo_kpc_quartiles_black.eps` — histogram of $D_{X-\mathrm{BCG}}$ in kpc for the Planck sample with quartiles.[^raw]
- `planck5_histo_r500_quartiles_black.eps` — histogram of $D_{X-\mathrm{BCG}}$ in units of $R_{500}$ for the Planck sample with quartiles.[^raw]
- `planck5_vs_HIFLUGCS_cum500.eps` — cumulative $D_{X-\mathrm{BCG}}/R_{500}$ distribution comparing Planck and HIFLUGCS.[^raw]
- `planck5_vs_HIFLUGCS_histo500.eps` — histogram comparison of $D_{X-\mathrm{BCG}}/R_{500}$ between Planck and HIFLUGCS.[^raw]
- `planck5_vs_MACS_cum500.eps` — cumulative $D_{X-\mathrm{BCG}}/R_{500}$ distribution comparing Planck and MACS.[^raw]
- `planck5_vs_MACS_histo500.eps` — histogram comparison of $D_{X-\mathrm{BCG}}/R_{500}$ between Planck and MACS.[^raw]
- `planck5_vs_REXCESS_cum500.eps` — cumulative $D_{X-\mathrm{BCG}}/R_{500}$ distribution comparing Planck and REXCESS.[^raw]
- `planck5_vs_REXCESS_histo500.eps` — histogram comparison of $D_{X-\mathrm{BCG}}/R_{500}$ between Planck and REXCESS.[^raw]

[^raw]: Rossetti, M. (2016). "Measuring the dynamical state of Planck SZ-selected clusters: X-ray peak - BCG offset." 2016MNRAS.457.4515R.
