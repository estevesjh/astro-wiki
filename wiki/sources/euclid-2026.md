---
type: Source
title: "Euclid preparation: CV. CosmoPostProcess: A simulation calibrated framework for weak lensing selection bias in richness-selected galaxy clusters"
description: "Presents CosmoPostProcess, a simulation-based forward-modelling framework calibrated on Flagship2 and Magneticum to quantify and correct weak lensing selection, projection, miscentring, and baryonic biases for Euclid richness-selected galaxy clusters."
tags: ["cluster-cosmology", "selection-bias", "weak-lensing", "euclid", "author-selection"]
author_selection: true
aliases: ["2026A&A...713A.256E", "2605.02723"]
bibcode: "2026A&A...713A.256E"
arxiv: "2605.02723"
doi: "10.48550/arXiv.2605.02723"
year: 2026
first_author: "Euclid Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T13:49:24Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026A&A...713A.256E"
sources:
  - id: "raw"
    resource: "https://arxiv.org/abs/2605.02723"
    title: "Euclid preparation: CV. CosmoPostProcess: A simulation calibrated framework for weak lensing selection bias in richness-selected galaxy clusters"
    author: "human:euclid"
    last_modified: "2026-01-01T00:00:00Z"
---

# Euclid Collaboration (2026): Euclid preparation: CV. CosmoPostProcess: A simulation calibrated framework for weak lensing selection bias in richness-selected galaxy clusters

## Summary

`CosmoPostProcess` is a modular, simulation-based forward-modelling pipeline designed to calibrate weak lensing selection biases for optically selected galaxy clusters in the Euclid survey.[^raw] Taking large-volume $N$-body simulations as input, the framework paints galaxies onto dark matter haloes using a halo-occupation distribution (HOD) calibrated on the Euclid `Flagship2` mock catalogue, emulates the official `RICH-CL` probabilistic richness estimator via a neural network, estimates optical cluster centres from projected galaxy densities, and applies a baryonic profile correction calibrated on the `Magneticum` hydrodynamical simulations.[^raw] By generating richness, lensing, miscentring, and baryonic modifications self-consistently at the particle level within the same simulated realisation, the pipeline delivers per-bin stacked surface-density corrections and associated uncertainties for the Euclid Data Release 1 (DR1) cluster cosmology analysis.[^raw]

Applying `CosmoPostProcess` to high-resolution dark matter simulations from the `PICCOLO` suite (`C0` and `C1` cosmologies), the authors isolate the individual and coupled impacts of line-of-sight projection, miscentring, and baryonic physics across richness and redshift.[^raw] Correlated large-scale structure along the line of sight produces a characteristic $20\text{--}40\%$ enhancement in the stacked surface-density profile around the one-halo to two-halo transition ($R \simeq 1\,h^{-1}\,\mathrm{Mpc}$), while miscentring suppresses the inner profile ($r \lesssim 0.1\text{--}0.5\,h^{-1}\,\mathrm{Mpc}$) and couples non-trivially with baryonic feedback to shape the overall radial selection bias.[^raw]

## Key Claims & Measurements

