---
type: Entity
title: "Magneticum"
description: "Suite of paired cosmological hydrodynamical and dark-matter-only simulations widely used to calibrate baryonic effects, weak-lensing mass biases, miscentering, and multi-wavelength projection systematics in galaxy cluster cosmology."
tags: ["simulation", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:33:23Z }
sources:
  - id: "bocquet-2016"
    resource: "../sources/bocquet-2016.md"
    title: "Halo mass function: baryon impact, fitting formulae, and implications for cluster cosmology"
    author: "human:bocquet-sebastian"
    last_modified: 2016-01-01T00:00:00Z
  - id: "castro-2021"
    resource: "../sources/castro-2021.md"
    title: "On the impact of baryons on the halo mass function, bias, and cluster cosmology"
    author: "human:castro-tiago"
    last_modified: 2021-01-01T00:00:00Z
  - id: "euclid-2024b"
    resource: "../sources/euclid-2024b.md"
    title: "Euclid preparation. XXXIX. The effect of baryons on the halo mass function"
    author: "human:euclid-collaboration"
    last_modified: 2024-01-01T00:00:00Z
  - id: "euclid-2025b"
    resource: "../sources/euclid-2025b.md"
    title: "Euclid preparation: LXVI. Impact of line-of-sight projections on the covariance between galaxy cluster multi-wavelength observable properties: insights from hydrodynamic simulations"
    author: "human:euclid-collaboration"
    last_modified: 2025-01-01T00:00:00Z
  - id: "euclid-2026"
    resource: "../sources/euclid-2026.md"
    title: "Euclid preparation: CV. CosmoPostProcess: A simulation calibrated framework for weak lensing selection bias in richness-selected galaxy clusters"
    author: "human:euclid-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "grandis-2021b"
    resource: "../sources/grandis-2021b.md"
    title: "Calibration of bias and scatter involved in cluster mass measurements using optical weak gravitational lensing"
    author: "human:grandis-sebastian"
    last_modified: 2021-01-01T00:00:00Z
  - id: "grandis-2024"
    resource: "../sources/grandis-2024.md"
    title: "The SRG/eROSITA All-Sky Survey: Dark Energy Survey year 3 weak gravitational lensing by eRASS1 selected galaxy clusters"
    author: "human:grandis-s"
    last_modified: 2024-01-01T00:00:00Z
  - id: "kleinebreil-2025"
    resource: "../sources/kleinebreil-2025.md"
    title: "The SRG/eROSITA All-Sky Survey: Weak lensing of eRASS1 galaxy clusters in KiDS-1000 and consistency checks with DES Y3 and HSC-Y3"
    author: "human:kleinebreil-f"
    last_modified: 2025-01-01T00:00:00Z
  - id: "mazengo-2026"
    resource: "../sources/mazengo-2026.md"
    title: "What's missing in AGN feedback: Lessons learnt from Magneticum, IllustrisTNG, and Simba"
    author: "human:mazengo-d-t"
    last_modified: 2026-01-01T00:00:00Z
  - id: "schaye-2023"
    resource: "../sources/schaye-2023.md"
    title: "The FLAMINGO project: cosmological hydrodynamical simulations for large-scale structure and galaxy cluster surveys"
    author: "human:schaye-joop"
    last_modified: 2023-01-01T00:00:00Z
  - id: "schrabback-2018"
    resource: "../sources/schrabback-2018.md"
    title: "Cluster mass calibration at high redshift: HST weak lensing analysis of 13 distant galaxy clusters from the South Pole Telescope Sunyaev-Zel'dovich Survey"
    author: "human:schrabback-t"
    last_modified: 2018-01-01T00:00:00Z
  - id: "singh-2025"
    resource: "../sources/singh-2025.md"
    title: "Galaxy cluster matter profiles: I. Self-similarity, mass calibration, and observable-mass relation validation employing cluster mass posteriors"
    author: "human:singh-a"
    last_modified: 2025-01-01T00:00:00Z
  - id: "sommer-2024"
    resource: "../sources/sommer-2024.md"
    title: "Weak lensing mass bias and the alignment of center proxies"
    author: "human:martin-w-sommer"
    last_modified: 2024-01-01T00:00:00Z
  - id: "springel-2018"
    resource: "../sources/springel-2018.md"
    title: "First results from the IllustrisTNG simulations: matter and galaxy clustering"
    author: "human:springel-volker"
    last_modified: 2018-01-01T00:00:00Z
  - id: "to-2024b"
    resource: "../sources/to-2024b.md"
    title: "Deciphering baryonic feedback with galaxy clusters"
    author: "human:to-chun-hao"
    last_modified: 2024-01-01T00:00:00Z
