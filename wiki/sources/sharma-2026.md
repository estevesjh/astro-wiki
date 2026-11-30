---
type: Source
title: "Signatures of suppressed matter clustering revealed by fast radio bursts"
description: "Uses dispersion measures and redshifts of 109 fast radio bursts with a BCEmu halo-model framework to constrain baryonic feedback suppression of the small-scale matter power spectrum and halo gas fractions."
tags: ["cosmology", "baryonic-feedback", "fast-radio-bursts"]
aliases: ["2026NatAs..10.1733S", "2604.17162"]
bibcode: "2026NatAs..10.1733S"
arxiv: "2604.17162"
doi: "10.48550/arXiv.2604.17162"
year: 2026
first_author: "Sharma, Kritti"
journal: "NatAs"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:22:56Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026NatAs..10.1733S"
sources:
  - id: "raw"
    resource: "../../raw/2026NatAs..10.1733S"
    title: "Signatures of suppressed matter clustering revealed by fast radio bursts"
    author: "human:sharma"
    last_modified: "2026-01-01T00:00:00Z"
---

# Sharma (2026): Signatures of suppressed matter clustering revealed by fast radio bursts

## Summary

Baryonic feedback from stellar and active galactic nucleus (AGN) processes redistributes gas on megaparsec scales and suppresses the small-scale matter power spectrum ($k \gtrsim 0.1~h\,\mathrm{Mpc}^{-1}$), creating a major systematic uncertainty for Stage-IV weak gravitational lensing surveys such as [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) and [Euclid](../entities/euclid.md).[^raw] Fast radio burst (FRB) dispersion measures ($\mathrm{DM}$) provide an unbiased probe of the total ionized baryon column density along cosmological sightlines, independent of gas temperature and density.[^raw] Using a compilation of 109 localized FRBs with spectroscopic redshifts ($z \lesssim 0.3$)—comprising 87 sub-arcsecond to arcsecond-scale localizations and 22 sub-arcminute to arcminute-scale **CHIME** (`entities/chime`, candidate) localizations—this work measures the sightline-to-sightline variance in cosmic dispersion measure $\sigma[\mathrm{DM}_\mathrm{cosmic}(z_\mathrm{s})]$ to constrain spatial fluctuations in the baryon density field.[^raw]

To interpret the $\mathrm{DM}_\mathrm{exgal}\text{--}z$ distribution, the authors perform Bayesian inference using the **BCEmu** (`entities/bcemu`, candidate) analytical halo-model framework (`BCEmu7` and reduced-complexity variants, adopting `BCEmu5` with an informative prior on the stellar-to-halo mass slope $\eta$ as the baseline).[^raw] The FRB data reduce the posterior variance on the matter power spectrum suppression at $k \sim 1~h\,\mathrm{Mpc}^{-1}$ by a factor of $\sigma^2_\mathrm{prior}/\sigma^2_\mathrm{posterior} \sim 8$ relative to the prior, constraining halo gas profiles and gas mass fractions across galaxy groups and clusters ($M_{200} \sim 10^{13}\text{--}10^{15}\,M_\odot$).[^raw]

The inferred FRB constraints favor moderate baryonic feedback at low redshift, disfavoring extreme large-scale feedback models such as [Illustris](../entities/illustris.md) and [OWLS](../entities/owls.md)-AGN at $\sim 2\sigma$ confidence while excluding zero feedback at $1.6\sigma$.[^raw] The higher total gas fractions inferred relative to eROSITA X-ray stacks and the slight preference for higher gas densities than higher-redshift tSZ/kSZ probes support a picture in which halos retain a substantial reservoir of cooler, diffuse ionized gas at $z \lesssim 0.3$, with feedback becoming progressively more efficient at higher redshifts.[^raw]

## Key Claims & Measurements

