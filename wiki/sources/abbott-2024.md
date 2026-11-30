---
type: Source
title: "Dark Energy Survey: A 2.1% measurement of the angular baryonic acoustic oscillation scale at redshift <inline-formula><mml:math display='inline'><mml:mrow><mml:msub><mml:mrow><mml:mi>z</mml:mi></mml:mrow><mml:mrow><mml:mi>eff</mml:mi></mml:mrow></mml:msub><mml:mo>=</mml:mo><mml:mn>0.85</mml:mn></mml:mrow></mml:math></inline-formula> from the final dataset"
description: "Consensus 2.1% measurement of the angular BAO distance scale D_M(z_eff)/r_d = 19.51 +/- 0.41 at z_eff = 0.85 from nearly 16 million galaxies over 4,273 deg^2 in the completed six-year Dark Energy Survey (DES Y6)."
tags: ["cosmology", "baryon-acoustic-oscillations", "des-y6"]
aliases: ["2024PhRvD.110f3515A", "2402.10696"]
bibcode: "2024PhRvD.110f3515A"
arxiv: "2402.10696"
doi: "10.1103/PhysRevD.110.063515"
year: 2024
first_author: "Abbott, T. M. C."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:15:35Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024PhRvD.110f3515A"
sources:
  - id: "raw"
    resource: "../../raw/2024PhRvD.110f3515A"
    title: "Dark Energy Survey: A 2.1% measurement of the angular baryonic acoustic oscillation scale at redshift <inline-formula><mml:math display='inline'><mml:mrow><mml:msub><mml:mrow><mml:mi>z</mml:mi></mml:mrow><mml:mrow><mml:mi>eff</mml:mi></mml:mrow></mml:msub><mml:mo>=</mml:mo><mml:mn>0.85</mml:mn></mml:mrow></mml:math></inline-formula> from the final dataset"
    author: "human:abbott"
    last_modified: "2024-01-01T00:00:00Z"
---

# Abbott (2024): Dark Energy Survey: A 2.1% measurement of the angular baryonic acoustic oscillation scale at redshift <inline-formula><mml:math display='inline'><mml:mrow><mml:msub><mml:mrow><mml:mi>z</mml:mi></mml:mrow><mml:mrow><mml:mi>eff</mml:mi></mml:mrow></mml:msub><mml:mo>=</mml:mo><mml:mn>0.85</mml:mn></mml:mrow></mml:math></inline-formula> from the final dataset

## Summary
This paper presents the measurement of the angular diameter distance scale using the Baryonic Acoustic Oscillation (BAO) feature in galaxy clustering from the completed Dark Energy Survey (DES), spanning six years (Y6, 2013–2019) of observations.[^raw] The analysis uses the DES Y6 BAO galaxy sample, which is optimized for BAO measurements over $0.6 < z < 1.2$ with an effective redshift $z_{\rm eff} = 0.85$, split into six tomographic redshift bins and comprising nearly 16 million galaxies across $4{,}273\ \mathrm{deg}^2$.[^raw]

The BAO shift parameter $\alpha = (D_M / r_d) / (D_M / r_d)_{\rm Planck}$ is measured independently with three clustering estimators—the Angular Correlation Function (ACF), Angular Power Spectrum (APS), and Projected Correlation Function (PCF)—yielding a consensus constraint of $\alpha = 0.957 \pm 0.020$ (including systematic errors) and $D_M(z_{\rm eff})/r_d = 19.51 \pm 0.41$ at 68.3% confidence.[^raw] Relative to the best-fit Planck $\Lambda$CDM prediction, the measured angular BAO scale is 4.3% ($2.1\sigma$) smaller, representing the most precise angular BAO measurement at $z > 0.75$ from any survey and the most precise BAO measurement at any redshift from photometric surveys to date.[^raw] The measurement was conducted blinded to the BAO scale and validated against analysis choices, tomographic bin removal, template cosmology, covariance, and redshift distribution ($n(z)$) variations using mock catalogs.[^raw]

## Key Claims & Measurements
- **Sample specifications:** Nearly 16 million galaxies over $4{,}273\ \mathrm{deg}^2$ in $0.6 < z < 1.2$, divided into 6 tomographic bins at effective redshift $z_{\rm eff} = 0.85$.[^raw]
- **Consensus BAO measurement:** $\alpha = 0.957 \pm 0.020$ (including systematic errors) and $D_M(z_{\rm eff})/r_d = 19.51 \pm 0.41$ (68.3% confidence interval).[^raw]
- **Individual estimator measurements:**
  - Angular Correlation Function (ACF): $\alpha = 0.952 \pm 0.023$.[^raw]
  - Angular Power Spectrum (APS): $\alpha = 0.962 \pm 0.022$.[^raw]
  - Projected Correlation Function (PCF): $\alpha = 0.955 \pm 0.020$.[^raw]
