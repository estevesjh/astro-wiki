---
type: Source
title: "Euclid preparation: LXV. Determining the weak lensing mass accuracy and precision for galaxy clusters"
description: "Quantifies the intrinsic bias, scatter, and systematic error budget of Euclid weak lensing cluster mass measurements using the COMB-CL pipeline on 6155 simulated DEMNUni-Cov clusters."
tags: ["cluster-cosmology", "weak-lensing", "euclid", "author-selection"]
author_selection: true
aliases: ["2025A&A...695A.280E", "2409.02783"]
bibcode: "2025A&A...695A.280E"
arxiv: "2409.02783"
doi: "10.48550/arXiv.2409.02783"
year: 2025
first_author: "Euclid Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:22:47Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025A&A...695A.280E"
sources:
  - id: "raw"
    resource: "../../raw/2025A&A...695A.280E"
    title: "Euclid preparation: LXV. Determining the weak lensing mass accuracy and precision for galaxy clusters"
    author: "human:euclid"
    last_modified: "2025-01-01T00:00:00Z"
---

# Euclid Collaboration (2025): Euclid preparation: LXV. Determining the weak lensing mass accuracy and precision for galaxy clusters

## Summary
This paper characterizes the accuracy (bias) and precision (scatter) of weak lensing (WL) galaxy cluster mass measurements for [Euclid](../entities/euclid.md) using **COMB-CL** (`entities/comb-cl`, candidate), the official Euclid pipeline for cluster WL mass estimation.[^raw] Applying **COMB-CL** (`entities/comb-cl`, candidate) to the **DEMNUni-Cov** (`entities/demnuni-cov`, candidate) $N$-body simulations, the authors analyze 6155 clusters with true mass $M_{\rm sim} > 5 \times 10^{13} \, M_\odot$ ($\log M_{\rm sim} \gtrsim 13.7$) and redshift $z_{\rm d} < 1$.[^raw]

In an ideal scenario without measurement errors—where differences between measured WL mass and true mass arise from shape noise, large-scale structure (LSS), triaxiality, cluster orientation, mergers, and irregular morphology—the study evaluates four mass point-estimators: median, biweight location ($\mathrm{CBI}$), mean, and maximum likelihood ($\mathrm{ML}$).[^raw] The $\mathrm{ML}$ estimator is nearly twice as accurate as the median, $\mathrm{CBI}$, and mean estimators across the full mass range, though its intrinsic scatter is roughly twice as large.[^raw]

Beyond intrinsic scatter and noise, the authors assess key observational and modeling systematics, including photometric redshift (photo-$z$) uncertainties under conservative and non-conservative source selections, cluster detection completeness, miscentering, and redshift uncertainties modeled after [AMICO](../entities/amico.md) and [PZWav](../entities/pzwav.md), survey masks, NFW versus BMO halo density profiles, and uniform versus Gaussian mass priors.[^raw] Under a combined realistic test (AMICO-like clusters, masks, robust photo-$z$ selection, BMO profile, and Gaussian prior), the ensemble average $\mathrm{ML}$ mass bias remains consistent with the ideal LSS + shape-noise baseline, demonstrating that systematic effects can be controlled.[^raw]

## Key Claims & Measurements
- **Sample and detection S/N:** Across 6155 **DEMNUni-Cov** (`entities/demnuni-cov`, candidate) clusters with $M_{\rm sim} > 5 \times 10^{13}\,M_\odot$ and $z_{\rm d} < 1$, only $3.7\,\%$ are recovered with $\mathrm{(S/N)}_{\textsc{wl}} > 3$, predominantly at the sparsely populated high-mass end, in agreement with semi-analytical forecasts.[^raw]
- **Point-estimator dependence (ideal scenario):** Over the full sample, WL masses are biased low on average by $23.5$–$26.7 \pm 1.2\,\%$ for the median, $\mathrm{CBI}$, and mean estimators, compared to $14.6 \pm 1.7\,\%$ for the $\mathrm{ML}$ estimator.[^raw] At low masses, $\langle b_M \rangle \sim -40\,\%$ for the non-ML estimators, whereas $\mathrm{ML}$ maintains $\langle b_M \rangle \gtrsim -20\,\%$ across the full mass range, at the cost of roughly twice the intrinsic scatter.[^raw]
- **High-mass comparison:** At $\log M_{\rm sim} \geq 14.7$, the measured mass bias agrees with results from **The Three Hundred** (`entities/the-three-hundred`, candidate) clusters; over the full Euclid-like mass and redshift range, the bias is three to five times larger than for massive clusters alone, with larger scatter driven by correlated matter and LSS noise.[^raw]
- **Photo-$z$ systematics:** A non-conservative source selection (resembling tomographic WL bins with significant contamination/outliers) biases the lensing signal low by $15\,\%$ and yields an overall $\mathrm{ML}$ mass bias of $\langle b_M \rangle = -33.4 \pm 1.6\,\%$, whereas a robust, conservative photo-$z$ selection recovers the lensing signal and mass with $\langle b_M \rangle = -14.7 \pm 1.9\,\%$.[^raw]
- **Cluster-finder systematics:** Simulating [AMICO](../entities/amico.md) and [PZWav](../entities/pzwav.md) completeness, centroid offsets, and redshift uncertainties produces average relative WL mass changes of $-1.5 \pm 0.3\,\%$ (**AMICO**-like) and $-2.5 \pm 0.3\,\%$ (**PZWav**-like) relative to the true WL mass.[^raw]
- **Survey masks:** Applying survey masks reduces constraining power due to fewer background galaxies, but the resulting WL masses remain consistent with the ideal unmasked scenario.[^raw]
- **Halo density profile (BMO vs. NFW):** Individual WL masses from BMO and NFW fits are consistent on average, but the BMO profile provides a lower reduced $\chi^2$ on averaged lensing profiles and shifts the averaged-profile WL mass higher by $5.1 \pm 1.6\,\%$ relative to NFW.[^raw]
- **Mass priors:** Switching from a uniform prior to a Gaussian mass prior affects the median, $\mathrm{CBI}$, and mean estimators, reducing mass scatter by a factor of two while making the mass bias more severe (higher precision, lower accuracy).[^raw]
- **Combined realistic scenario:** Combining **AMICO**-like detections, survey masks, robust photo-$z$ selection, a BMO profile, and a Gaussian mass prior yields an ensemble average $\mathrm{ML}$ mass bias of $\langle b_M \rangle = -15.5 \pm 2.4\,\%$ ($\langle b_M \rangle = -15.4 \pm 2.5\,\%$ in the section text), consistent with the ideal LSS + shape-noise baseline.[^raw]