- **FRB sample & sensitivity regime:** Analyzes 109 localized FRBs with spectroscopic redshifts ($z \lesssim 0.3$), probing the electron distribution on scales $k \sim 0.1\text{--}3~h\,\mathrm{Mpc}^{-1}$ and halo masses $M_{200} \sim 10^{13.5}\text{--}10^{15}\,M_\odot$ (with the top two-thirds of sensitivity extending to $z \sim 0.3$).[^raw]
- **Information gain on matter power spectrum suppression:** FRB data reduce the posterior variance relative to the prior by $\sigma^2_\mathrm{prior}/\sigma^2_\mathrm{posterior} \sim 8$ at $k \sim 1~h\,\mathrm{Mpc}^{-1}$.[^raw]
- **Effective model dimensionality:** A covariant principal components analysis of `BCEmu7` yields $N_\mathrm{eff} \simeq 1.2$, with a $224\%$ reduction in the variance of the dominant Karhunen-Loève eigenmode relative to the prior (projecting primarily onto $\log M_c$, accounting for $\sim 55\%$ of its variance).[^raw]
- **Host galaxy DM distribution (`BCEmu5` baseline):** Measures rest-frame mean $\langle \mathrm{DM}_\mathrm{host} \rangle = 128.60_{-17.50}^{+18.33}~\mathrm{pc\,cm^{-3}}$ and standard deviation $\sigma[\mathrm{DM}_\mathrm{host}] = 150.25_{-25.66}^{+28.88}~\mathrm{pc\,cm^{-3}}$.[^raw]
- **Cosmic baryon partition across halo masses (68% CI):**
  - Clusters ($M \geq 10^{14}\,M_\odot$): $f_\mathrm{ICM} = 0.035^{+0.005}_{-0.007}$.[^raw]
  - Groups ($5\times10^{12} \leq M < 10^{14}\,M_\odot$): $f_\mathrm{IGrM} = 0.048^{+0.019}_{-0.024}$.[^raw]
  - Lower-mass halos ($10^9 \leq M < 5\times10^{12}\,M_\odot$): $f_\mathrm{CGM} = 0.013^{+0.031}_{-0.010}$.[^raw]
  - Combined group and CGM fraction: $f_\mathrm{CGM}+f_\mathrm{IGrM} = 0.06^{+0.03}_{-0.04}$.[^raw]
- **Comparison with X-ray, kSZ, tSZ, and cosmic shear:** Infers gas fractions $\sim 1.9\sigma$ larger than [SRG/eROSITA](../entities/erosita.md) X-ray stacks in $10^{14}\,M_\odot$ halos and $\sim 0.6\text{--}0.8\sigma$ higher gas density within $R_{200}$ than [ACT](../entities/act.md) DR5 kSZ stacks and Compton-$y$–cosmic shear cross-correlations.[^raw] Power spectrum suppression at $k \sim 1~h\,\mathrm{Mpc}^{-1}$ agrees with cosmic shear and X-ray constraints at $<0.3\sigma$, and prefers more moderate feedback than tSZ and kSZ measurements at $\sim 0.7\sigma$.[^raw]
- **Comparison with hydrodynamical simulations at $k \sim 1~h\,\mathrm{Mpc}^{-1}$:** Excludes zero feedback at $1.6\sigma$; agrees within $<1\sigma$ with [BAHAMAS](../entities/bahamas.md), [SIMBA](../entities/simba.md), and [FLAMINGO](../entities/flamingo.md) (fiducial and $f_\mathrm{gas}$-$8\sigma$ variant), while disfavoring [Illustris](../entities/illustris.md) ($2.6\sigma$), [OWLS](../entities/owls.md)-AGN ($1.8\sigma$), and [IllustrisTNG](../entities/illustristng.md) ($1.4\sigma$).[^raw]
- **Stage-IV cosmological forecasts:** With $\sim 10^4$ localized FRBs at $z \lesssim 1$ combined with large-scale structure surveys, joint analyses are projected to reach $\Delta \Sigma m_\nu \sim 0.12~\mathrm{eV}$, $\Delta w_0 \sim 0.08$, $\Delta w_a \sim 0.4$, and $\Delta \sigma_8 \sim 0.006$.[^raw]

## Key Equations & Formalism

- **Extragalactic dispersion measure decomposition:**
  $$\mathrm{DM}_\mathrm{exgal} = \mathrm{DM}_\mathrm{cosmic} + \frac{\mathrm{DM}_\mathrm{host}}{1 + z_\mathrm{s}}$$
  where $\mathrm{DM}_\mathrm{cosmic}$ is the cosmic contribution from the intergalactic medium (IGM) and intervening halos, and $\mathrm{DM}_\mathrm{host}$ is the rest-frame host galaxy contribution (modeled as a log-normal distribution) at source redshift $z_\mathrm{s}$.[^raw]
- **X-ray Bremsstrahlung emission scaling (contrast with FRB total-gas sensitivity):**
  $$L_X \propto n_e^2 T^{0.5}$$
  where $n_e$ is the electron density and $T$ is the gas temperature, explaining why X-ray observations primarily trace the hot, dense intragroup/intracluster phase whereas FRBs probe total ionized gas.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mathrm{DM}_\mathrm{exgal}$ | Extragalactic dispersion measure | $\mathrm{pc\,cm^{-3}}$ |