---

# Magneticum

## Overview

The Magneticum Pathfinder simulation suite (`Magneticum`) is a multi-box set of cosmological hydrodynamical (`Hydro`) and paired dark-matter-only (`DMO` / gravity-only) simulations spanning volumes from tens of megaparsecs to multi-gigaparsec scales.[^bocquet-2016][^castro-2021][^sommer-2024] Its full-physics runs incorporate radiative cooling, star formation, chemical enrichment, supernova feedback, and strong active galactic nucleus (AGN) feedback, while matching gravity-only runs evolve identical initial conditions—including two-species collisionless configurations in `DMonly` boxes matching the dark matter and gas particle masses—to isolate baryonic effects on dark matter halos and large-scale structure.[^bocquet-2016][^castro-2021][^grandis-2021b]

Across galaxy cluster cosmology and galaxy evolution studies, Magneticum serves as a benchmark hydrodynamical reference for calibrating the **Halo Mass Function** (`concepts/halo-mass-function`, candidate), validating baryonic feedback prescriptions against X-ray hot gas fractions, modeling weak-lensing mass bias and **Cluster Miscentering** (`concepts/miscentering`, candidate), and quantifying **Line-of-Sight Projection Effects** (`concepts/projection-effects`, candidate) in multi-wavelength cluster surveys.[^bocquet-2016][^grandis-2021b][^euclid-2025b][^mazengo-2026]

## Key Facts

- **Subtype:** simulation[^bocquet-2016]
- **Domain:** **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) and cosmological hydrodynamical simulations.[^bocquet-2016][^castro-2021]
- **Box Suite and Volumes:** Six simulation boxes (`4/uhr`, `2/hr`, `2b/hr`, `1`, `0/mr`, and `Box2`/`Box4` designations) cover $L_{\mathrm{box}} = 68.1~\mathrm{Mpc}$ to $3818~\mathrm{Mpc}$ ($48$ to $2688~\mathrm{Mpc}/h$), including `Box0/mr` ($2 \times 4563^3$ particles) and `Box2b/hr` ($640^3\,h^{-3}\,\mathrm{Mpc}^3$, $2 \times 2880^3$ particles).[^bocquet-2016][^castro-2021][^grandis-2021b][^sommer-2024][^mazengo-2026]
- **Cosmological Parameters:** Run in a WMAP7 cosmology with $\Omega_m = 0.272$, baryon fraction $16.8\%$, $H_0 = 70.4~\mathrm{km\,s^{-1}\,Mpc^{-1}}$, $n_s = 0.963$, and $\sigma_8 = 0.809$.[^castro-2021]
- **Subgrid Physics:** Includes radiative cooling, star formation, chemical enrichment, supernova feedback, and AGN feedback that heats and expels gas from group and cluster halos.[^bocquet-2016][^castro-2021][^mazengo-2026]
- **Halo Finding:** Halos are identified using a friends-of-friends (FoF) finder ($b = 0.16$) and spherical overdensity masses ($\Delta_{200\mathrm{m}}$, $\Delta_{200\mathrm{c}}$, $\Delta_{500\mathrm{c}}$) extracted with **SUBFIND** (`entities/subfind`, candidate).[^bocquet-2016]

## Relevance

### Halo Mass Function and Baryonic Cosmology Forecasts
Paired `Hydro` and `DMonly` boxes (`4/uhr` through `0/mr`) show that baryonic processes reduce cluster masses and lower the **Halo Mass Function** (`concepts/halo-mass-function`, candidate) at fixed mass by up to $\sim 15\%$ at $M \lesssim 10^{14}\,M_\odot$ and $z \lesssim 0.5$, while the effect vanishes at $z \sim 2$ and $M_{200\mathrm{m}} \gtrsim 10^{14}\,M_\odot$.[^bocquet-2016] At $z \simeq 2$, the mass ratio inverts at the low-mass end ($M_{\mathrm{Hydro}}/M_{\mathrm{DMO}} > 1$) due to rapid gas cooling and star formation, whereas direct baryonic modifications to linear-scale halo clustering remain below $0.3\%$ and consistent with null.[^castro-2021]