- **Baryonic validation accuracy:** The baryon-corrected excess surface density agrees with reference hydrodynamical simulations to within $2\%$ across cluster-centric radii $r \in [0.1, 5]\,h^{-1}\,\mathrm{Mpc}$, with baryonic effects alone remaining sub-dominant ($\sim 2\%$) beyond $r \gtrsim 0.3\,h^{-1}\,\mathrm{Mpc}$.[^raw]
- **Projection-induced selection bias:** Physically correlated large-scale structure projected along the line of sight enhances the stacked surface-density profile near the one-halo to two-halo transition, peaking at $R \simeq 1\,h^{-1}\,\mathrm{Mpc}$ with an amplitude of $20\text{--}40\%$; the effect is mild at $z \lesssim 0.7$ (a few percent) and grows substantially at $z \gtrsim 0.7$.[^raw]
- **Mass calibration bias:** Fitting Navarro–Frenk–White (NFW) profiles to stacked lensing signals yields an average mass bias of $b_{\rm mass} \equiv \langle M_{\rm fit} / M_{\rm true} \rangle = 1.22$ for projection-only stacks and $b_{\rm mass} = 0.86$ when miscentring and baryons are included.[^raw]
- **Pure richness-selection bias:** Comparing richness-selected stacks to mass-selected reference samples gives an average selection bias of $\langle b_{\rm sel} \rangle = 1.17$ across the 16 $(z, \lambda)$ bins.[^raw]
- **Richness–density coupling:** In the projection-only `C0` sample, richness fluctuations $\Delta\lambda = \lambda - \lambda_{\rm med}$ correlate positively with logarithmic projected surface-density fluctuations $\ln(\bar{\Sigma}/\bar{\Sigma}_{\rm med})$ averaged over $R \in [0.1, 10]\,h^{-1}\,\mathrm{Mpc}$, with Pearson $r = 0.40$ and Spearman $\rho = 0.34$.[^raw]
- **Cosmological and HOD sensitivity:** Varying cosmological parameters between `PICCOLO` `C0` ($\Omega_{\rm m} = 0.3158$, $\sigma_8 = 0.8102$, $S_8 = 0.831$) and `C1` ($\Omega_{\rm m} = 0.1986$, $\sigma_8 = 0.8590$, $S_8 = 0.699$) shifts the bias amplitude and moves the transition-scale peak outward at lower $\Omega_{\rm m}$, whereas reasonable variations of the mass–richness HOD parameters change the bias by only $1\text{--}2\%$.[^raw]
- **Euclid survey scope:** Euclid VIS and NISP will cover $\sim 14\,000\,\mathrm{deg}^2$ and are expected to detect $\mathcal{O}(10^5)$ galaxy clusters and proto-clusters out to $z \gtrsim 2$.[^raw]

## Key Equations & Formalism

- **Structure-growth parameter $S_8$:**
  $$S_8 \equiv \sigma_8 \sqrt{\frac{\Omega_{\mathrm{m}}}{0.3}}$$
  where $\Omega_{\mathrm{m}}$ is the present-day matter density parameter and $\sigma_8$ is the linear matter power spectrum normalisation at $8\,h^{-1}\,\mathrm{Mpc}$.[^raw]

- **Total mass calibration bias:**
  $$b_{\rm mass} \equiv \left\langle \frac{M_{\rm fit}}{M_{\rm true}}\right\rangle$$
  where $M_{\rm fit}$ is the halo mass recovered from an NFW fit to the stacked lensing profile and $M_{\rm true}$ is the true simulation halo mass.[^raw]

- **Pure richness-selection mass bias:**
  $$b_{\rm sel} \equiv \frac{M_{\rm fit}^{\rm (rich)}}{M_{\rm fit}^{\rm (mass\mbox{-}sel)}}$$
  comparing the fitted mass of the richness-selected cluster stack to that of a mass-matched reference sample.[^raw]

## Table of Notations

| Symbol                | Meaning                                                                                             | Units / Convention             |
| --------------------- | --------------------------------------------------------------------------------------------------- | ------------------------------ |
| $\lambda$             | Cluster optical richness (`RICH-CL` probabilistic membership)                                       | dimensionless                  |
| $\lambda_{\rm obs}$   | Observed optical richness from the forward-modelled pipeline                                        | dimensionless                  |
| $\lambda_{\rm true}$  | Intrinsic cluster richness                                                                          | dimensionless                  |
| $\Delta\lambda$       | Richness deviation from bin median, $\lambda - \lambda_{\rm med}$                                   | dimensionless                  |
| $R$ / $r$             | Projected / cluster-centric radius                                                                  | $h^{-1}\,\mathrm{Mpc}$         |
| $\bar{\Sigma}$        | Projected surface mass density averaged over $R \in [0.1, 10]\,h^{-1}\,\mathrm{Mpc}$                | projected surface mass density |
| $b(R)$                | Scale-dependent lensing selection bias profile                                                      | dimensionless                  |
| $b_{\rm mass}$        | Ratio of NFW-fitted mass to true halo mass, $\langle M_{\rm fit}/M_{\rm true}\rangle$               | dimensionless                  |
| $b_{\rm sel}$         | Pure richness-selection mass bias, $M_{\rm fit}^{\rm (rich)} / M_{\rm fit}^{\rm (mass\mbox{-}sel)}$ | dimensionless                  |
| $\Omega_{\mathrm{m}}$ | Present-day total matter density parameter                                                          | dimensionless                  |
| $\sigma_8$            | RMS linear matter fluctuation amplitude at $8\,h^{-1}\,\mathrm{Mpc}$                                | dimensionless                  |
| $S_8$                 | Lensing structure-growth parameter, $\sigma_8 \sqrt{\Omega_{\mathrm{m}}/0.3}$                       | dimensionless                  |
| $P_{\rm mem}$         | Probabilistic cluster galaxy membership                                                             | dimensionless                  |
| $z$                   | Cluster redshift                                                                                    | dimensionless                  |