| $\mathrm{DM}_\mathrm{cosmic}$ | Cosmic dispersion measure from the IGM and intervening halos | $\mathrm{pc\,cm^{-3}}$ |
| $\mathrm{DM}_\mathrm{host}$ | Rest-frame host-galaxy dispersion measure | $\mathrm{pc\,cm^{-3}}$ |
| $\sigma[\mathrm{DM}_\mathrm{cosmic}(z_\mathrm{s})]$ | Sightline-to-sightline variance of cosmic DM at redshift $z_\mathrm{s}$ | $\mathrm{pc\,cm^{-3}}$ |
| $z_\mathrm{s}$ | FRB source redshift | dimensionless |
| $P_\mathrm{ee}(k,z)$ | Electron density power spectrum | $(h^{-1}\,\mathrm{Mpc})^3$ |
| $k$ | Comoving wavenumber | $h\,\mathrm{Mpc}^{-1}$ |
| $M_{200}$, $M_{500}$ | Halo mass within overdensity radius $R_{200}$ or $R_{500}$ | $M_\odot$ |
| $\log M_c$ | Characteristic halo mass below which the gas profile becomes shallower than NFW | $\log_{10}(M_\odot)$ |
| $\theta_\mathrm{ej}$ | Gas profile truncation / ejection radius parameter in BCEmu | dimensionless |
| $\mu_\beta$, $\delta$, $\gamma$ | Mass-scaling and outer-slope parameters of the BCEmu gas profile | dimensionless |
| $\eta$, $A$, $\eta_\delta$ | Slope, normalization, and central-galaxy modulation of the stellar-to-halo mass relation | dimensionless |
| $f_\mathrm{ICM}$, $f_\mathrm{IGrM}$, $f_\mathrm{CGM}$ | Ionized gas mass fractions in clusters, groups, and lower-mass halos | dimensionless |

## Data, Mocks & Tools Used

- **ASKAP** (`entities/askap`, candidate), **CHIME** (`entities/chime`, candidate), **DSA-110** (`entities/dsa-110`, candidate), **FAST** (`entities/fast`, candidate), **MeerKAT** (`entities/meerkat`, candidate), **Parkes** (`entities/parkes`, candidate), and **VLA-RealFast** (`entities/vla-realfast`, candidate) — sources of the 109 localized FRBs with spectroscopic redshifts.[^raw]
- **BCEmu** (`entities/bcemu`, candidate) — analytical halo-model gas profile parameterization (`BCEmu7`, `BCEmu5`, `BCEmu4`, `BCEmu1`) used for Bayesian inference of $P_\mathrm{ee}(k,z)$ and matter power spectrum suppression.[^raw]
- [HMcode](../entities/hmcode.md) and [GetDist](../entities/getdist.md) — alternative halo-model comparison and MCMC posterior visualization (`HMcode_cornerplot_getdist.pdf`, `BCEmu_cornerplot_getdist.pdf`).[^raw]
- [BAHAMAS](../entities/bahamas.md), [SIMBA](../entities/simba.md), [FLAMINGO](../entities/flamingo.md), [Illustris](../entities/illustris.md), [IllustrisTNG](../entities/illustristng.md), and [OWLS](../entities/owls.md) — hydrodynamical simulations benchmarked against the inferred FRB matter power spectrum suppression.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3](../entities/des-y3.md) — cosmic shear ($\xi_\pm$) sensitivity comparison.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) and [Euclid](../entities/euclid.md) — Stage-IV weak lensing surveys motivating small-scale feedback constraints and FRB redshift synergies.[^raw]
- [SRG/eROSITA](../entities/erosita.md), [Chandra X-ray Observatory](../entities/chandra.md), [Hyper Suprime-Cam (HSC)](../entities/hsc.md), and [XXL](../entities/xxl.md) — X-ray cluster gas fraction and baryon budget benchmarks.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md), [Planck](../entities/planck.md), [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md), and [Simons Observatory](../entities/simons-observatory.md) — tSZ, kSZ, and Compton-$y$ cross-correlation probes and future CMB synergies.[^raw]
- **DSA** (`entities/dsa`, candidate), **SKA** (`entities/ska`, candidate), and **CHORD** (`entities/chord`, candidate) — next-generation FRB facilities expected to deliver $\sim 10^4$ localized bursts.[^raw]

## Concepts Covered

