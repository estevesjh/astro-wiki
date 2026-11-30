---
type: Source
title: "Robust weak-lensing mass calibration of Planck galaxy clusters"
description: "Compares Planck Sunyaev-Zel'dovich cluster masses against Weighing the Giants weak-lensing masses for up to 38 clusters, finding a lower mass ratio (1-b ≈ 0.69-0.70) that alleviates the Planck CMB-cluster tension."
tags: ["cluster-cosmology", "weak-lensing", "mass-calibration", "author-selection"]
author_selection: true
aliases: ["2014MNRAS.443.1973V", "1402.2670"]
bibcode: "2014MNRAS.443.1973V"
arxiv: "1402.2670"
doi: "10.1093/mnras/stu1423"
year: 2014
first_author: "von der Linden, Anja"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:14:17Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014MNRAS.443.1973V"
sources:
  - id: "raw"
    resource: "../../raw/2014MNRAS.443.1973V"
    title: "Robust weak-lensing mass calibration of Planck galaxy clusters"
    author: "human:von-der-linden"
    last_modified: "2014-01-01T00:00:00Z"
---

# von der Linden (2014): Robust weak-lensing mass calibration of Planck galaxy clusters

## Summary
This paper investigates the tension between cosmological constraints derived from [Planck Collaboration / CMB](../entities/planck.md) Sunyaev-Zel'dovich (SZ) galaxy cluster counts and those from Cosmic Microwave Background (CMB) temperature anisotropies by testing the absolute calibration of the Planck cluster mass estimates.[^raw] Using weak-lensing mass measurements ($M_{500}$) from the **Weighing the Giants (WtG)** (`entities/weighing-the-giants`, candidate) project—which targets 51 massive, X-ray-selected clusters from the [ROSAT All-Sky Survey (RASS)](../entities/rass.md)—the authors compare WtG masses against Planck masses for 38 clusters in common, including 22 clusters in the Planck cluster cosmology sample.[^raw]

Assuming the WtG weak-lensing masses are unbiased on average (to a systematic precision of 7 per cent across the 51-cluster ensemble), the authors find an average mass ratio of $\langle M_{Planck}/M_{\rm WtG} \rangle = 0.688 \pm 0.072$ for the 22 cosmology clusters and $0.698 \pm 0.062$ for all 38 overlapping clusters.[^raw] These values are $\sim 1.6\sigma$ below the fiducial hydrostatic mass bias $(1-b) \equiv 0.8$ assumed by Planck, indicating that Planck underestimates true cluster masses by 5--25 per cent on average and removing the need to invoke large neutrino masses to reconcile Planck cluster counts with CMB anisotropies.[^raw] The authors also report modest (95 per cent confidence) evidence for a mass-dependent bias, which they attribute in part to temperature-dependent X-ray calibration offsets between [XMM-Newton](../entities/xmm-newton.md) and [Chandra X-ray Observatory](../entities/chandra.md) at high cluster temperatures.[^raw]