## Data, Mocks & Tools Used

- [Euclid](../entities/euclid.md) — Space-based optical/NIR wide survey ($\sim 14\,000\,\mathrm{deg}^2$, VIS + NISP) whose cluster cosmology pipeline `CosmoPostProcess` emulates.[^raw]
- **CosmoPostProcess** (`entities/cosmopostprocess`, candidate) — Forward-modelling pipeline introduced in this paper for richness, miscentring, baryonic, and stacked lensing selection-bias predictions.[^raw]
- **Flagship2** (`entities/flagship2`, candidate) — Official Euclid mock galaxy light-cone simulation used to calibrate the HOD and `RICH-CL` richness emulator.[^raw]
- [Magneticum](../entities/magneticum.md) — Hydrodynamical simulation suite used to calibrate the mass- and redshift-dependent baryonic profile correction.[^raw]
- **PICCOLO** (`entities/piccolo`, candidate) — High-resolution $N$-body simulation suite ($4 \times 2560^3$ particles in a $1290\,h^{-1}\,\mathrm{Mpc}$ box, evolved with `OpenGadget3` from `monofonIC` ICs) used to measure selection bias in `C0` and `C1` cosmologies.[^raw]
- [PZWav](../entities/pzwav.md) — Adaptive tomographic wavelet cluster finder adopted by Euclid and used as the baseline cluster catalogue case study.[^raw]
- [AMICO](../entities/amico.md) — Matched-filter cluster finder adopted alongside `PZWav` in the Euclid pipeline.[^raw]
- **RICH-CL** (`entities/rich-cl`, candidate) — Official Euclid probabilistic membership richness estimator emulated by `CosmoPostProcess`.[^raw]

## Entities Mentioned