- [Baryonic Feedback](../concepts/baryonic-feedback.md) — primary physical mechanism suppressing small-scale matter clustering ($k \sim 0.1\text{--}10~h\,\mathrm{Mpc}^{-1}$).[^raw]
- [Halo Model](../concepts/halo-model.md) — analytical 1-halo/gas-profile framework (`BCEmu`) linking halo gas distributions to $P_\mathrm{ee}(k,z)$ and matter power spectrum suppression.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — weak lensing probe whose small-scale interpretation is degenerate with baryonic feedback.[^raw]
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — tSZ and kSZ probes compared with FRB gas-profile and power-spectrum constraints.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC inference of halo gas profile parameters and PCA/Karhunen-Loève dimensionality analysis.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — baseline dark matter halo profile modified by gas core and ejection parameters below $M_c$.[^raw]
- [Dark Energy](../concepts/dark-energy.md), [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md), and [S8 Tension](../concepts/s8-tension.md) — cosmological parameters ($w_0, w_a, \Sigma m_\nu, \sigma_8$) impacted by feedback degeneracies and forecasted for future FRB+LSS joint analyses.[^raw]
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md), [Stellar Mass Function](../concepts/stellar-mass-function.md), [Halo Mass Function](../concepts/halo-mass-function.md), [Photometric Redshifts](../concepts/photometric-redshifts.md), and [Covariance Estimation](../concepts/covariance-estimation.md) — supporting concepts in multi-probe forecasts, SHM priors, and sensitivity calculations.[^raw]
- **Dispersion Measure** (`concepts/dispersion-measure`, candidate) — integrated free-electron column density observable probing cosmic baryons.[^raw]

## Limitations & Caveats

- **Low effective dimensionality with current sample size:** With 109 FRBs, `BCEmu7` has an effective constrained dimensionality of $N_\mathrm{eff} \simeq 1.2$, leaving parameters such as $\eta$, $\gamma$, and $\eta_\delta$ prior-dominated; the inferred suppression depends on the assumed stellar-to-halo mass slope $\eta$ prior.[^raw]
- **Redshift evolution and selection effects:** Redshift evolution in $\mathrm{DM}_\mathrm{host}$ (if FRBs trace star formation) and selection effects from the FRB luminosity function, source evolution, and instrumental $\mathrm{DM}$ selection do not bias current constraints, but will become critical systematics for $\sim 10^4$-FRB datasets.[^raw]
- **Physical degeneracies:** Alternative mechanisms such as cosmic-ray-driven outflows or ultra-light axion dark matter can mimic AGN-feedback-like suppression in the matter power spectrum.[^raw]
- **Redshift-dependent feedback modeling:** Differences between low-redshift FRB/X-ray constraints and higher-redshift tSZ/kSZ constraints motivate halo-model prescriptions with explicit redshift-dependent feedback beyond implicit halo mass function evolution.[^raw]

## Key Figures

- `sensitivity_analysis_ext.pdf` — compares halo mass ($M_{200}$), redshift ($z$), and scale ($k$) sensitivity of $\sigma[\mathrm{DM}_\mathrm{cosmic}(z)]$ against cosmic shear ($\xi_\pm$), Compton-$y$–shear ($\xi^{\gamma y}$), tSZ $Y\text{--}M$, eROSITA X-ray, and DESI kSZ probes, plus halo mass contributions to matter power spectrum suppression.[^raw]
- `dmz.pdf` — observed $\mathrm{DM}_\mathrm{exgal}\text{--}z$ distribution of the 109 localized FRBs overlaid with the best-fit $p(\mathrm{DM}_\mathrm{exgal}|z_\mathrm{s})$ heatmap, mean, median, and 68/95th percentiles.[^raw]
- `fgas_rhogas.pdf` — inferred gas mass fraction $M_\mathrm{gas,500}/M_{500}$ versus $M_{500}$ and $10^{14}\,M_\odot$ halo gas density profile compared against eROSITA, HSC-XXL, ACT DR5 kSZ, and Compton-$y$–shear constraints.[^raw]
- `spk_constraints.pdf` — inferred matter power spectrum suppression (median and 68% CI) compared against cosmic shear, X-ray, tSZ, kSZ, and hydrodynamical simulations (BAHAMAS, SIMBA, FLAMINGO, IllustrisTNG, Illustris, OWLS-AGN).[^raw]
- `BCEmu_cornerplot_getdist.pdf`, `HMcode_cornerplot_getdist.pdf`, `drop_one_out_validation.pdf`, `eta_prior_bfg.pdf`, `extreme_scenario_test.pdf`, `extreme_scenario_test_fgas.pdf`, `extreme_scenario_test_spk.pdf`, `fisher_forecast.pdf`, `sensitivity_forecast.pdf` — Extended Data and Supplementary figures covering posterior corner plots, drop-one-out and extreme-scenario pipeline validations, the cluster SHM $\eta$ prior, and Stage-IV sensitivity and Fisher forecasts.[^raw]
- `impact_of_IMF_perturbAonly.pdf`, `parameter_variations-f_gasR200M_f_starR200M_SPk.pdf`, `parameter_variations-f_gasR_f_starR_f_baryonsR_SPk.pdf` — supplementary parameter-variation and IMF-impact diagnostic plots in the raw archive.[^raw]

[^raw]: Sharma, Kritti (2026). "Signatures of suppressed matter clustering revealed by fast radio bursts." 2026NatAs..10.1733S.