## Key Equations & Formalism
- *(Note: Explicit display equations from the body sections were omitted in the provided truncated text; the formalism elements below reflect what appears directly in the available text.)*[^raw]
- **Sample selection threshold:** Clusters in **DEMNUni-Cov** (`entities/demnuni-cov`, candidate) are selected above true mass $M_{\rm sim} > 5 \times 10^{13} \, M_\odot$ ($\log M_{\rm sim} \gtrsim 13.7$) at lens redshifts $z_{\rm d} < 1$, with high-S/N detections defined by $\mathrm{(S/N)}_{\textsc{wl}} > 3$ and massive-end comparisons evaluated at $\log M_{\rm sim} \geq 14.7$.[^raw]
- **Mass bias and estimators:** Mass accuracy is quantified via the ensemble average mass bias $\langle b_M \rangle$ evaluated across four point estimators (median, $\mathrm{CBI}$, mean, and $\mathrm{ML}$) and via linear regression of the WL mass–true mass relation.[^raw]
- **Halo density profile modeling:** Stacked and individual lensing profiles are modeled with NFW and truncated BMO halo density profiles, with goodness-of-fit assessed via reduced $\chi^2$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\rm sim}$ | True simulated halo mass | $M_\odot$ |
| $\log M_{\rm sim}$ | Base-10 logarithm of true simulated halo mass | $\log_{10}(M_{\rm sim}/M_\odot)$ |
| $z_{\rm d}$ | Cluster (lens) redshift | dimensionless |
| $\mathrm{(S/N)}_{\textsc{wl}}$ | Weak lensing signal-to-noise ratio | dimensionless |
| $\langle b_M \rangle$ | Ensemble average weak lensing mass bias | percent ($\%$) |
| $\mathrm{CBI}$ | Biweight location mass point-estimator | mass point estimate |
| $\mathrm{ML}$ | Maximum likelihood mass point-estimator | mass point estimate |
| $\chi^2$ | Goodness-of-fit statistic for averaged lensing profile fits | dimensionless |

## Data, Mocks & Tools Used
- **DEMNUni-Cov** (`entities/demnuni-cov`, candidate) — $N$-body simulations providing 6155 simulated galaxy clusters ($M_{\rm sim} > 5 \times 10^{13}\,M_\odot$, $z_{\rm d} < 1$) with LSS and shape-noise realizations.[^raw]
- **COMB-CL** (`entities/comb-cl`, candidate) — [Euclid](../entities/euclid.md) cluster weak lensing mass measurement pipeline tested throughout the study.[^raw]
- [AMICO](../entities/amico.md) and [PZWav](../entities/pzwav.md) — Euclid cluster detection algorithms whose completeness, centroid offset distributions, and redshift uncertainties are simulated to test selection and miscentering systematics.[^raw]
- **The Three Hundred** (`entities/the-three-hundred`, candidate) — Hydrodynamical/simulated massive cluster sample used as a high-mass ($\log M_{\rm sim} \geq 14.7$) benchmark for mass bias.[^raw]
- **Flagship** (`entities/flagship`, candidate) — Euclid simulation noted for ongoing and future end-to-end cluster WL analyses.[^raw]