## Key Claims & Measurements
- **Average mass ratio (Planck cosmology sample, 22 clusters):** $\beta_{\rm cos} = \langle M_{Planck}/M_{\rm WtG} \rangle = 0.688^{+0.056}_{-0.050}\,{\rm (stat)} \pm 0.049\,{\rm (syst)}$ (combined uncertainty $\pm 0.072$), which is $\sim 1.6\sigma$ lower than Planck's default $(1-b) = 0.8$.[^raw]
- **Average mass ratio (all overlapping clusters, 38 clusters):** $\beta_{\rm all} = \langle M_{Planck}/M_{\rm WtG} \rangle = 0.698^{+0.039}_{-0.037}\,{\rm (stat)} \pm 0.049\,{\rm (syst)}$ (combined uncertainty $\pm 0.062$).[^raw]
- **Implication for Planck mass bias and $\sigma_8$ tension:** Identifying $\beta = (1-b)$ implies Planck cluster masses underestimate true masses by 5--25 per cent on average, with more than half of the WtG $\beta$ probability distribution lying outside Planck's marginalized range $0.7 < (1-b) < 1.0$; adopting the WtG calibration raises the cluster-inferred $\sigma_8$ and eliminates the need for $\Sigma m_\nu = (0.58 \pm 0.20)\,\mathrm{eV}$ (or $0.40 \pm 0.21\,\mathrm{eV}$ when marginalizing over $0.7 < 1-b < 1.0$).[^raw]
- **Mass-dependent bias (22 cosmology clusters):** Bayesian linear regression gives a power-law slope of $0.76^{+0.39}_{-0.20}$ and normalization $0.697^{+0.077}_{-0.095}$ at $10^{15}\,M_\odot$, with a slope $\ge 1$ in 24 per cent of Monte Carlo samples ($\sim 1\sigma$ significance).[^raw]
- **Mass-dependent bias (all 38 clusters):** Including 16 additional clusters extends the mass baseline and yields a slope of $0.68^{+0.15}_{-0.11}$ and normalization $0.699^{+0.059}_{-0.060}$ at $10^{15}\,M_\odot$; the slope is less than unity at 95 per cent confidence (only 4.9 per cent of Monte Carlo samples have slope $\ge 1$, or 1.7 per cent under unweighted bootstrap regression giving $0.69^{+0.11}_{-0.08}$).[^raw]
- **WtG weak-lensing precision:** Across the 51-cluster WtG sample, ensemble mean masses achieve 7 per cent systematic precision (8 per cent including statistical uncertainties), with single-cluster total scatter of $\sim 30$ per cent ($\sim 20$ per cent intrinsic from triaxiality, substructure, and line-of-sight projections, plus shape noise).[^raw]
- **X-ray temperature calibration origin:** For massive clusters ($kT \ge 5\,\mathrm{keV}$), [XMM-Newton](../entities/xmm-newton.md) temperatures are $\sim 20$ per cent lower than [Chandra X-ray Observatory](../entities/chandra.md) values, translating via $M \propto T^{3/2}$ to $\sim 30$ per cent lower $M_{500}$ estimates at $\sim 6\,\mathrm{keV}$.[^raw]

## Key Equations & Formalism
- **Mean mass calibration ratio (22 cosmology clusters):**
  $$\beta_{\rm cos} = \left< \frac{M_{Planck}}{M_{\rm WtG}} \right> = 0.688^{+0.056}_{-0.050} \,{\rm (stat)} \pm 0.049\, {\rm (syst)}$$
  where $M_{Planck}$ is the Planck SZ $M_{500}$ estimate calibrated via XMM-Newton hydrostatic masses, $M_{\rm WtG}$ is the weak-lensing $M_{500}$ estimate, and $\beta = (1-b) = \langle M_{Planck}/M_{\rm true} \rangle$ under the assumption that $M_{\rm WtG}$ is unbiased on average.[^raw]
- **Mean mass calibration ratio (all 38 overlapping clusters):**
  $$\beta_{\rm all} = 0.698^{+0.039}_{-0.037} \,{\rm (stat)} \pm 0.049\, {\rm (syst)}$$
  where the statistical error reflects bootstrap resampling (incorporating triaxiality scatter) and the systematic error captures the WtG weak-lensing calibration budget.[^raw]
- **Power-law mass relation (22 cosmology clusters):**
  $$\left( \frac{M_{Planck}}{10^{15} M_{\odot}} \right) = \left( 0.697^{+0.077}_{-0.095} \right) \times \left( \frac{M_{\rm WtG}}{10^{15} M_{\odot}} \right)^{0.76^{+0.39}_{-0.20}}$$
  derived by fitting $\log(M_{\rm WtG})$ as a function of $\log(M_{Planck})$ using Bayesian linear regression accounting for errors in both variables and intrinsic scatter.[^raw]
