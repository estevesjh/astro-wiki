---
type: Source
title: "Bound or blown: The fate of hot gas in galaxy groups"
description: "End-to-end forward-modelling comparison of the 49 X-GAP galaxy groups against FLAMINGO hydrodynamical simulations, constraining AGN feedback strength via multi-observable X-ray and optical scaling relations."
tags: ["galaxy-groups", "agn-feedback", "x-ray-observations"]
aliases: ["2026A&A...710A.153S", "2604.24863"]
bibcode: "2026A&A...710A.153S"
arxiv: "2604.24863"
doi: "10.1051/0004-6361/202660011"
year: 2026
first_author: "Seppi, R."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:18:01Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026A&A...710A.153S"
sources:
  - id: "raw"
    resource: "../../raw/2026A&A...710A.153S"
    title: "Bound or blown: The fate of hot gas in galaxy groups"
    author: "human:seppi"
    last_modified: "2026-01-01T00:00:00Z"
---

# Seppi (2026): Bound or blown: The fate of hot gas in galaxy groups

## Summary
This paper constrains the strength of active galactic nucleus (AGN) feedback in galaxy groups ($M_{\rm 500c} \sim 10^{13}$--$10^{14}\ \mathrm{M}_\odot$) by comparing the 49-group [XMM-Newton](../entities/xmm-newton.md) Group AGN Project (**X-GAP**, `entities/x-gap`, candidate) sample at $z < 0.05$ against the [FLAMINGO](../entities/flamingo.md) cosmological hydrodynamical simulation suite.[^raw] To enable an apples-to-apples comparison in observable space, the authors construct X-GAP analogues in FLAMINGO using a forward-modelled [RASS](../entities/rass.md)/[SDSS](../entities/sdss.md) selection function, apply X-GAP membership and angular-size cuts, and generate end-to-end XMM-Newton mock observations analysed with the same imaging and spectral pipelines as the real data.[^raw]

Combining five discriminating observables—the normalisations of the $L$--$T$ and $M_{\rm gas}$--$T$ scaling relations, mean temperature, mean galaxy velocity dispersion, and number of detected groups—via a Gaussian copula accounting for observable covariance, the study finds that X-GAP favours feedback stronger than the fiducial FLAMINGO calibration ($\mathrm{f_{gas}}-2\sigma$ yields the lowest tension at $0.8\sigma$) while ruling out the most ejective feedback scenario ($\mathrm{f_{gas}}-8\sigma$) at $4.4\sigma$.[^raw] The authors also show that cosmic variance across the local $\sim 0.07\ \mathrm{Gpc}^3$ X-GAP volume induces $>20\%$ fluctuations in group counts, making scaling-relation normalisations far stronger discriminators than number counts alone.[^raw]

## Key Claims & Measurements
- **Best-fitting feedback model:** Among the FLAMINGO L1\_m9 runs, the $\mathrm{f_{gas}}-2\sigma$ model provides the closest match to X-GAP with a combined tension of only $0.8\sigma$ and a typical X-GAP-like group gas fraction of $6.1\%$.[^raw]
- **Exclusion of extreme ejective feedback:** The strongest feedback prescription ($\mathrm{f_{gas}}-8\sigma$), which produces emptier groups with a typical gas fraction of $3.8\%$, is excluded at $4.4\sigma$ ($>4\sigma$).[^raw]
- **Cosmic variance in group counts:** Across the local X-GAP volume ($\sim 0.07\ \mathrm{Gpc}^3$ within $z < 0.05$, $\sim 250\ \mathrm{Mpc}$), cosmic variance causes $>20\%$ relative fluctuations in the number of detected groups, rendering counts alone a weak discriminator between feedback models.[^raw]
- **Scaling-relation normalisations vs. mean temperature:** The normalisations of the $L$--$T$ and $M_{\rm gas}$--$T$ relations are the primary discriminators between feedback prescriptions.[^raw] In mean temperature alone, FLAMINGO tends to sit above X-GAP, with only the weak-feedback $f_{\rm gas}+2\sigma$ and Jet models consistent within $1\sigma$, while L1\_m8 and $f_{\rm gas}-2\sigma$ show $\sim 2\sigma$ discrepancies.[^raw]
- **Forward-model accuracy:** The end-to-end XMM-Newton mock pipeline accurately recovers input X-ray luminosities, gas masses, and core-excised temperatures for regular systems.[^raw]
- **Selection criteria for X-GAP analogues:** Simulated groups are selected at $z < 0.05$ with $\ge 8$ SDSS-like galaxy members ($r < 17.77$) and $R_{\rm 500c} < 15'$.[^raw]
- **Adopted cosmology:** $\Lambda$CDM matching FLAMINGO and [DES Y3](../entities/des-y3.md) plus external constraints: $H_0 = 68.1\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_{\rm M} = 0.306$, and $\Omega_{\Lambda} = 0.694$.[^raw]

