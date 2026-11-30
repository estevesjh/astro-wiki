---
type: Source
title: "Detection of CMB-Cluster Lensing using Polarization Data from SPTpol"
description: "Reports the first detection of CMB-cluster lensing in polarization data by stacking rotated SPTpol Stokes Q and U maps at the locations of DES redMaPPer galaxy clusters."
tags: ["cluster-cosmology", "cmb-lensing", "polarization", "author-selection"]
author_selection: true
aliases: ["2019PhRvL.123r1301R", "1907.08605"]
bibcode: "2019PhRvL.123r1301R"
arxiv: "1907.08605"
doi: "10.48550/arXiv.1907.08605"
year: 2019
first_author: "Raghunathan, S."
journal: "Phys. Rev. L"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:18:10Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019PhRvL.123r1301R"
sources:
  - id: "raw"
    resource: "../../raw/2019PhRvL.123r1301R"
    title: "Detection of CMB-Cluster Lensing using Polarization Data from SPTpol"
    author: "human:raghunathan"
    last_modified: "2019-01-01T00:00:00Z"
---

# Raghunathan (2019): Detection of CMB-Cluster Lensing using Polarization Data from SPTpol

## Summary
This paper presents the first detection of the cosmic microwave background (CMB)-cluster lensing signal using polarization-only data, measured with the [SPTpol](../entities/sptpol.md) survey at the locations of galaxy clusters selected from the [Dark Energy Survey (DES)](../entities/des.md) using the [redMaPPer](../entities/redmapper.md) cluster-finding algorithm.[^raw] By stacking rotated, background-subtracted Stokes $Q$ and $U$ cutouts around clusters in two richness-selected samples ($\lambda \ge 10$ and $\lambda \ge 20$), the authors recover the characteristic CMB-cluster lensing dipole signal and constrain the weighted mean virial mass $M_{\mathrm{vir}}$ of the cluster samples.[^raw]

The recovered polarization lensing mass constraints agree within $1.3\text{--}1.5\sigma$ with both DES optical weak-lensing measurements and previous SPTpol temperature-based CMB-cluster lensing results (after converting [Cluster Richness](../concepts/cluster-richness.md) to mass via the respective [Mass-Richness Relation](../concepts/mass-richness-relation.md) calibrations).[^raw] Null tests performed by differencing the $Q$ and $U$ signals ($Q - U$) and by stacking random sky locations return results consistent with zero mass, and separate mass estimates from $Q$ and $U$ confirm that neither polarization component dominates the signal.[^raw] Because astrophysical foregrounds such as thermal Sunyaev-Zel'dovich (tSZ) emission and point sources are largely unpolarized, polarization-based CMB-cluster lensing provides a cleaner path to mass calibration for next-generation CMB experiments such as [CMB-S4](../entities/cmb-s4.md) and [SPT-3G](../entities/spt-3g.md).[^raw]

## Key Claims & Measurements
- **First polarization detection of CMB-cluster lensing:** The no-lensing hypothesis is disfavored for both the $\lambda \ge 10$ and $\lambda \ge 20$ DES [redMaPPer](../entities/redmapper.md) cluster samples in [SPTpol](../entities/sptpol.md) polarization data, in agreement with expectations from 25 simulated realizations (exact detection $\sigma$ and mass values are stored in unexpanded LaTeX macros in the provided source excerpt).[^raw]
- **Agreement with DES weak lensing and SPTpol temperature:** The recovered polarization lensing masses are within $1.3\text{--}1.5\sigma$ of both DES optical weak-lensing mass estimates and SPTpol temperature-based lensing measurements.[^raw]
- **Two-halo contribution:** Including the two-halo convergence term $\kappa_{\mathrm{2h}}$ in the lensing model lowers the inferred mass relative to a one-halo-only model; ignoring $\kappa_{\mathrm{2h}}$ shifts the recovered lensing mass higher by $9\%$.[^raw]
- **Systematic error budget:** Systematic uncertainties in the pipeline are assessed to have a combined error budget of $2\%$ ($0.22\sigma$) for a sample containing $10\times$ more clusters, indicating that the smaller sample in this work is dominated by statistical errors.[^raw]
- **Null and consistency tests:** Separate mass estimates from Stokes $Q$ and $U$ alone, a ($Q - U$) difference null test, and a random-location stack all confirm consistency with the lensing signal and $M_{\mathrm{vir}} = 0$ under the null hypotheses.[^raw]
- **Foreground resilience in polarization:** Point sources in CMB maps have a measured fractional polarization of $\sim 3\%$ with random polarization angles (causing negligible lensing bias), while polarized SZ emission is expected to be two orders of magnitude smaller than the cluster lensing signal.[^raw]

## Key Equations & Formalism
- *Note on truncated source text:* The middle sections of the paper containing the explicit CMB-cluster lensing estimator and likelihood equations were truncated in the provided excerpt. Only the mathematical quantities and filtering relations explicitly present in the excerpt are recorded below.[^raw]
- **Sample selection cuts:** Clusters are analyzed in two richness-thresholded samples:
  $$\lambda \ge 10 \quad \text{and} \quad \lambda \ge 20$$
  where $\lambda$ is the [redMaPPer](../entities/redmapper.md) optical richness.[^raw]