Neglecting Magneticum-calibrated baryonic effects biases cosmological parameter inference in next-generation cluster surveys: idealized **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) cluster counts underestimate $\Omega_{\mathrm{m}}$ by $\sim 0.01$,[^bocquet-2016] while idealized **Euclid** (`entities/euclid`, candidate) forecasts yield an Index of Inconsistency of $\sqrt{2\,\mathrm{IOI}} = 8.1\sigma$ in joint Cluster Counts and Cluster Power Spectrum (`CC+CPS`) analyses[^castro-2021] and IOI posterior tensions of $4.1 \pm 0.2$ (for a $1\%$ richness–mass prior) or $2.0 \pm 0.2$ (for a $3\%$ prior) in cluster counts.[^euclid-2024b] Marginalizing over a two-parameter quasi-adiabatic baryonic correction model anchored to Magneticum baryon fractions mitigates this bias with a Figure of Merit ratio $\mathrm{FOM}_{\mathrm{corrected}}/\mathrm{FOM} = 0.85 \pm 0.02$ ($1\%$ prior) or $0.89 \pm 0.03$ ($3\%$ prior).[^euclid-2024b]

### Weak-Lensing Mass Calibration, Miscentering, and Profile Corrections
Magneticum is extensively used to calibrate **Stacked Cluster Weak Lensing** (`concepts/weak-lensing-deltasigma`, candidate) mass measurements and **Cluster Miscentering** (`concepts/miscentering`, candidate):
- **Hydro-to-DMO WL mass mapping:** Matching halos between `Box1` hydrodynamical and gravity-only runs within $R_{\mathrm{offset}} < 2 R_{\mathrm{vir}}$ removes $<0.5\%$ of halos and yields an average hydro-to-gravity-only mass ratio of $0.99 \pm 0.03$ at $z = 0.25$ with $\sim 30\%$ scatter in $M_{200\mathrm{c}}$, enabling synthetic shear libraries that map $M_{\mathrm{WL}}$ directly to gravity-only $M_{\mathrm{halo}}$.[^grandis-2021b]
- **eRASS1 × DES Y3 calibration:** Magneticum Pathfinder X-ray miscentering offsets are combined with **IllustrisTNG** (`entities/illustristng`, candidate) (`TNG300`) surface mass density maps and **DES Year 3** (`entities/des-y3`, candidate) survey properties across $\mathcal{O}(1000)$ realizations to calibrate the eRASS1 $M_{500\mathrm{c}}$–$M_{\mathrm{WL}}$ relation, establishing a $\sim 2\%$ baryonic/hydrodynamical systematic floor at $z < 0.6$.[^grandis-2024]
- **Alignment of ICM center proxies:** Using 275 massive clusters at $z = 0.67$ from `Box2b/hr` (mean $M_{500} = 1.69 \times 10^{14}\,h^{-1}\,M_\odot$, median $M_{500} = 1.45 \times 10^{14}\,h^{-1}\,M_\odot$) projected along three axes (825 targets), randomized miscentering distributions around the gravitational potential minimum over-estimate weak-lensing masses by $2$–$6\%$ relative to actual simulated Sunyaev–Zel'dovich and X-ray centers.[^sommer-2024]
- **Profile self-similarity and Euclid selection bias:** In `Box1` (alongside `IllustrisTNG300-1`), rescaling matter profiles to $\widetilde{\Delta\Sigma}(R/R_{200\mathrm{c}}) = \Delta\Sigma(R/R_{200\mathrm{c}}) / (R_{200\mathrm{c}}\rho_{\mathrm{crit}})$ reduces fractional profile variation by $\approx 6\times$ with redshift and $\approx 23\times$ with mass (to $\approx 1\%$ mass variation).[^singh-2025] Magneticum also calibrates the baryonic profile correction in Euclid's `CosmoPostProcess` pipeline, reproducing reference hydrodynamical $\Delta\Sigma$ profiles to within $2\%$ across $r \in [0.1, 5]\,h^{-1}\,\mathrm{Mpc}$ (with baryonic effects alone remaining $\sim 2\%$ beyond $r \gtrsim 0.3\,h^{-1}\,\mathrm{Mpc}$).[^euclid-2026]