## Entities Mentioned
- [Euclid](../entities/euclid.md) — Space mission and galaxy cluster survey for which the WL mass accuracy and precision are calibrated.[^raw]
- **COMB-CL** (`entities/comb-cl`, candidate) — Official Euclid cluster WL mass estimation pipeline.[^raw]
- **DEMNUni-Cov** (`entities/demnuni-cov`, candidate) — $N$-body simulation suite used to construct the 6155-cluster mock dataset.[^raw]
- [AMICO](../entities/amico.md) — Optical cluster detection algorithm in the Euclid pipeline.[^raw]
- [PZWav](../entities/pzwav.md) — Wavelet-based optical cluster detection algorithm in the Euclid pipeline.[^raw]
- **The Three Hundred** (`entities/the-three-hundred`, candidate) — Simulated massive cluster comparison sample.[^raw]
- **Flagship** (`entities/flagship`, candidate) — Euclid mock galaxy catalog for future end-to-end cluster WL testing.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivates accurate and precise WL mass calibration to exploit Euclid cluster counts.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Cluster shear/surface mass density profiles used to infer WL masses.[^raw]
- **Weak Lensing Mass Bias** (`concepts/weak-lensing-mass-bias`, candidate) — Systematic offset $\langle b_M \rangle$ between measured WL mass and true halo mass across estimators and systematics.[^raw]
- [Cluster Miscentering](../concepts/miscentering.md) — Isotropic centroid offsets from **AMICO** and **PZWav** detections that dilute the inner lensing signal.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Impact of the cluster detection selection function on the ensemble-averaged lensing profile in the low-mass regime.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Noise and scatter contributed by correlated matter and LSS along the line of sight.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Mass distribution of the 6155 simulated halos, with $\mathrm{(S/N)}_{\textsc{wl}} > 3$ clusters concentrated at the high-mass end.[^raw]
- [Halo Model](../concepts/halo-model.md) — Modeling of cluster density profiles via NFW and truncated BMO profiles.[^raw]
- **Photometric Redshift Contamination** (`concepts/photometric-redshift-contamination`, candidate) — Source photo-$z$ outliers and contamination under conservative vs. non-conservative selections.[^raw]

## Limitations & Caveats
- Spurious lensing signals from improper shear calibration or blended galaxies are not included; cosmic-shear-calibrated corrections may not apply in the non-linear cluster shear regime, requiring realistic cluster image simulations.[^raw]
- Intrinsic alignments and source galaxy clustering are neglected, though they are noted as subdominant for single-cluster WL mass analyses.[^raw]
- Cluster miscentering is modeled as isotropic, neglecting potential directional correlations between the center proxy and WL shear measurements.[^raw]
- WL mass bias is characterized using point estimates rather than full mass posteriors, which simplifies the treatment of skewed low-$\mathrm{(S/N)}_{\textsc{wl}}$ posteriors.[^raw]
- Halo profile modeling does not include explicit miscentering, concentration, or correlated/infalling matter terms beyond switching from NFW to a truncated BMO profile.[^raw]

## Key Figures
- `SNR_distribution.pdf` — Distribution of weak lensing signal-to-noise ratio $\mathrm{(S/N)}_{\textsc{wl}}$ across the simulated cluster sample.[^raw]
- `SNR_scatter_photoz.pdf` — Impact of photometric redshift uncertainties on $\mathrm{(S/N)}_{\textsc{wl}}$ scatter.[^raw]
- `centroid_offset.pdf` — Centroid offset distribution modeling cluster miscentering for Euclid detection algorithms.[^raw]
- `clusters_distribution.pdf` — Mass and redshift distribution of the simulated **DEMNUni-Cov** (`entities/demnuni-cov`, candidate) cluster sample.[^raw]
- `completeness_histogram.pdf` — Detection completeness of the simulated [Euclid](../entities/euclid.md)-like cluster samples.[^raw]
- `generated_redshift_distribution.pdf` — Simulated redshift distribution of background source galaxies.[^raw]
- `high_mass_total_mass_bias.pdf` — Total WL mass bias in the high-mass regime ($\log M_{\rm sim} \geq 14.7$).[^raw]
- `masks.pdf` — Survey mask geometry applied to the simulated cluster fields.[^raw]
- `mass_bias_point_estimate.pdf` — Comparison of WL mass bias $\langle b_M \rangle$ across the four point estimators (median, $\mathrm{CBI}$, mean, $\mathrm{ML}$).[^raw]
- `mass_bias_systematics.pdf` — WL mass bias across systematic effects (photo-$z$ selection, cluster finders, masks, BMO profile, and mass priors).[^raw]
- `mass_change_systematics.pdf` — Relative change in measured WL mass induced by individual systematic effects.[^raw]
- `photoz_contamination.pdf` — Source photometric redshift contamination under conservative versus non-conservative selections.[^raw]
- `redshift_distribution.pdf` — Redshift distribution of the cluster lens sample ($z_{\rm d} < 1$).[^raw]
- `scatter_point_estimate.pdf` — Intrinsic scatter of WL mass estimates across the four point estimators.[^raw]

[^raw]: Euclid Collaboration (2025). "Euclid preparation: LXV. Determining the weak lensing mass accuracy and precision for galaxy clusters." 2025A&A...695A.280E.