- **Comparison with Planck $\Lambda$CDM:** The consensus angular BAO scale is 4.3% and $2.1\sigma$ below the Planck $\Lambda$CDM prediction.[^raw]
- **Precision benchmark:** Most precise angular BAO measurement at $z > 0.75$ from any survey, and most precise BAO measurement at any redshift from photometric surveys to date.[^raw]
- **Pre-unblinding robustness ($\Delta\alpha = 10^2(\alpha - \alpha_{\rm fiducial})$ under Planck setup):**
  - Template cosmology variation shifts $\alpha$ by $+0.17\%$ (ACF), $-0.49\%$ (APS), and $+0.33\%$ (PCF).[^raw]
  - Covariance variation shifts $\alpha$ by $-0.42\%$ (ACF), $-0.11\%$ (APS), and $-0.12\%$ (PCF).[^raw]
  - Redshift distribution ($n(z)\ z_{\rm MC} - \mathrm{fid}$) variation shifts $\alpha$ by $-0.42\%$ (ACF), $-0.20\%$ (APS), and $-0.29\%$ (PCF).[^raw]
  - Removing individual or grouped tomographic bins generally stays within the 90%–95% mock intervals; the only flagged $\Delta\alpha$ threshold exceedance is APS `Bins 13456` ($1.66\%$ vs. 90% mock upper bound $1.55\%$, within the 95% bound of $2.26\%$).[^raw]

## Key Equations & Formalism
- **BAO shift parameter:**
  $$\alpha = \frac{D_M / r_d}{(D_M / r_d)_{\rm Planck}}$$
  where $D_M$ is the comoving angular diameter distance, $r_d$ is the sound horizon scale at the drag epoch, and $(D_M/r_d)_{\rm Planck}$ is the fiducial Planck $\Lambda$CDM prediction.[^raw]
- **Consensus distance-to-sound-horizon constraint:**
  $$\frac{D_M(z_{\rm eff})}{r_d} = 19.51 \pm 0.41$$
  evaluated at the effective redshift $z_{\rm eff} = 0.85$ (68.3% confidence interval).[^raw]
- **Pre-unblinding BAO shift and uncertainty diagnostics:**
  $$\Delta \alpha = 10^2 (\alpha - \alpha_{\rm fiducial}), \qquad \frac{\Delta \sigma}{\sigma} = 100 \frac{\sigma - \sigma_{\rm All\ Bins}}{\sigma_{\rm All\ Bins}}$$
  used to quantify percentage shifts in the best-fit $\alpha$ and its uncertainty $\sigma_\alpha$ relative to the fiducial all-bins analysis.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z_{\rm eff}$ | Effective redshift of the DES Y6 BAO sample ($0.85$) | dimensionless |
| $D_M(z)$ | Comoving angular diameter distance | $\mathrm{Mpc}$ (in ratio $D_M/r_d$) |
| $r_d$ | Sound horizon scale at the drag epoch | $\mathrm{Mpc}$ (in ratio $D_M/r_d$) |
| $\alpha$ | BAO shift parameter relative to Planck $\Lambda$CDM | dimensionless |
| $\alpha_{\rm fiducial}$ | Best-fit BAO shift parameter in the fiducial all-bins analysis | dimensionless |
| $\sigma_\alpha$ | Estimated uncertainty on $\alpha$ | dimensionless |
| $n(z)$ | True galaxy redshift distribution | $\mathrm{deg}^{-2}$ / normalized density |
| $b_{\rm mocks}, b_{\rm pl,data}$ | Galaxy bias assumed in mock-like and data-like (Planck) setups | dimensionless |
| $\sigma_8$ | Amplitude of matter fluctuations | dimensionless |
| $\Omega_m$ | Cosmic matter density parameter | dimensionless |
| $w$ | Dark energy equation-of-state parameter | dimensionless |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 6](../entities/des-y6.md) — Completed 6-year (2013–2019) photometric galaxy survey providing the Y6 BAO sample ($\sim 16$ million galaxies over $4{,}273\ \mathrm{deg}^2$, $0.6 < z < 1.2$).[^raw]
- **MICE simulation** (`entities/mice`, candidate) — Cosmology and mock galaxy catalogs (`mock-like` setup) used to calibrate pre-unblinding pass/fail intervals for $\Delta\alpha$ and $\Delta\sigma_\alpha$.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Reference $\Lambda$CDM cosmology used for the fiducial BAO template and $\alpha$ normalization.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Stage-III photometric galaxy survey conducting the analysis.[^raw]
- [DES Year 6](../entities/des-y6.md) — Final six-year dataset analyzed in this work.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Reference $\Lambda$CDM model against which the BAO scale is compared.[^raw]
- **MICE simulation** (`entities/mice`, candidate) — Reference cosmology and mock suite for pre-unblinding validation.[^raw]

