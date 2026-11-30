---
type: Source
title: "The FLAMINGO project: exploring the X-ray-cosmic-shear cross-correlation as a probe of large-scale structure"
description: "Uses full-sky lightcones from the FLAMINGO cosmological hydrodynamical simulations to model the diffuse soft X-ray-cosmic-shear cross-correlation, assess degeneracies between cosmology, baryonic feedback, and unresolved AGN, and test feedback models against ROSAT-DES-Y3 measurements."
tags: ["baryonic-feedback", "cosmic-shear", "x-ray-cross-correlation"]
aliases: ["2026MNRAS.552g1746M", "2602.02484"]
bibcode: "2026MNRAS.552g1746M"
arxiv: "2602.02484"
doi: "10.48550/arXiv.2602.02484"
year: 2026
first_author: "McDonald, William"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:18:50Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026MNRAS.552g1746M"
sources:
  - id: "raw"
    resource: "../../raw/2026MNRAS.552g1746M"
    title: "The FLAMINGO project: exploring the X-ray-cosmic-shear cross-correlation as a probe of large-scale structure"
    author: "human:mcdonald"
    last_modified: "2026-01-01T00:00:00Z"
---

# McDonald (2026): The FLAMINGO project: exploring the X-ray-cosmic-shear cross-correlation as a probe of large-scale structure

## Summary

This paper presents the first comparison between self-consistent cosmological hydrodynamical simulations and the observed cross-correlation of diffuse soft X-ray emission and cosmic shear, using full-sky lightcones from the [FLAMINGO](../entities/flamingo.md) simulation suite (`L1_m9` $(1~\mathrm{Gpc})^3$ volume at intermediate resolution) and comparing against the [ROSAT](../entities/rosat.md) all-sky survey ([RASS](../entities/rass.md)) and [DES-Y3](../entities/des-y3.md) cross-correlation measured by Ferreira et al. (2024, F24).[^raw] Using a 2D map-based approach over multipoles $30 < \ell < 2048$, the author decomposes the simulated X-ray–cosmic-shear cross-correlation by gas redshift and halo mass, and systematically explores its sensitivity to cosmological parameter variations (including summed neutrino mass $\Sigma m_\nu$ and a low-$S_8$ lensing cosmology `LS8`), baryonic feedback prescriptions (thermal vs. jet AGN feedback, stellar feedback, and calibrated cluster gas fractions $f_{\mathrm{gas}}$), and simulation box size and resolution.[^raw]

A central focus of the study is quantifying contamination from X-ray emission of Active Galactic Nuclei (AGN) unresolved by [ROSAT](../entities/rosat.md), modelled both directly from FLAMINGO black hole particles ('base' AGN) and via an abundance-matching ($\Delta\mathrm{AM}$) prescription constrained to observed quasar luminosity functions.[^raw] The fiducial FLAMINGO model—calibrated to pre-[eROSITA](../entities/erosita.md) cluster gas fractions—agrees with the F24 [ROSAT](../entities/rosat.md)–[DES-Y3](../entities/des-y3.md) measurement, whereas models with weaker feedback (`fgas+2σ`) and models with the extreme feedback (`fgas-8σ`) favoured by recent kinetic Sunyaev-Zel'dovich (kSZ) and optically selected [eROSITA](../entities/erosita.md) cluster stacking measurements are both incompatible with the observed X-ray–cosmic-shear cross-correlation.[^raw]

## Key Claims & Measurements