## Key Equations & Formalism
- **AXES / X-GAP observable selection function:**
  $$P_{\rm det}(F_{\rm X}, z, \sigma_{\rm v,T}) = \left(1 + \exp\left[-\alpha_{\rm Fx}(\log_{10} F_{\rm X} - F_{\rm X,0}) - \alpha_{\sigma v} \log_{10} \sigma_{\rm v,T} + \alpha_{\rm z} \log_{10} z\right]\right)^{-1}$$
  where $F_{\rm X}$ is the X-ray flux, $\sigma_{\rm v,T}$ is the galaxy velocity dispersion, $z$ is redshift, and $(F_{\rm X,0}, \alpha_{\rm Fx}, \alpha_{\sigma v}, \alpha_{\rm z})$ are posterior median parameters.[^raw]
- **Spherical vs. cylindrical X-ray luminosity integrals:**
  $$L_{\rm X}^{\rm sph} = \int_0^{r_{\rm 500c}} 4\pi r^2 n_e n_H(r)\, \Lambda(T,Z)\, dr$$
  $$EM(R) = 2\int_{R}^{\infty}\frac{n_e n_H(r)}{\sqrt{r^2 - R^2}}\,dr$$
  $$L_{\rm X}^{\rm cyl} = \int_0^{R_{\rm 500c}} 2\pi R\, EM(R)\, \Lambda(T,Z)\, dR$$
  where $n_e n_H(r) \propto n_{\rm e,0}^2 \left[1 + (r/r_c)^2\right]^{-3\beta}$ is the 3D emission measure density of a $\beta$-model, $EM(R)$ is the line-of-sight emission measure, and $\Lambda(T,Z)$ is the temperature- and metallicity-dependent cooling function.[^raw]
- **Overdensity mass definition:**
  $$\rho_c = \frac{3H^2(z)}{8\pi G}$$
  where $M_{\rm 500c}$ is the mass enclosed within $R_{\rm 500c}$ at mean density $500\,\rho_c(z)$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\rm 500c}$ | Halo mass within $R_{\rm 500c}$ at $500\,\rho_c(z)$ | $\mathrm{M}_\odot$ |
| $R_{\rm 500c}$, $r_{\rm 500c}$ | Projected / 3D radius enclosing $500\,\rho_c(z)$ | $\mathrm{Mpc}$ or $\mathrm{arcmin}$ |
| $L_{\rm X}^{\rm sph}$, $L_{\rm X}^{\rm cyl}$ | Spherical (3D) and cylindrical (projected) X-ray luminosity within $R_{\rm 500c}$ | $\mathrm{erg\,s^{-1}}$ |
| $F_{\rm X}$ | X-ray flux | $\mathrm{erg\,s^{-1}\,cm^{-2}}$ |
| $T$ | Core-excised IGrM X-ray temperature | $\mathrm{keV}$ |
| $M_{\rm gas}$ | Hot gas mass within $R_{\rm 500c}$ | $\mathrm{M}_\odot$ |
| $f_{\rm gas}$ | Group gas mass fraction ($M_{\rm gas}/M_{\rm 500c}$) | dimensionless |
| $\sigma_{\rm v,T}$ | Optical galaxy velocity dispersion | $\mathrm{km\,s^{-1}}$ |
| $n_e n_H(r)$ | 3D emission measure density | $\mathrm{cm^{-6}}$ |
| $EM(R)$ | Projected line-of-sight emission measure | $\mathrm{cm^{-5}}$ |
| $\Lambda(T, Z)$ | X-ray cooling function | $\mathrm{erg\,cm^3\,s^{-1}}$ |
| $\Delta T_{\rm AGN}$ | FLAMINGO thermal AGN feedback heating temperature jump | $\mathrm{K}$ |
| $v_{\rm jet}$ | FLAMINGO kinetic AGN jet kick velocity | $\mathrm{km\,s^{-1}}$ |