- **Power-law mass relation (all 38 clusters):**
  $$\left( \frac{M_{Planck}}{10^{15} M_{\odot}} \right) = \left( 0.699^{+0.059}_{-0.060} \right) \times \left( \frac{M_{\rm WtG}}{10^{15} M_{\odot}} \right)^{0.68^{+0.15}_{-0.11}}$$
  establishing modest (95 per cent confidence) evidence for a mass-dependent bias with slope $< 1$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500}$ | Mass enclosed within $r_{500}$ | $M_\odot$ (spherical overdensity $500\,\rho_{\rm crit}(z)$) |
| $r_{500}$ | Cluster radius enclosing $500\,\rho_{\rm crit}(z)$ | Mpc |
| $M_{Planck}$ | Planck SZ cluster mass estimate ($M_{500}$) | $M_\odot$ |
| $M_{\rm WtG}$ | Weighing the Giants weak-lensing mass estimate ($M_{500}$) | $M_\odot$ |
| $M_{\rm true}$ | True cluster mass | $M_\odot$ |
| $1-b$ | Planck mass bias parameter $\langle M_{Planck}/M_{\rm true} \rangle$ | dimensionless |
| $\beta_{\rm cos}$ | Mean ratio $\langle M_{Planck}/M_{\rm WtG} \rangle$ for 22 cosmology clusters | dimensionless |
| $\beta_{\rm all}$ | Mean ratio $\langle M_{Planck}/M_{\rm WtG} \rangle$ for all 38 common clusters | dimensionless |
| $c$ | NFW halo concentration parameter (fixed at $c=4$) | dimensionless |
| $\sigma_8$ | Amplitude of linear matter power spectrum at $8\,h^{-1}\,\mathrm{Mpc}$ | dimensionless |
| $\Sigma m_\nu$ | Sum of neutrino species masses | eV |
| $kT$ | Intracluster medium X-ray temperature | keV |
| $\Omega_{\rm m}$ | Present-day matter density parameter (assumed $0.3$) | dimensionless |
| $h$ | Dimensionless Hubble parameter $H_0 / (100\,\mathrm{km/s/Mpc})$ (assumed $0.7$) | dimensionless |

## Data, Mocks & Tools Used
- [Planck Collaboration / CMB](../entities/planck.md) — Provided the SZ-selected cluster catalog (`Planck13_29`) and $M_{500}$ mass estimates used in the Planck cluster count cosmology analysis (`Planck13_20`).[^raw]
- **Weighing the Giants (WtG)** (`entities/weighing-the-giants`, candidate) — Provided weak-lensing $M_{500}$ mass measurements for 51 RASS-selected clusters (27 with 5-filter photometric redshifts calibrating color-cut masses for the full sample), with 38 overlapping Planck.[^raw]
- [Subaru Telescope](../entities/subaru.md) — Optical imaging used for WtG weak-lensing shear measurements.[^raw]
- [Canada-France-Hawaii Telescope (CFHT)](../entities/cfht.md) — MegaPrime/MegaCam optical imaging used in the WtG survey.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray imaging used to determine cluster centroids for NFW shear profile fitting and to benchmark X-ray temperature calibrations.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Provided hydrostatic mass estimates for 20 relaxed clusters used to calibrate the Planck SZ mass proxy.[^raw]
- **STEP 1 and 2** (`entities/step`, candidate) — Shear Testing Programme simulations used to calibrate Subaru weak-lensing shear measurements.[^raw]