- **Dominant halo mass and redshift origin:** Hot gas within $R_{200\mathrm{c}}$ of haloes accounts for $90\text{--}97\%$ of the predicted X-ray–cosmic-shear cross-correlation across $30 < \ell < 2048$.[^raw] Haloes with $10^{14} \leq M_{200\mathrm{c}}/\mathrm{M}_\odot \leq 10^{15}$ dominate the signal; haloes with $M_{200\mathrm{c}} \sim 10^{14}~\mathrm{M}_\odot$ dominate at all angular scales, $M_{200\mathrm{c}} \geq 10^{15}~\mathrm{M}_\odot$ haloes are significant at $\ell < 250$, haloes with $M_{200\mathrm{c}} < 10^{13.5}~\mathrm{M}_\odot$ contribute $\lesssim 5\%$, and hot gas at $z \gtrsim 0.5$ is inconsequential.[^raw]
- **Cosmology vs. feedback degeneracy:** Varying cosmology (increasing $\Sigma m_\nu$ to $0.24~\mathrm{eV}$ or $0.48~\mathrm{eV}$, or adopting the `LS8` cosmology with $S_8 = 0.766$ vs. fiducial `D3A` $S_8 = 0.815$ and `Planck` $S_8 = 0.833$) or varying baryonic feedback strength suppresses or boosts the cross-correlation nearly independently of angular scale across $30 < \ell < 2048$, making their effects largely degenerate.[^raw] Switching from thermal to kinetic jet-like AGN feedback has a $\lesssim 10\%$ effect (slightly elevated at $30 < \ell < 75$ and $1720 \lesssim \ell < 2048$).[^raw]
- **Box size and resolution convergence:** The predicted cross-correlations are converged with simulation box size (cosmic variance is $\leq 20\%$ and decreases with $\ell$), but not with mass resolution: an order-of-magnitude change in mass resolution shifts the cross-correlation by $\approx 15\%$ due to imperfect subgrid recalibration and thermodynamic profile differences at fixed gas fraction.[^raw]
- **Agreement of fiducial FLAMINGO with F24 (no unresolved AGN):** Assuming negligible unresolved AGN contamination, the fiducial `L1_m9` FLAMINGO model agrees with the F24 [ROSAT](../entities/rosat.md)–[DES-Y3](../entities/des-y3.md) measurements at the $1.1\sigma$ level, while all other cluster gas fraction variations (`fgas±2σ`, `fgas-4σ`, `fgas-8σ`, and `LS8_fgas-8σ`) are discrepant by $> 3.3\sigma$.[^raw]
- **Impact of unresolved AGN (base and AM models):** Unresolved AGN boost the X-ray–cosmic-shear cross-correlation across all angular scales considered.[^raw] Including unresolved AGN via the FLAMINGO base black hole particles or abundance matching (AM) leaves `fgas-2σ` offset from F24 by $3.6\sigma$ and $3.1\sigma$, respectively, while `fgas-4σ`, `fgas-8σ`, and `LS8_fgas-8σ` remain discrepant by $\geq 6.7\sigma$, $11.0\sigma$, and $14.7\sigma$, respectively.[^raw]
- **Perturbed abundance-matching scatter ($\Delta\mathrm{AM}$):** Reducing the intrinsic scatter in the black hole luminosity–halo maximum circular velocity relation boosts the unresolved AGN contribution and can reconcile moderately stronger feedback (`fgas-2σ`, consistent with X-GAP scaling relations from Seppi et al. 2026) with F24 to the $0.9\sigma$ level.[^raw] However, weaker feedback (`fgas+2σ`) remains excluded at $\geq 4.5\sigma$, and extreme feedback (`fgas-4σ`, `fgas-8σ`, `LS8_fgas-8σ`) cannot be reconciled with F24 within the $\Delta\mathrm{AM}$ model.[^raw]

## Key Equations & Formalism