## Data, Mocks & Tools Used
- **X-GAP** (`entities/x-gap`, candidate) — 49-group [XMM-Newton](../entities/xmm-newton.md) large programme at $z < 0.05$ ($10^{13}$--$10^{14}\ \mathrm{M}_\odot$).[^raw]
- **AXES** (`entities/axes`, candidate) — Parent group catalogue cross-matching wavelet-detected [ROSAT](../entities/rosat.md)/[RASS](../entities/rass.md) sources with [SDSS](../entities/sdss.md) optical groups.[^raw]
- [FLAMINGO](../entities/flamingo.md) — 1 Gpc cosmological hydrodynamical simulation suite: high-resolution L1\_m8 ($3600^3$ DM particles, $m_g = 10^8\ \mathrm{M}_\odot$) for galaxy selection validation and intermediate-resolution L1\_m9 ($2\times 1800^3$, $m_g = 10^9\ \mathrm{M}_\odot$) spanning thermal ($\mathrm{f_{gas}} \pm N\sigma$) and kinetic Jet AGN feedback models.[^raw]
- **HBT-HERONS** (`entities/hbt-herons`, candidate) — Subhalo/halo finder locating centres at the most bound particle in FLAMINGO.[^raw]
- **SOAP** (`entities/soap`, candidate) — Spherical Overdensity and Aperture Processor used to compute FLAMINGO halo properties.[^raw]

## Entities Mentioned
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory for X-GAP observations and end-to-end mock simulations.[^raw]
- [ROSAT](../entities/rosat.md) / [RASS](../entities/rass.md) — All-sky X-ray survey used to define the AXES parent sample and selection function.[^raw]
- [SDSS](../entities/sdss.md) — Optical galaxy survey ($r < 17.77$) used for group identification and velocity dispersions.[^raw]
- [FLAMINGO](../entities/flamingo.md) — Primary hydrodynamical simulation suite tested against X-GAP.[^raw]
- [DES Y3](../entities/des-y3.md) — Source of the adopted $\Lambda$CDM cosmological parameters.[^raw]
- [DES](../entities/des.md), [DESI](../entities/desi.md), [ACT](../entities/act.md), [eROSITA](../entities/erosita.md), [Planck](../entities/planck.md) — Referenced in comparisons of group gas fractions, kSZ, and weak-lensing matter power-spectrum suppression.[^raw]
- [EAGLE](../entities/eagle.md), [BAHAMAS](../entities/bahamas.md), [IllustrisTNG](../entities/illustristng.md), [Magneticum](../entities/magneticum.md) — Hydrodynamical simulations discussed for context on AGN feedback models.[^raw]
- **X-GAP** (`entities/x-gap`, candidate), **AXES** (`entities/axes`, candidate), **COLIBRE** (`entities/colibre`, candidate), **XRISM** (`entities/xrism`, candidate), **NewAthena** (`entities/newathena`, candidate) — Surveys, simulations, and missions discussed in analysis and outlook.[^raw]

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Thermal and kinetic-jet AGN feedback prescriptions, gas ejection from group haloes, and small-scale matter power-spectrum suppression.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) & [Projection Effects](../concepts/projection-effects.md) — Mitigation of optical group projection/merging via X-ray cross-matching and wavelet detection.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint interpretation of X-ray $L$--$T$ / $M_{\rm gas}$--$T$ relations, optical velocity dispersions, and kSZ gas-fraction constraints.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Cross-correlation with X-ray photons and sensitivity to baryonic power-spectrum suppression.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Impact of group-scale baryon redistribution on large-scale structure cosmological inference.[^raw]