## Concepts Covered
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Standard ruler measured via ACF, APS, and PCF at $z_{\rm eff} = 0.85$.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Six tomographic redshift bins over $0.6 < z < 1.2$ and $n(z)$ sensitivity tests.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Cosmological context of DES galaxy clustering and expansion-history constraints.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Sensitivity of $\alpha$ to alternative covariance choices in pre-unblinding tests.[^raw]
- **Galaxy Clustering** (`concepts/galaxy-clustering`, candidate) — Primary cosmological probe used via angular, harmonic, and projected 2-point statistics.[^raw]

## Limitations & Caveats
- Removing the lowest-redshift bin (`Bins 13456`) in the APS estimator yields $\Delta\alpha = +1.66\%$, slightly exceeding the 90% mock boundary ($1.55\%$) though remaining inside the 95% boundary ($2.26\%$).[^raw]
- Removing the highest-redshift bin (`Bins 12345`) produces negative percentage changes in $\sigma_\alpha$ relative to all bins for ACF ($-3.08\%$, outside the 97% mock lower bound $-1.97\%$) and APS ($-7.72\%$, outside the 90% mock lower bound $-4.89\%$), though no strict pre-unblinding pass/fail criterion was imposed on $\sigma_\alpha$.[^raw]
- Note: The middle sections of the paper (methodology details, systematic error budget derivation, and full cosmological interpretation) were truncated in the provided raw excerpt; only the title, abstract, introduction opening, and pre-unblinding test appendix tables were available.[^raw]

## Key Figures
- `preunblinding_tests.pdf` — Pre-unblinding consistency tests on the data under the Planck setup (referenced in Section `\autoref{sec:blindtest}`).[^raw]
- `preunblinding_tests_2.pdf` — Additional pre-unblinding consistency tests on the data under the Planck setup (referenced in Section `\autoref{sec:blindtest}`).[^raw]
- `ACF_data.pdf` — Available in the raw figure directory (caption/details not present in the provided excerpt).
- `APS-data_y6.pdf` — Available in the raw figure directory (caption/details not present in the provided excerpt).
- `baofit_onezbin_y6.pdf` — Available in the raw figure directory (caption/details not present in the provided excerpt).
- `final_mask.png` — Available in the raw figure directory (caption/details not present in the provided excerpt).
- `ladder.pdf` — Available in the raw figure directory (caption/details not present in the provided excerpt).
- `likelihood_data_AVG.pdf` — Available in the raw figure directory (caption/details not present in the provided excerpt).
- `mocks.pdf` — Available in the raw figure directory (caption/details not present in the provided excerpt).
- `nz.pdf` — Available in the raw figure directory (caption/details not present in the provided excerpt).
- `robustness.pdf` — Available in the raw figure directory (caption/details not present in the provided excerpt).
- `robustness.png` — Available in the raw figure directory (caption/details not present in the provided excerpt).
- `xip_bestfit_Nz1.pdf` — Available in the raw figure directory (caption/details not present in the provided excerpt).
- `xip_bestfit_Nz6.pdf` — Available in the raw figure directory (caption/details not present in the provided excerpt).

[^raw]: Abbott, T. M. C. (2024). "Dark Energy Survey: A 2.1% measurement of the angular baryonic acoustic oscillation scale at redshift <inline-formula><mml:math display='inline'><mml:mrow><mml:msub><mml:mrow><mml:mi>z</mml:mi></mml:mrow><mml:mrow><mml:mi>eff</mml:mi></mml:mrow></mml:msub><mml:mo>=</mml:mo><mml:mn>0.85</mml:mn></mml:mrow></mml:math></inline-formula> from the final dataset." 2024PhRvD.110f3515A.