### Multi-Wavelength Projection Covariance and AGN Feedback Diagnostics
Using halos with $M_{200\mathrm{c}} > 10^{14}\,M_\odot$ at $z = 0.24$ and $z = 0.9$ in `Box2b/hr`, Magneticum demonstrates that **Line-of-Sight Projection Effects** (`concepts/projection-effects`, candidate) strongly inflate the scatter and skewness of weak-lensing mass and concentration, Compton-$y$, and gas mass, while reversing intrinsic physical anti-correlations (such as flipping the gas mass–stellar mass correlation from $\rho = -0.24$ in 3D to $\rho = 0.57$ in 2D projection).[^euclid-2025b] In cosmic shear and thermal Sunyaev–Zel'dovich (`tSZ`) analyses, Magneticum validates a dark matter + baryon **Halo Model** (`concepts/halo-model`, candidate) showing that weak-lensing-calibrated $\langle M \mid Y_{500\mathrm{c}} \rangle$ measurements ($M_{500\mathrm{c}} > 1.13 \times 10^{14}\,M_\odot$, $5\%$ mass-calibration uncertainty) constrain baryonic matter-clustering suppression at $1\,h^{-1}\,\mathrm{Mpc}$ to $\simeq 2\%$.[^to-2024b]

When confronted with **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) and kinetic Sunyaev–Zel'dovich hot gas constraints alongside **MaNGA** (`entities/manga`, candidate) DR17 galaxy demographics ($6{,}709$ galaxies), Magneticum (`Box2` and `Box4`) closely reproduces observed group hot gas fractions ($20$–$40\%$ of the cosmic baryon fraction within $R_{200}$ for $M_{\mathrm{h}} \approx 10^{12}\text{--}10^{14}\,M_\odot$).[^mazengo-2026] However, its strong AGN feedback severely over-quenches central and satellite galaxies, depleting the green valley, and produces a stellar-mass-driven (horizontal) AGN triggering gradient rather than the star-formation-rate-driven (vertical) gradient observed in MaNGA.[^mazengo-2026]

## Related

- **IllustrisTNG** (`entities/illustristng`, candidate) — Complementary cosmological magnetohydrodynamical suite (`TNG300`, `TNG100`) run with AREPO under a Planck cosmology;[^springel-2018] exhibits weaker hot-gas expulsion in groups and smaller cluster count IOI tensions ($1.8 \pm 0.1$ vs. $4.1 \pm 0.2$ at $1\%$ prior) than Magneticum while better matching the star-forming main sequence and green valley.[^euclid-2024b][^mazengo-2026]
- **SIMBA** (`entities/simba`, candidate) — Cosmological hydrodynamical simulation compared alongside Magneticum and IllustrisTNG against MaNGA DR17 and eROSITA gas fractions, providing an intermediate hot-gas match while likewise over-quenching galaxies.[^mazengo-2026]
- **FLAMINGO** (`entities/flamingo`, candidate) — Large-volume SWIFT hydrodynamical simulation suite calibrated via Gaussian process emulators to low-redshift stellar mass functions and cluster gas fractions.[^schaye-2023]
- **Flagship2** (`entities/flagship2`, candidate) — Euclid mock galaxy catalog paired with Magneticum baryonic profile corrections inside `CosmoPostProcess`.[^euclid-2026]
- **SUBFIND** (`entities/subfind`, candidate) — Subhalo/spherical-overdensity finder used to extract $\Delta_{200\mathrm{m}}$, $\Delta_{200\mathrm{c}}$, and $\Delta_{500\mathrm{c}}$ halo masses in Magneticum.[^bocquet-2016]
- **Halo Mass Function** (`concepts/halo-mass-function`, candidate) — Calibrated across Magneticum `Hydro` and `DMonly` boxes to quantify baryonic suppression and $\Delta_{500\mathrm{c}}$/$\Delta_{200\mathrm{m}}$ mass conversions.[^bocquet-2016][^castro-2021][^euclid-2024b]
- **Cluster Miscentering** (`concepts/miscentering`, candidate) — Modeled using Magneticum X-ray and SZE center proxies in DES Y3 eRASS1 lensing and directional alignment studies.[^grandis-2024][^sommer-2024]
- **Line-of-Sight Projection Effects** (`concepts/projection-effects`, candidate) — Quantified in `Box2b/hr` across optical, lensing, X-ray, and SZ cluster observables.[^euclid-2025b]
- **Optical Selection Bias** (`concepts/optical-selection-bias`, candidate) — Calibrated in Euclid `CosmoPostProcess` combining `Flagship2` HODs with Magneticum baryonic corrections.[^euclid-2026]
- **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) — Uses Magneticum HMF, WL mass bias, and baryonic feedback calibrations across **DES Year 3** (`entities/des-y3`, candidate), **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate), **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate), **Planck Collaboration / CMB** (`entities/planck`, candidate), and **Euclid** (`entities/euclid`, candidate) forecasts.[^bocquet-2016][^castro-2021][^grandis-2024]

## Source History