- **Visual-only Wiener and low-pass filtering:** For visual illustration of the rotated $Q$ and $U$ stacks (`stacked_QU_sptpoldata.pdf`), a Wiener filter is applied by replacing the signal spectrum $C_\ell$ with the power spectrum of the $QU$ lensing dipole signal, scaling the noise power spectrum $N_\ell$ by $\sqrt{N_{\mathrm{clus}}}$ in the stack, and applying a low-pass filter at $\ell \le 4000$ (this filter is not used in the quantitative likelihood analysis).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Optical cluster richness from redMaPPer | dimensionless |
| $Q, U$ | Stokes linear polarization parameters (rotated in cluster stack) | CMB temperature units |
| $M_{\mathrm{vir}}$ | Virial cluster lensing mass | mass units |
| $\kappa_{\mathrm{2h}}$ | Two-halo convergence contribution to cluster lensing | dimensionless |
| $C_\ell$ | Angular power spectrum of the $QU$ lensing dipole signal (visual filter) | $\mu\mathrm{K}^2$ |
| $N_\ell$ | Noise angular power spectrum (scaled by $\sqrt{N_{\mathrm{clus}}}$ in visual stack) | $\mu\mathrm{K}^2$ |
| $\ell$ | Multipole moment (low-pass cut $\ell \le 4000$ for visual stacks) | dimensionless |
| $N_{\mathrm{clus}}$ | Number of stacked clusters | dimensionless |

## Data, Mocks & Tools Used
- [SPTpol](../entities/sptpol.md) — CMB polarization ($Q$ and $U$) maps used to stack cutouts at cluster locations and measure the CMB-cluster lensing dipole.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Optical imaging survey providing the galaxy cluster catalog and weak-lensing mass comparison.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder used to select the $\lambda \ge 10$ and $\lambda \ge 20$ DES cluster samples.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann code acknowledged for cosmological computations.[^raw]
- **NERSC** (`entities/nersc`, candidate) — National Energy Research Scientific Computing Center resources used for computation.[^raw]

## Entities Mentioned
- [SPTpol](../entities/sptpol.md) — Primary CMB polarization survey providing the $Q$ and $U$ data.
- [Dark Energy Survey (DES)](../entities/des.md) — Optical survey providing the cluster sample and weak-lensing reference masses.
- [redMaPPer](../entities/redmapper.md) — Cluster-finding algorithm defining the $\lambda \ge 10$ and $\lambda \ge 20$ samples.
- [CAMB](../entities/camb.md) — Cosmological software package used in the analysis.
- [CMB-S4](../entities/cmb-s4.md) — Next-generation CMB survey expected to achieve high-precision polarization lensing mass constraints.
- [SPT-3G](../entities/spt-3g.md) — Third-generation South Pole Telescope receiver for future polarization lensing measurements.

## Concepts Covered
- **CMB-Cluster Lensing** (`concepts/cmb-cluster-lensing`, candidate) — Gravitational lensing of polarized CMB $Q$ and $U$ maps by galaxy clusters to measure cluster masses.
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ used to define the $\lambda \ge 10$ and $\lambda \ge 20$ cluster samples.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Scaling relation used to convert richness into mass for comparison with DES weak lensing and SPTpol temperature results.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Optical weak-lensing mass calibration from DES used as the benchmark comparison.
- [Halo Model](../concepts/halo-model.md) — Two-halo convergence term $\kappa_{\mathrm{2h}}$ included in the cluster lensing mass model.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Cross-probe comparison of CMB-polarization lensing, CMB-temperature lensing, and optical weak-lensing cluster masses.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological context motivating foreground-clean cluster mass calibration for future surveys.

## Limitations & Caveats
- The measurement is dominated by statistical uncertainties due to the limited cluster sample size in the [SPTpol](../entities/sptpol.md) footprint, whereas systematic errors are estimated at $2\%$ ($0.22\sigma$) even for a $10\times$ larger sample.[^raw]
- The exact numerical mass constraints and detection significances are encoded as LaTeX macros whose definitions were truncated from the provided source excerpt.[^raw]
- Optimal comparison of this stacked polarization estimator against other CMB-cluster lensing estimators and extension to temperature data (which requires joint modeling of the thermal SZ signal and cluster-correlated foregrounds) are deferred to future work.[^raw]

## Key Figures
- `sptpol_QU_results.pdf` — Lensing mass constraints for the DES redMaPPer clusters from SPTpol polarization-only data: top panel shows 25 individual simulation likelihoods and their combined likelihood against the DES weak-lensing mass; bottom panel shows the stacked SPTpol posterior alongside the DES weak-lensing band, SPTpol temperature band, and ($Q - U$) null test.[^raw]
- `stacked_QU_noisep1ukam_10000clusters.pdf` — Low-noise ($0.1\,\mu\mathrm{K\text{-}arcmin}$) simulation illustration of the stacked $Q$ and $U$ cluster lensing dipole for 10,000 clusters (referenced in text for comparison with the noisier SPTpol data stack).[^raw]
- `stacked_QU_sptpoldata.pdf` — Rotated, background-subtracted $Q$ and $U$ stacks from the SPTpol data showing the cluster lensing dipole signals, Wiener-filtered and low-pass filtered below $\ell \le 4000$ for visual illustration.[^raw]

[^raw]: Raghunathan, S. (2019). "Detection of CMB-Cluster Lensing using Polarization Data from SPTpol." 2019PhRvL.123r1301R.
