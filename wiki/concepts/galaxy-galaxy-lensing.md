---
type: Concept
title: "Galaxy-Galaxy Lensing"
description: "Cross-correlation between foreground lens galaxy positions and background source galaxy tangential shear, probing the galaxy-matter connection, halo masses, and cosmological structure growth."
tags: ["observable", "weak-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:27:03Z }
sources:
  - id: "abbott-2022"
    resource: "../sources/abbott-2022.md"
    title: "Dark Energy Survey Year 3 results: Cosmological constraints from galaxy clustering and weak lensing"
    author: "human:abbott-t-m-c"
    last_modified: 2022-01-01T00:00:00Z
  - id: "bigwood-2026"
    resource: "../sources/bigwood-2026.md"
    title: "The kinetic Sunyaev Zeldovich effect as a benchmark for AGN feedback models in hydrodynamical simulations: insights from DESI + ACT"
    author: "human:bigwood-leah"
    last_modified: 2026-01-01T00:00:00Z
  - id: "des-2026a"
    resource: "../sources/des-2026a.md"
    title: "Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing"
    author: "human:des-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "fang-2020a"
    resource: "../sources/fang-2020a.md"
    title: "Beyond Limber: efficient computation of angular power spectra for galaxy clustering and weak lensing"
    author: "human:fang-xiao"
    last_modified: 2020-01-01T00:00:00Z
  - id: "joachimi-2021"
    resource: "../sources/joachimi-2021.md"
    title: "KiDS-1000 methodology: Modelling and inference for joint weak gravitational lensing and spectroscopic galaxy clustering analysis"
    author: "human:joachimi-b"
    last_modified: 2021-01-01T00:00:00Z
  - id: "prat-2018"
    resource: "../sources/prat-2018.md"
    title: "Dark Energy Survey year 1 results: Galaxy-galaxy lensing"
    author: "human:prat-j"
    last_modified: 2018-01-01T00:00:00Z
  - id: "sunseri-2026"
    resource: "../sources/sunseri-2026.md"
    title: "Disentangling the halo: joint model for measurements of the kinetic Sunyaev─Zeldovich effect and galaxy─galaxy lensing"
    author: "human:sunseri-james"
    last_modified: 2026-01-01T00:00:00Z
  - id: "van-uitert-2018"
    resource: "../sources/van-uitert-2018.md"
    title: "KiDS+GAMA: cosmology constraints from a joint analysis of cosmic shear, galaxy-galaxy lensing, and angular clustering"
    author: "human:van-uitert-edo"
    last_modified: 2018-01-01T00:00:00Z
---

# Galaxy-Galaxy Lensing

## Definition
Galaxy-galaxy lensing (GGL) is the weak gravitational lensing cross-correlation between the positions of foreground lens galaxies and the coherent tangential shape distortions (shears) of background source galaxies.[^prat-2018][^van-uitert-2018] By measuring the projected matter distribution around foreground galaxies—either as tangential shear $\gamma_t(\theta)$, excess surface mass density $\Delta\Sigma(R)$, or the projected galaxy-matter power spectrum $P^{\rm gm}$—GGL directly probes the galaxy-matter cross-correlation across halo and large-scale-structure regimes.[^prat-2018][^van-uitert-2018][^sunseri-2026] When combined with galaxy clustering and [Cosmic Shear](../concepts/cosmic-shear.md) in a joint $3\times2\mathrm{pt}$ analysis, GGL breaks degeneracies between galaxy bias and cosmological parameters while self-calibrating observational and astrophysical systematics.[^van-uitert-2018][^abbott-2022][^des-2026a]

## Mathematical Formulation
Galaxy-galaxy lensing is quantified in configuration or Fourier space depending on the survey pipeline and science goal:

- **Tangential shear $\gamma_t(\theta)$:** The azimuthally averaged tangential shear around lens galaxies as a function of angular separation $\theta$, paired with the rotated cross-shear component $\gamma_\times(\theta)$ as a parity-odd null diagnostic.[^prat-2018][^abbott-2022][^des-2026a]
- **Excess surface mass density $\Delta\Sigma(R)$:** The radial [excess surface mass density](../concepts/weak-lensing-deltasigma.md) profile measured in comoving projected separation $R$, used in halo-model and joint baryon-profile fits.[^sunseri-2026]
- **Projected galaxy-matter band-power spectrum $P^{\rm gm}$:** Real-space-integrated band powers derived from correlation functions over multipole bands (e.g., $150 < \ell < 2000$ or $\ell \in [100, 1500]$), paired with the $B$-mode null spectrum $P^{\rm g\times}$ to eliminate survey-mask sensitivity and noise-power subtraction.[^van-uitert-2018][^joachimi-2021]

In $3\times2\mathrm{pt}$ angular power spectrum modeling, exact non-Limber integration can be accelerated by splitting the matter power spectrum into a factorizable linear term and a nonlinear correction:
$$P_{\rm lin}(k, z_1, z_2) = P_{\rm lin}(k, 0) G(z_1) G(z_2), \qquad P_\delta(k, z_1, z_2) = P_{\rm lin}(k, z_1, z_2) + (P_\delta - P_{\rm lin})(k, z_1, z_2)$$
where the linear term factorizes into two 1D FFTLog Hankel transforms ($\mathcal{O}(N \log N)$) plus a single $k$ quadrature, while $(P_\delta - P_{\rm lin})$ is evaluated under the Limber approximation.[^fang-2020a] Joint $3\times2\mathrm{pt}$ analyses commonly summarize large-scale-structure amplitude constraints via $S_8 \equiv \sigma_8 \sqrt{\Omega_{\rm m}/0.3}$.[^van-uitert-2018][^abbott-2022][^des-2026a]

## How It Works
Measuring and modeling GGL combines calibrated foreground lens samples, background weak-lensing shape catalogs, and scale-dependent theoretical templates:

1. **Lens and source selection:** Foreground lenses are selected from imaging or spectroscopic surveys—such as [redMaGiC](../entities/redmagic.md), `MagLim`, and `MagLim++` in [DES](../entities/des.md), [GAMA](../entities/gama.md), [BOSS](../entities/boss.md), **2dFLenS** (`entities/2dflens`, candidate), or [DESI](../entities/desi.md)—and cross-correlated with background source shapes calibrated via pipelines such as [Metacalibration](../entities/metacalibration.md), \textsc{Metadetection}, or **im3shape** (`entities/im3shape`, candidate) in tomographic [Photometric Redshifts](../concepts/photometric-redshifts.md) bins.[^prat-2018][^van-uitert-2018][^joachimi-2021][^abbott-2022][^des-2026a][^bigwood-2026]
2. **Systematics and null validation:** Null tests verify that $\gamma_\times$ is consistent with zero and that $\gamma_t$ is free of significant PSF residual imprints, source signal-to-noise or size splits, and observing-condition dependencies (airmass, seeing, magnitude limit, sky brightness).[^prat-2018] Small-scale geometric shear ratios provide an independent check on mean source redshift distributions and sensitivity to multiplicative shear biases.[^prat-2018][^abbott-2022]
3. **Halo-model and perturbation-theory modeling:** On mildly non-linear scales ($k \lesssim 0.25\,h\,\mathrm{Mpc}^{-1}$), hybrid frameworks pair Galilean-invariant renormalised perturbation theory (gRPT) with `HMCode` / `HMCode2020` halo models for non-linear scales and AGN [Baryonic Feedback](../concepts/baryonic-feedback.md).[^joachimi-2021][^des-2026a] In `3x2pt` likelihoods, applying non-Limber integration to galaxy clustering while retaining the Limber approximation for GGL recovers unbiased cosmology at substantially lower computational cost.[^fang-2020a] In [DES Y3](../entities/des-y3.md), nonlocal $\gamma_t$ contributions are explicitly mitigated, and `MagLim` replaced [redMaGiC](../entities/redmagic.md) after unblinding revealed clustering-lensing amplitude decorrelation in `redMaGiC`.[^abbott-2022]

## Key Points
- **Degeneracy breaking in $3\times2\mathrm{pt}$:** Adding GGL ($P^{\rm gm}$) and angular clustering ($P^{\rm gg}$) to [Cosmic Shear](../concepts/cosmic-shear.md) ($P^{\rm E}$) constrains nuisance parameters (galaxy bias, [Intrinsic Alignments](../concepts/intrinsic-alignments.md), baryonic feedback, and photo-$z$ shifts) up to a factor of two better, shrinking $S_8$ uncertainty by $26\%$ in KiDS+GAMA[^van-uitert-2018] and forecast by $29\%$ in KiDS-1000+BOSS+2dFLenS relative to KiDS+BOSS.[^joachimi-2021]
- **Limber approximation validity:** For simulated [LSST](../entities/rubin-lsst.md) Y1 and [DES Y6](../entities/des-y6.md) $3\times2\mathrm{pt}$ analyses, retaining the Limber approximation for GGL while using non-Limber modeling for galaxy clustering avoids the $\sim 1\sigma$ shifts in $\Omega_{\rm m}$ and $\sigma_8$ seen when Limber is applied to all probes.[^fang-2020a]
- **Sensitivity to baryonic feedback:** Omitting baryons from a GGL-only [Halo Model](../concepts/halo-model.md) fit shifts inferred halo masses of [BOSS](../entities/boss.md) CMASS galaxies by $\sim 20\%$ relative to a joint kSZ+GGL model; baryons suppress $\Delta\Sigma$ from $0\%$ at $10\;\mathrm{Mpc}/h$ to $15\%$ at $R \lesssim 1\;\mathrm{Mpc}/h$ (comoving).[^sunseri-2026]
- **Galaxy-matter cross-correlation coefficient:** Comparing galaxy bias from GGL and galaxy clustering on large scales directly tests the linear $r = 1$ assumption between galaxy and matter density fields.[^prat-2018]

## Measurement & Model Evolution
- **2026 ([DES Y6](../entities/des-y6.md) $3\times2\mathrm{pt}$):** Over $\sim 5,000\,\mathrm{deg}^2$ ($\sim 140$ million \textsc{Metadetection} sources and $\sim 9$ million \textsc{MagLim++} lenses, modeled with `HMCode2020` at $\Theta_{\rm AGN} = 7.7$), $\gamma_t(\theta)$ combined with $\xi_\pm(\theta)$ and $w(\theta)$ yields flat $\Lambda$CDM constraints of $S_8 = 0.789 \pm 0.012$, $\Omega_{\rm m} = 0.333^{+0.023}_{-0.028}$, and $\sigma_8 = 0.751^{+0.034}_{-0.036}$ (linear bias), or $S_8 = 0.789 \pm 0.011$ with nonlinear bias, and $w = -1.12^{+0.26}_{-0.20}$ in $w$CDM—doubling $\Omega_{\rm m}$--$\sigma_8$ constraining power and increasing data-vector SNR by $26\%$ over DES Y3.[^des-2026a]
- **2026 (Joint kSZ + GGL around BOSS CMASS):** Combining [DES Y3](../entities/des-y3.md) and **KiDS-1000** (`entities/kids-1000`, candidate) $\Delta\Sigma$ profiles with [ACT](../entities/act.md) DR5 and [Planck](../entities/planck.md) stacked kSZ profiles via `glasz` (`pyccl` + `Mop-c-GT`) constrains the baryon profile across $0.3\text{--}50\;\mathrm{Mpc}/h$, finding an outer slope $\beta$ shallower than Battaglia et al. (2016) AGN models and feedback closer to [Illustris](../entities/illustris.md) than [IllustrisTNG](../entities/illustristng.md)-300.[^sunseri-2026]
- **2026 (Simulating DESI GGL for kSZ benchmarks):** Joint fits to GGL measurements match simulated stellar-mass-selected galaxy samples in [FLAMINGO](../entities/flamingo.md), **ANTILLES** (`entities/antilles`, candidate), [BAHAMAS](../entities/bahamas.md), **SIMBA** (`entities/simba`, candidate), and **FABLE** (`entities/fable`, candidate) to the mean halo mass and satellite fraction of [DESI](../entities/desi.md) Y1 BGS and LRG targets.[^bigwood-2026]
- **2022 ([DES Y3](../entities/des-y3.md) $3\times2\mathrm{pt}$):** Covering $\sim 3\times$ the DES Y1 area with `MagLim` lenses, $\gamma_t(\theta)$ plus clustering and cosmic shear gives $S_8 = 0.776^{+0.017}_{-0.017}$ and $\Omega_{\mathrm{m}} = 0.339^{+0.032}_{-0.031}$ in $\Lambda$CDM, and $w = -0.98^{+0.32}_{-0.20}$ in $w$CDM, doubling statistical power over DES Y1 *(superseded by [des-2026a](../sources/des-2026a.md))*.[^abbott-2022]
- **2021 (**KiDS-1000** (`entities/kids-1000`, candidate) + [BOSS](../entities/boss.md) + **2dFLenS** (`entities/2dflens`, candidate) methodology):** Introduces gRPT + `HMCode` hybrid modeling, band powers over $\ell \in [100, 1500]$, $>20\,000$-mock covariance validation, and PJ-HPD intervals over $1006\,\mathrm{deg}^2$, keeping weak-lensing systematic bias on $S_8$ within $\le 0.1\sigma$.[^joachimi-2021]
- **2020 (`FFTLog-and-Beyond` non-Limber framework):** Establishes fast $\mathcal{O}(N \log N)$ non-Limber $C_\ell$ computation in `CosmoLike`, demonstrating that GGL can retain the Limber approximation when clustering uses non-Limber integration.[^fang-2020a]
- **2018 ([DES Y1](../entities/des-y1.md) GGL):** Measures $\gamma_t$ over $1321\,\mathrm{deg}^2$ using 660,000 [redMaGiC](../entities/redmagic.md) lenses with 26M [Metacalibration](../entities/metacalibration.md) and 18M **im3shape** (`entities/im3shape`, candidate) sources, establishing null tests and shear-ratio photo-$z$ checks *(superseded by [abbott-2022](../sources/abbott-2022.md) and [des-2026a](../sources/des-2026a.md))*.[^prat-2018]
- **2018 ([KiDS](../entities/kids.md)-450 + [GAMA](../entities/gama.md) $3\times2\mathrm{pt}$):** Extends real-space-integrated band powers ($150 < \ell < 2000$) to $P^{\rm gm}$ and $P^{\rm gg}$ over $\sim 450\,\mathrm{deg}^2$, yielding $S_8 = 0.800_{-0.027}^{+0.029}$ *(methodology superseded by [joachimi-2021](../sources/joachimi-2021.md))*.[^van-uitert-2018]

## Applications
- **Multi-probe $3\times2\mathrm{pt}$ and $4$-probe cosmology:** Combined with [Cosmic Shear](../concepts/cosmic-shear.md) and galaxy clustering (and in DES Y6 with supernovae, [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md), and [Cluster Cosmology](../concepts/cluster-cosmology.md)) to constrain $S_8$, $\Omega_{\rm m}$, $\sigma_8$, and the [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) $w$, and to test consistency with [Planck](../entities/planck.md) CMB predictions ([$S_8$ Tension](../concepts/s8-tension.md)).[^van-uitert-2018][^abbott-2022][^des-2026a]
- **Baryonic feedback and halo gas calibration:** Paired with stacked kSZ profiles from CMB experiments ([ACT](../entities/act.md), [Planck](../entities/planck.md)) to separate dark-matter and gas profiles on $0.3\text{--}50\;\mathrm{Mpc}/h$ scales and benchmark AGN feedback in hydrodynamical simulations.[^sunseri-2026][^bigwood-2026]
- **Halo occupation and sample calibration:** Used to fit mean halo masses and satellite fractions of spectroscopic samples (e.g., [DESI](../entities/desi.md) BGS and LRG) so simulated galaxy selections match observed host halos.[^bigwood-2026]
- **Photo-$z$ and shear calibration validation:** Small-scale GGL shear ratios cross-check tomographic source [Photometric Redshifts](../concepts/photometric-redshifts.md) and probe multiplicative shear calibration biases independently of cosmic shear.[^prat-2018][^abbott-2022]

## Related Concepts
- [Stacked Cluster Weak Lensing Excess Surface Mass Density ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) — Cluster-scale counterpart sharing the $\Delta\Sigma$ and $\gamma_t$ lensing formalism.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Auto-correlation of background galaxy shapes combined with GGL and clustering in $3\times2\mathrm{pt}$ analyses.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN gas expulsion that suppresses $\Delta\Sigma$ at $R \lesssim 1\;\mathrm{Mpc}/h$ and shifts GGL-only halo masses if unmodeled.
- [Halo Model](../concepts/halo-model.md) — Framework used (`HMCode`, `HMCode2020`, `glasz`) to model non-linear GGL and joint kSZ+GGL profiles.
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Astrophysical systematic self-calibrated in joint $3\times2\mathrm{pt}$ GGL+shear+clustering fits.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Source redshift distributions validated by small-scale GGL shear-ratio tests and mode-compressed uncertainties.
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Included alongside non-Limber modeling in $3\times2\mathrm{pt}$ analyses and FFTLog Bessel-derivative evaluations.
- [$S_8$ Tension](../concepts/s8-tension.md) — Cosmological amplitude benchmark constrained by $3\times2\mathrm{pt}$ GGL analyses.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Jackknife, log-normal, and $>20\,000$-mock-validated analytical covariances (including super-sample covariance) required for GGL likelihoods.
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Instrumental shape systematics checked via GGL null tests.
- [Miscentering](../concepts/miscentering.md) — Incorporated when matching simulated galaxy samples to GGL-calibrated host halos for kSZ comparisons.
- [Baryonic Feedback Biases Cosmic Shear](../relationships/baryonic-feedback-biases-cosmic-shear.md) — Related feedback suppression mechanism probed empirically alongside GGL+kSZ.
- [DES Y3 Cross-Correlates ACT](../relationships/des-y3-cross-correlates-act.md) — Survey overlap enabling joint lensing and CMB-derived cross-correlation studies.

## Source History
- [bigwood-2026](../sources/bigwood-2026.md) — Uses joint GGL fits to match halo mass and satellite fraction of [DESI](../entities/desi.md) galaxy samples across hydrodynamical simulations for stacked kSZ benchmarks.
- [des-2026a](../sources/des-2026a.md) — Delivers [DES Y6](../entities/des-y6.md) $3\times2\mathrm{pt}$ ($\gamma_t(\theta)$, $\xi_\pm(\theta)$, $w(\theta)$) constraints ($S_8 = 0.789 \pm 0.012$) and four-probe DES combination.
- [sunseri-2026](../sources/sunseri-2026.md) — Presents the first joint analytic halo-model fit of [DES Y3](../entities/des-y3.md)+**KiDS-1000** (`entities/kids-1000`, candidate) $\Delta\Sigma$ and [ACT](../entities/act.md)+[Planck](../entities/planck.md) kSZ around [BOSS](../entities/boss.md) CMASS galaxies, quantifying $\sim 20\%$ mass shifts and $15\%$ small-scale $\Delta\Sigma$ suppression from baryons.
- [abbott-2022](../sources/abbott-2022.md) — Presents [DES Y3](../entities/des-y3.md) $3\times2\mathrm{pt}$ constraints ($S_8 = 0.776^{+0.017}_{-0.017}$), nonlocal $\gamma_t$ mitigation, and the post-unblinding transition from [redMaGiC](../entities/redmagic.md) to `MagLim`.
- [joachimi-2021](../sources/joachimi-2021.md) — Establishes the hybrid gRPT+`HMCode` band-power modeling, $>20\,000$-mock covariance validation, and inference methodology for **KiDS-1000** (`entities/kids-1000`, candidate) + [BOSS](../entities/boss.md) + **2dFLenS** (`entities/2dflens`, candidate).
- [fang-2020a](../sources/fang-2020a.md) — Introduces `FFTLog-and-Beyond` non-Limber $C_\ell$ computation and shows GGL can retain the Limber approximation in $3\times2\mathrm{pt}$ when clustering uses non-Limber modeling.
- [prat-2018](../sources/prat-2018.md) — Presents [DES Y1](../entities/des-y1.md) $\gamma_t$ measurements over $1321\,\mathrm{deg}^2$, systematics null tests, small-scale shear-ratio photo-$z$ validation, and $r=1$ galaxy-matter cross-correlation tests.
- [van-uitert-2018](../sources/van-uitert-2018.md) — Extends real-space-integrated band-power estimators to $P^{\rm gm}$ and $P^{\rm gg}$ in a joint KiDS-450 + [GAMA](../entities/gama.md) $3\times2\mathrm{pt}$ analysis ($S_8 = 0.800_{-0.027}^{+0.029}$).

[^abbott-2022]: Dark Energy Survey Year 3 results: Cosmological constraints from galaxy clustering and weak lensing. human:abbott-t-m-c. 2022.
[^bigwood-2026]: The kinetic Sunyaev Zeldovich effect as a benchmark for AGN feedback models in hydrodynamical simulations: insights from DESI + ACT. human:bigwood-leah. 2026.
[^des-2026a]: Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing. human:des-collaboration. 2026.
[^fang-2020a]: Beyond Limber: efficient computation of angular power spectra for galaxy clustering and weak lensing. human:fang-xiao. 2020.
[^joachimi-2021]: KiDS-1000 methodology: Modelling and inference for joint weak gravitational lensing and spectroscopic galaxy clustering analysis. human:joachimi-b. 2021.
[^prat-2018]: Dark Energy Survey year 1 results: Galaxy-galaxy lensing. human:prat-j. 2018.
[^sunseri-2026]: Disentangling the halo: joint model for measurements of the kinetic Sunyaev─Zeldovich effect and galaxy─galaxy lensing. human:sunseri-james. 2026.
[^van-uitert-2018]: KiDS+GAMA: cosmology constraints from a joint analysis of cosmic shear, galaxy-galaxy lensing, and angular clustering. human:van-uitert-edo. 2018.