- **Structure-growth parameter $S_8$:**
  $$S_8 = \sigma_8 \sqrt{\frac{\Omega_{\mathrm{m}}}{0.3}}$$
  where $\Omega_{\mathrm{m}}$ is the present-day matter density parameter and $\sigma_8$ is the RMS linear matter density fluctuation averaged over spheres of radius $8~h^{-1}~\mathrm{Mpc}$ extrapolated to $z=0$.[^raw] (Detailed 2D map-based cross-power spectrum estimators and abundance-matching equations appear in the intermediate methods sections not included in the provided text excerpt.)[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Lensing amplitude parameter ($\sigma_8\sqrt{\Omega_{\mathrm{m}}/0.3}$) | dimensionless |
| $\sigma_8$ | Linear matter fluctuation amplitude in $8~h^{-1}~\mathrm{Mpc}$ spheres at $z=0$ | dimensionless |
| $\Omega_{\mathrm{m}}$ | Present-day total matter density parameter | dimensionless |
| $\Omega_{\mathrm{CDM}}$ | Present-day cold dark matter density parameter | dimensionless |
| $\Sigma m_\nu$ | Sum of neutrino masses | $\mathrm{eV}$ |
| $M_{200\mathrm{c}}$ | Halo mass within $R_{200\mathrm{c}}$ | $\mathrm{M}_\odot$ |
| $R_{200\mathrm{c}}$ | Radius enclosing mean density $200\rho_{\mathrm{c}}$ | $\mathrm{Mpc}$ |
| $M_{500\mathrm{c}}$ | Halo mass within $R_{500\mathrm{c}}$ | $\mathrm{M}_\odot$ |
| $R_{500\mathrm{c}}$ | Radius enclosing mean density $500\rho_{\mathrm{c}}$ | $\mathrm{Mpc}$ |
| $f_{\mathrm{gas}}$ | Cluster gas mass fraction at $R_{500\mathrm{c}}$ | dimensionless |
| $M_*$ | Galaxy stellar mass | $\mathrm{M}_\odot$ |
| $\ell$ | Angular multipole | dimensionless |
| $z$ | Redshift | dimensionless |

## Data, Mocks & Tools Used

- [FLAMINGO](../entities/flamingo.md) — `L1_m9` $(1~\mathrm{Gpc})^3$ hydrodynamical and gravity-only simulations and full-sky lightcones, including `D3A`, `Planck`, `PlanckNu0p24Fix`, `PlanckNu0p48Fix`, and `LS8` cosmologies and `fgas` / jet-feedback variations.[^raw]
- [DES-Y3](../entities/des-y3.md) — Dark Energy Survey Year 3 cosmic shear data (cross-correlated with ROSAT in F24 and used to set the fiducial `D3A` cosmology).[^raw]
- [ROSAT](../entities/rosat.md) / [RASS](../entities/rass.md) — ROSAT All-Sky Survey diffuse soft X-ray maps used in the F24 cross-correlation measurement and matched in synthetic FLAMINGO X-ray maps.[^raw]
- [SWIFT](../entities/swift.md) — Open-source cosmological hydrodynamical simulation code using the **SPHENIX** (`entities/sphenix`, candidate) SPH scheme and $\delta f$ massive neutrino particles.[^raw]
- [monofonIC](../entities/monofonic.md) — Initial conditions generator for FLAMINGO.[^raw]
- **LightconeIO** (`entities/lightconeio`, candidate) — Public numerical package used to construct individual X-ray maps and decompose FLAMINGO particle lightcones.[^raw]

## Entities Mentioned

- [FLAMINGO](../entities/flamingo.md) — Primary cosmological hydrodynamical simulation suite analysed.[^raw]
- [DES-Y3](../entities/des-y3.md) — Cosmic shear dataset for the F24 cross-correlation and `D3A` fiducial cosmology.[^raw]
- [ROSAT](../entities/rosat.md) / [RASS](../entities/rass.md) — All-sky soft X-ray survey providing the observed X-ray map in F24.[^raw]
- [eROSITA](../entities/erosita.md) — All-sky X-ray survey (eRASS1 / SRG) whose optically selected cluster stacks suggest stronger feedback and whose upcoming cross-correlations will improve constraints.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory for the **X-GAP** (`entities/x-gap`, candidate) group sample.[^raw]
- [Planck](../entities/planck.md) — CMB experiment defining the `Planck` cosmology and neutrino-mass variants.[^raw]
- [BOSS](../entities/boss.md) — Spectroscopic galaxy survey (DR12) referenced in `LS8` consistency tests.[^raw]
- [HSC](../entities/hsc.md) — Weak-lensing survey referenced in `LS8` consistency tests.[^raw]
- [KiDS](../entities/kids.md) — Weak-lensing survey (KiDS-1000) referenced in `LS8` consistency tests.[^raw]
- [Euclid](../entities/euclid.md) — Stage-IV survey highlighted for future X-ray–cosmic-shear joint analyses with eROSITA.[^raw]
- [BAHAMAS](../entities/bahamas.md) and **FABLE** (`entities/fable`, candidate) — Earlier hydrodynamical simulation suites calibrated on cluster gas fractions.[^raw]

## Concepts Covered

- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN (thermal and kinetic jet) and stellar feedback suppressing cluster gas fractions and matter power.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak gravitational lensing shear field cross-correlated with diffuse soft X-ray emission.[^raw]
- [Halo Model](../concepts/halo-model.md) — Theoretical framework previously used for X-ray auto- and cross-spectra, contrasted here with self-consistent hydrodynamical lightcones.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Degeneracy between low-$S_8$ (`LS8`, $S_8 = 0.766$) cosmology and stronger baryonic feedback in the X-ray–cosmic-shear cross-correlation.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Constraints on gas fractions and matter distribution from group/cluster scales ($10^{14} \leq M_{200\mathrm{c}}/\mathrm{M}_\odot \leq 10^{15}$).[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — $z=0$ galaxy stellar mass function used alongside $f_{\mathrm{gas}}$ to calibrate FLAMINGO subgrid physics.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — Referenced in prior X-ray–tSZ–CMB lensing cross-correlation studies.[^raw]

## Limitations & Caveats

- **Degeneracy between cosmology and baryonic physics:** Variations in cosmology (such as $\Sigma m_\nu$ or $S_8$) and baryonic feedback produce nearly scale-independent shifts across $30 < \ell < 2048$, limiting the ability of X-ray–cosmic-shear alone to break this degeneracy.[^raw]
- **Resolution non-convergence:** The simulated cross-correlation is not converged with mass resolution ($\approx 15\%$ shift for an order-of-magnitude mass resolution change) due to imperfect subgrid recalibration and thermodynamic profile differences at fixed gas fraction.[^raw]
- **Unresolved AGN modelling uncertainty:** Contamination from unresolved AGN significantly boosts the cross-correlation at all scales; reconciling moderately stronger feedback (`fgas-2σ`) with F24 depends on the assumed scatter in the black hole luminosity–halo maximum circular velocity relation within the $\Delta\mathrm{AM}$ model.[^raw]
- **ROSAT sensitivity and angular resolution:** The F24 measurement is limited by ROSAT's angular resolution, redshift depth, and point-source masking, motivating future analyses with eROSITA and Stage-IV lensing surveys such as Euclid.[^raw]

## Key Figures

- `Lx_Lbol_Maccr_functional_form.pdf` — Functional relation between X-ray luminosity, bolometric luminosity, and black hole accretion rate.[^raw]
- `M500c_Lx_comparison.pdf` — Comparison of cluster X-ray luminosity versus $M_{500\mathrm{c}}$ across models/observations.[^raw]
- `M500c_gas_fraction_comparison.pdf` — Comparison of cluster gas mass fraction versus $M_{500\mathrm{c}}$.[^raw]
- `QLF_with_data.pdf` — Quasar luminosity function (QLF) compared with observational data (Shen et al. 2020).[^raw]
- `Untitled_comso_summary.pdf` — Summary comparison of cosmological and feedback model variations.[^raw]
- `XK_AGN_absorption_example.pdf` — Example illustrating the effect of absorption on the AGN X-ray–cosmic-shear cross-correlation.[^raw]
- `XK_AGN_contribution_w_absorption.pdf` — Contribution of unresolved AGN (with absorption) to the X-ray–cosmic-shear cross-correlation.[^raw]
- `XK_AM_fgas_summary_stat_full_range_w_absorption.pdf` — Summary statistic ($\sigma$ tension) across `fgas` variations over the full sampled $\Delta\mathrm{AM}$ range with absorption.[^raw]
- `XK_AM_model_params_example_bin_simple_w_absorption.pdf` — Dependence of the abundance-matched unresolved AGN cross-correlation on $\Delta\mathrm{AM}$ model parameters in an example tomographic bin.[^raw]
- `XK_L1_m9_example_SplitPanel.pdf` — Fiducial `L1_m9` FLAMINGO X-ray–cosmic-shear cross-correlation compared with F24 measurements.[^raw]
- `XK_M200c_decomposition_all_bins.pdf` — Decomposition of the X-ray–cosmic-shear cross-correlation by halo mass $M_{200\mathrm{c}}$ across all tomographic bins.[^raw]
- `XK_M200c_decomposition_example_bin_no_numbers.pdf` — Halo mass $M_{200\mathrm{c}}$ decomposition of the cross-correlation in an example tomographic bin.[^raw]
- `XK_convolved_flamingo_AM_full_range_example_bin_fgas_only_small_w_absorption.pdf` — Convolved FLAMINGO cross-correlation across the full $\Delta\mathrm{AM}$ scatter range for `fgas` variations in an example bin.[^raw]
- `XK_convolved_flamingo_diff_agn_example_bin_fgas_only_w_absorption.pdf` — Convolved FLAMINGO cross-correlation comparing base and AM AGN models across `fgas` variations in an example bin.[^raw]
- `XK_convolved_gas_diff_agn_all_bins_fgas_only_w_absorption.pdf` — Convolved diffuse gas and AGN cross-correlations across all tomographic bins for `fgas` variations.[^raw]

[^raw]: McDonald, William (2026). "The FLAMINGO project: exploring the X-ray-cosmic-shear cross-correlation as a probe of large-scale structure." 2026MNRAS.552g1746M.