- [Euclid](../entities/euclid.md) — Primary target wide-field galaxy cluster survey.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Cited for optical cluster cosmology and selection-bias lessons.[^raw]
- [DES Year 1](../entities/des-y1.md) — Cited for the initial tension with *Planck* resolved via forward-modelled selection.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB reference cosmology ($S_8$ comparison and `PICCOLO` `C0` baseline).[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Joint DES+SPT cluster abundance constraints informing the `PICCOLO` cosmology grid.[^raw]
- **Flagship2** (`entities/flagship2`, candidate) — Calibration mock catalogue.[^raw]
- [Magneticum](../entities/magneticum.md) — Hydrodynamical calibration suite.[^raw]
- **PICCOLO** (`entities/piccolo`, candidate) — Large-volume $N$-body simulation suite.[^raw]
- **OpenGadget3** (`entities/opengadget3`, candidate) — TreePM gravity solver used to run `PICCOLO`.[^raw]
- [monofonIC](../entities/monofonic.md) — Initial conditions generator (3LPT at $z_{\rm init}=24$) for `PICCOLO`.[^raw]
- [PZWav](../entities/pzwav.md) — Euclid wavelet cluster finder.[^raw]
- [AMICO](../entities/amico.md) — Euclid matched-filter cluster finder.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological parameter inference from cluster counts and weak lensing mass calibration.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Probabilistic optical richness (`RICH-CL`) used as the Euclid cluster mass proxy.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Stacked cluster weak lensing profiles used to calibrate halo masses.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Scale-, richness-, and redshift-dependent bias $b_{\rm sel}$ and $b(R\,|\,\lambda)$ of richness-selected samples.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Correlated line-of-sight structure boosting stacked density profiles around $R \simeq 1\,h^{-1}\,\mathrm{Mpc}$.[^raw]
- [Cluster Miscentering](../concepts/miscentering.md) — Substructure-informed optical centre offsets suppressing inner lensing profiles and coupling with richness.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Mapping between optical richness and halo mass, including scatter $P(\lambda_{\rm obs}\,|\,\lambda_{\rm true})$ and HOD sensitivity.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Cluster abundance sensitivity to $\Omega_{\rm m}$ and $\sigma_8$.[^raw]
- [Halo Model](../concepts/halo-model.md) — One-halo to two-halo transition regime where projection selection bias peaks.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Context from DES Y1 vs. *Planck* resolved by accounting for optical selection bias.[^raw]
- **Baryonic Effects** (`concepts/baryonic-effects`, candidate) — Hydrodynamically calibrated modification of inner halo profiles and its interplay with miscentring.[^raw]
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Galaxy-painting prescription calibrated on `Flagship2`.[^raw]
- **Simulation-Based Inference (SBI)** (`concepts/simulation-based-inference`, candidate) — Future likelihood-free inference enabled by the modular particle-level forward model.[^raw]

## Limitations & Caveats

- Only the probabilistic membership `RICH-CL` richness definition is modelled; Euclid's alternative red-sequence-based richness estimate (expected to be less sensitive to projection effects) is not included.[^raw]
- Only two `PICCOLO` cosmologies (`C0` and `C1`) are analysed in detail; a full emulator over the extended 21-cosmology grid is deferred to future DR1 work.[^raw]
- The empirical cluster-finder selection function (purity and completeness truncations at the catalogue level) is not yet applied and must be combined with the forward model for Euclid DR1.[^raw]
- Baryonic corrections are calibrated on a single hydrodynamical suite (`Magneticum`); sampling multiple feedback models and incorporating full photometric-redshift and source-selection systematics remain planned extensions.[^raw]
- Residual statistical uncertainty of the individual $P_{\rm mem}$ neural-network emulator is assumed subdominant relative to HOD, baryonic, and miscentring variations.[^raw]

## Key Figures

- `C0_van_conditional_density_meanband.pdf` — Conditional probability density $P[\ln(\bar{\Sigma}/\bar{\Sigma}_{\rm med})\,|\,\Delta\lambda]$ for the projection-only `C0` sample, showing Pearson $r=0.40$ and Spearman $\rho=0.34$.[^raw]
- `Fs2_vs_cosmopostprocess.pdf` — Comparison between `Flagship2` and `CosmoPostProcess` observables (detailed caption in truncated section).[^raw]
- `Miscentering_separation_polar_panel_readable.pdf` — Polar distribution of miscentring separations (detailed caption in truncated section).[^raw]
- `FigA1_C0_misbar_orientation.pdf` — Orientation dependence of miscentring and baryonic effects in `C0` (detailed caption in truncated section).[^raw]
- `T_vs_theta_pos_log.pdf` — Angular/radial diagnostic plot from the forward model (detailed caption in truncated section).[^raw]
- `ax2_newstyle_exact_old_framing.pdf` — Auxiliary profile comparison figure (detailed caption in truncated section).[^raw]
- `combined_panels_swapped_spaced.pdf` — Multi-panel profile summary figure (detailed caption in truncated section).[^raw]
- `delta_sigma_massbins_components_sim_vs_model.pdf` — Excess surface density $\Delta\Sigma$ components across mass bins comparing simulation and model (detailed caption in truncated section).[^raw]
- `fig9_components_3panel_C0_C1_HOD_singleLegend_lambda60_90_z0p7_1p0.pdf` — Three-panel comparison of selection-bias components for `C0`, `C1`, and HOD variations at $\lambda \in [60, 90]$ and $z \in [0.7, 1.0]$ (detailed caption in truncated section).[^raw]
- `hist_fbkg.pdf` — Histogram of background fraction $f_{\rm bkg}$ (detailed caption in truncated section).[^raw]
- `mis_bar_mass_richness_unpercolated.pdf` — Miscentring and baryonic effects across mass and richness for unpercolated systems (detailed caption in truncated section).[^raw]
- `module_display.pdf` — Schematic overview of the `CosmoPostProcess` pipeline modules (detailed caption in truncated section).[^raw]
- `paper_C0_C1_comparison_lambda60_90.pdf` — Comparison of selection bias between `C0` and `C1` cosmologies at $\lambda \in [60, 90]$ (detailed caption in truncated section).[^raw]
- `paper_C0_systematics.pdf` — Systematic budget and component breakdown for `C0` (detailed caption in truncated section).[^raw]
- `paper_C0_vs_HOD_vertical_lambda60_90_subset.pdf` — Comparison of `C0` baseline against HOD variations at $\lambda \in [60, 90]$ (detailed caption in truncated section).[^raw]

[^raw]: Euclid Collaboration (2026). "Euclid preparation: CV. CosmoPostProcess: A simulation calibrated framework for weak lensing selection bias in richness-selected galaxy clusters." 2026A&A...713A.256E.