- [euclid-2026](../sources/euclid-2026.md) — Calibrates the baryonic profile correction in `CosmoPostProcess` to $2\%$ accuracy across $r \in [0.1, 5]\,h^{-1}\,\mathrm{Mpc}$ for Euclid richness-selected clusters.[^euclid-2026]
- [mazengo-2026](../sources/mazengo-2026.md) — Tests `Box2` and `Box4` AGN feedback against MaNGA DR17 galaxy demographics and eROSITA/kSZ hot gas fractions.[^mazengo-2026]
- [euclid-2025b](../sources/euclid-2025b.md) — Quantifies line-of-sight projection effects on multi-wavelength cluster observable scatter, skewness, and covariance in `Box2b/hr`.[^euclid-2025b]
- [singh-2025](../sources/singh-2025.md) — Demonstrates approximate self-similarity of rescaled $\widetilde{\Delta\Sigma}(R/R_{200\mathrm{c}})$ profiles in `Box1`.[^singh-2025]
- [euclid-2024b](../sources/euclid-2024b.md) — Tests a two-parameter quasi-adiabatic baryonic HMF correction model against Magneticum and forecasts Euclid cluster count tensions.[^euclid-2024b]
- [grandis-2024](../sources/grandis-2024.md) — Uses Magneticum Pathfinder X-ray miscentering offsets in synthetic shear calibrations for eRASS1 × DES Y3 weak-lensing mass calibration.[^grandis-2024]
- [sommer-2024](../sources/sommer-2024.md) — Measures $2$–$6\%$ weak-lensing mass bias from randomized vs. aligned ICM center proxies in 825 projected `Box2b/hr` halos at $z = 0.67$.[^sommer-2024]
- [to-2024b](../sources/to-2024b.md) — Validates DMB halo-model constraints on baryonic matter-clustering suppression from tSZ cluster mass calibration against Magneticum.[^to-2024b]
- [castro-2021](../sources/castro-2021.md) — Quantifies baryonic shifts on halo mass, linear halo bias, and Euclid-like `CC+CPS` forecasts across four paired `Hydro`/`DMO` boxes.[^castro-2021]
- [grandis-2021b](../sources/grandis-2021b.md) — Develops paired `Box1` hydrodynamical/gravity-only weak-lensing mass bias and scatter calibration for cluster number counts.[^grandis-2021b]
- [bocquet-2016](../sources/bocquet-2016.md) — Calibrates spherical overdensity `Hydro` and `DMonly` halo mass functions across six Magneticum boxes (`4/uhr` to `0/mr`) and evaluates cluster cosmology impacts.[^bocquet-2016]

[^bocquet-2016]: Halo mass function: baryon impact, fitting formulae, and implications for cluster cosmology. Bocquet, Sebastian. 2016.
[^castro-2021]: On the impact of baryons on the halo mass function, bias, and cluster cosmology. Castro, Tiago. 2021.
[^euclid-2024b]: Euclid preparation. XXXIX. The effect of baryons on the halo mass function. Euclid Collaboration. 2024.
[^euclid-2025b]: Euclid preparation: LXVI. Impact of line-of-sight projections on the covariance between galaxy cluster multi-wavelength observable properties: insights from hydrodynamic simulations. Euclid Collaboration. 2025.
[^euclid-2026]: Euclid preparation: CV. CosmoPostProcess: A simulation calibrated framework for weak lensing selection bias in richness-selected galaxy clusters. Euclid Collaboration. 2026.
[^grandis-2021b]: Calibration of bias and scatter involved in cluster mass measurements using optical weak gravitational lensing. Grandis, Sebastian. 2021.
[^grandis-2024]: The SRG/eROSITA All-Sky Survey: Dark Energy Survey year 3 weak gravitational lensing by eRASS1 selected galaxy clusters. Grandis, S.. 2024.
[^mazengo-2026]: What's missing in AGN feedback: Lessons learnt from Magneticum, IllustrisTNG, and Simba. Mazengo, D. T.. 2026.
[^schaye-2023]: The FLAMINGO project: cosmological hydrodynamical simulations for large-scale structure and galaxy cluster surveys. Schaye, Joop. 2023.
[^singh-2025]: Galaxy cluster matter profiles: I. Self-similarity, mass calibration, and observable-mass relation validation employing cluster mass posteriors. Singh, A.. 2025.
[^sommer-2024]: Weak lensing mass bias and the alignment of center proxies. Martin W. Sommer. 2024.
[^springel-2018]: First results from the IllustrisTNG simulations: matter and galaxy clustering. Springel, Volker. 2018.
[^to-2024b]: Deciphering baryonic feedback with galaxy clusters. To, Chun-Hao. 2024.