## Limitations & Caveats
- **Resolution in group cores:** In the L1\_m9 FLAMINGO runs, the inner core ($< 0.1\,R_{\rm 500c}$) of X-GAP-like groups is resolved with only a few tens of gas elements, preventing reliable observational comparisons of inner core concentration or entropy profiles.[^raw]
- **Unresolved faint galaxies in L1\_m9:** At $z < 0.02$, the SDSS $r < 17.77$ cut includes galaxies with $M_\star < 10^9\ \mathrm{M}_\odot$ that are unresolved in L1\_m9, requiring L1\_m8 as the selection benchmark.[^raw]
- **Low-mass calibration gap:** FLAMINGO feedback parameters were calibrated on the $z=0$ GSMF and massive cluster gas fractions rather than the low-mass group regime, so small differences in $L_{\rm X}$--$M$ and $T$--$M$ slopes are amplified by flux-limited selection.[^raw]
- **Small local volume:** The X-GAP volume ($\sim 0.07\ \mathrm{Gpc}^3$) suffers $>20\%$ cosmic variance in group counts, and spectroscopic fiber-collision incompleteness ($\sim 5\%$ within $55\ \mathrm{arcsec}$) is not explicitly modelled.[^raw]
- **Single-snapshot light cone & $L_{\rm X}$ aperture conversion:** Analogues are built from a single $z=0$ snapshot ($< 250\ \mathrm{Mpc}$), and 3D spherical FLAMINGO luminosities are converted to 2D cylindrical values via $\beta$-model integrals rather than direct per-halo projection.[^raw]

## Key Figures
- `LT_full_vs_selected_median.pdf` — Comparison of the $L$--$T$ relation between the full halo population and selected X-GAP analogues.[^raw]
- `LT_samplesize.pdf` — Sample-size / selection effects on the $L$--$T$ plane.[^raw]
- `LUM_TEMP_ScalRel_output_CEX.pdf` — Core-excised $L$--$T$ scaling relation output from the XMM-Newton mock analysis.[^raw]
- `BLT_scalrel_vertical.pdf` — $L$--$T$ scaling-relation comparison across FLAMINGO feedback models and X-GAP.[^raw]
- `BMgasT_scalrel_vertical.pdf` — $M_{\rm gas}$--$T$ scaling-relation comparison across FLAMINGO feedback models and X-GAP.[^raw]
- `Cosmicvar_observables.pdf` — Impact of cosmic variance on the discriminating observables across the X-GAP volume.[^raw]
- `Comp_XGAP_sigma_final_allOBS_vertical.pdf` — Combined multi-observable tension ($\sigma$) between X-GAP and FLAMINGO feedback models.[^raw]
- `CorrMatrixL1m8.pdf`, `CorrMatrixL1m9HYDRO_FIDUCIAL.pdf`, `CorrMatrixL1m9HYDRO_WEAK_AGN.pdf`, `CorrMatrixL1m9HYDRO_STRONG_AGN.pdf`, `CorrMatrixL1m9HYDRO_STRONGER_AGN.pdf`, `CorrMatrixL1m9HYDRO_STRONGEST_AGN.pdf`, `CorrMatrixL1m9HYDRO_JETS_published.pdf`, `CorrMatrixL1m9HYDRO_STRONG_JETS_published.pdf` — Observable correlation matrices for the L1\_m8 and L1\_m9 FLAMINGO feedback variants.[^raw]

[^raw]: Seppi, R. (2026). "Bound or blown: The fate of hot gas in galaxy groups." 2026A&A...710A.153S.