## Entities Mentioned
- [Planck Collaboration / CMB](../entities/planck.md) — SZ cluster catalog, hydrostatic-calibrated $M_{500}$ masses, and CMB anisotropy constraints
- **Weighing the Giants (WtG)** (`entities/weighing-the-giants`, candidate) — Weak-lensing cluster mass calibration project (51 RASS clusters)
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory underlying Planck's hydrostatic mass calibration
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray centroids for WtG NFW fits and high-$kT$ temperature comparison
- [ROSAT All-Sky Survey (RASS)](../entities/rass.md) — Parent X-ray survey from which the 51 WtG clusters were selected
- [Subaru Telescope](../entities/subaru.md) — Ground-based optical weak-lensing imaging
- [Canada-France-Hawaii Telescope (CFHT)](../entities/cfht.md) — MegaPrime/MegaCam optical imaging
- **STEP 1 and 2** (`entities/step`, candidate) — Shear calibration simulations
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Referenced for BAO constraints combined with Planck CMB
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Referenced for high-multipole CMB temperature anisotropy constraints
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Referenced for high-multipole CMB temperature anisotropy constraints
- [WMAP](../entities/wmap.md) — Referenced for low-multipole CMB polarization constraints
- [Hubble Space Telescope (HST)](../entities/hst.md) — Acknowledged for supporting program HST-AR-12654.01-A

## Concepts Covered
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Demonstrates how absolute cluster mass calibration directly governs $\sigma_8$ and neutrino mass constraints from SZ cluster counts
- [Joint optical + SZ / X-ray mass calibration](../concepts/multiwavelength-calibration.md) — Uses weak-lensing $M_{500}$ to calibrate Planck SZ masses (themselves calibrated via XMM-Newton X-ray hydrostatic masses)
- [S_8 / sigma_8 cosmological tension across probes](../concepts/s8-tension.md) — Shows that a lower $(1-b) \approx 0.69$ reconciles Planck SZ cluster counts with Planck CMB temperature anisotropies
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Quantifies $(1-b) = \langle M_{Planck}/M_{\rm true} \rangle$ and discusses non-thermal pressure support plus X-ray temperature calibration offsets
- **Weak-Lensing Mass Calibration** (`concepts/weak-lensing-mass-calibration`, candidate) — NFW profile fitting over 0.75--3 Mpc with fixed $c=4$, photometric redshift likelihoods, and STEP shear calibration

## Limitations & Caveats
- **Assumption of unbiased WtG mean masses:** The interpretation $\beta = (1-b)$ relies on WtG weak-lensing masses being unbiased on average to within the quoted 7 per cent systematic budget.[^raw]
- **Fixed NFW concentration ($c=4$):** Shear profiles are fit over $0.75$--$3\,\mathrm{Mpc}$ assuming a spherically symmetric NFW profile with fixed $c=4$, though the inner radial cut makes $M_{500}$ largely insensitive to concentration shifts.[^raw]
- **Overdensity radius coupling:** Because $M_{500}$ is defined within $r_{500}$ rather than a fixed physical radius, any systematic bias in mass propagates into $r_{500}$ and amplifies the apparent mass offset.[^raw]
- **Single-cluster scatter and sample size:** Individual weak-lensing mass estimates carry $\sim 30$ per cent scatter (triaxiality, substructure, line-of-sight projections, and shape noise), limiting the precision of the 22-cluster cosmology overlap to $\sim 10$ per cent and yielding only $1\sigma$ (22 clusters) to $2\sigma$ / 95 per cent confidence (38 clusters) on the mass-dependent slope.[^raw]
- **X-ray selection of WtG:** While X-ray luminosity selection is largely insensitive to triaxiality and orientation along the line of sight, it is sensitive to the presence or absence of cool cores.[^raw]

## Key Figures
- `masses_compare_planck_M500_ratio_cos.pdf` — Ratio $M_{Planck}/M_{\rm WtG}$ versus $M_{Planck}$ for the 22 Planck cosmology clusters (solid symbols) and 16 additional Planck catalog clusters (open symbols), compared against unity, $(1-b)=0.8$, and the best-fit ratio with $1\sigma$ and $2\sigma$ intervals.[^raw]
- `masses_compare_planck_M500.pdf` — Direct comparison of $M_{500}$ from Planck versus WtG weak lensing for all 38 common clusters, showing the best-fit Bayesian linear regression power-law relation and $1\sigma$/$2\sigma$ confidence bands.[^raw]

[^raw]: von der Linden, Anja (2014). "Robust weak-lensing mass calibration of Planck galaxy clusters." 2014MNRAS.443.1973V.
