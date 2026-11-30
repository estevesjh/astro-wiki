---
type: Overview
title: "Halo Model, Splashback & Mock Simulations"
description: "Synthesis of halo mass function calibration, emulator-based 1h/2h halo modeling, splashback and assembly bias systematics, baryonic feedback, and cosmological simulation and mock suites."
tags: ["overview", "halo-model"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:51:16Z }
sources:
  - id: "alam-2017"
    resource: "../sources/alam-2017.md"
    title: "The clustering of galaxies in the completed SDSS-III Baryon Oscillation Spectroscopic Survey: cosmological analysis of the DR12 galaxy sample"
    author: "human:alam-shadab"
    last_modified: 2017-01-01T00:00:00Z
  - id: "busch-2017"
    resource: "../sources/busch-2017.md"
    title: "Assembly bias and splashback in galaxy clusters"
    author: "human:busch-philipp"
    last_modified: 2017-01-01T00:00:00Z
  - id: "springel-2018"
    resource: "../sources/springel-2018.md"
    title: "First results from the IllustrisTNG simulations: matter and galaxy clustering"
    author: "human:springel-volker"
    last_modified: 2018-01-01T00:00:00Z
  - id: "mcclintock-2019a"
    resource: "../sources/mcclintock-2019a.md"
    title: "The Aemulus Project. II. Emulating the Halo Mass Function"
    author: "human:mcclintock-thomas"
    last_modified: 2019-01-01T00:00:00Z
  - id: "schneider-2019"
    resource: "../sources/schneider-2019.md"
    title: "Quantifying baryon effects on the matter power spectrum and the weak lensing shear correlation"
    author: "human:schneider-aurel"
    last_modified: 2019-01-01T00:00:00Z
  - id: "du-mas-des-bourboux-2020"
    resource: "../sources/du-mas-des-bourboux-2020.md"
    title: "The Completed SDSS-IV Extended Baryon Oscillation Spectroscopic Survey: Baryon Acoustic Oscillations with Lyα Forests"
    author: "human:du-mas-des-bourboux-helion"
    last_modified: 2020-01-01T00:00:00Z
  - id: "castro-2021"
    resource: "../sources/castro-2021.md"
    title: "On the impact of baryons on the halo mass function, bias, and cluster cosmology"
    author: "human:castro-tiago"
    last_modified: 2021-01-01T00:00:00Z
  - id: "akino-2022"
    resource: "../sources/akino-2022.md"
    title: "HSC-XXL: Baryon budget of the 136 XXL groups and clusters"
    author: "human:akino-daichi"
    last_modified: 2022-01-01T00:00:00Z
  - id: "miyatake-2022"
    resource: "../sources/miyatake-2022.md"
    title: "Cosmological inference from an emulator based halo model. II. Joint analysis of galaxy-galaxy weak lensing and galaxy clustering from HSC-Y1 and SDSS"
    author: "human:miyatake-hironao"
    last_modified: 2022-01-01T00:00:00Z
  - id: "euclid-2023"
    resource: "../sources/euclid-2023.md"
    title: "Euclid preparation. XXIV. Calibration of the halo mass function in Λ(ν)CDM cosmologies"
    author: "human:euclid-collaboration"
    last_modified: 2023-01-01T00:00:00Z
  - id: "schaye-2023"
    resource: "../sources/schaye-2023.md"
    title: "The FLAMINGO project: cosmological hydrodynamical simulations for large-scale structure and galaxy cluster surveys"
    author: "human:schaye-joop"
    last_modified: 2023-01-01T00:00:00Z
  - id: "miyatake-2023"
    resource: "../sources/miyatake-2023.md"
    title: "Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the emulator based halo model"
    author: "human:miyatake-hironao"
    last_modified: 2023-01-01T00:00:00Z
  - id: "euclid-2024b"
    resource: "../sources/euclid-2024b.md"
    title: "Euclid preparation. XXXIX. The effect of baryons on the halo mass function"
    author: "human:euclid-collaboration"
    last_modified: 2024-01-01T00:00:00Z
  - id: "to-2024a"
    resource: "../sources/to-2024a.md"
    title: "Buzzard to Cardinal: Improved Mock Catalogs for Large Galaxy Surveys"
    author: "human:to-chun-hao"
    last_modified: 2024-01-01T00:00:00Z
  - id: "to-2024b"
    resource: "../sources/to-2024b.md"
    title: "Deciphering baryonic feedback with galaxy clusters"
    author: "human:to-chun-hao"
    last_modified: 2024-01-01T00:00:00Z
  - id: "bigwood-2024"
    resource: "../sources/bigwood-2024.md"
    title: "Weak lensing combined with the kinetic Sunyaev-Zel'dovich effect: a study of baryonic feedback"
    author: "human:bigwood-l"
    last_modified: 2024-01-01T00:00:00Z
  - id: "mazengo-2026"
    resource: "../sources/mazengo-2026.md"
    title: "What's missing in AGN feedback: Lessons learnt from Magneticum, IllustrisTNG, and Simba"
    author: "human:mazengo-d-t"
    last_modified: 2026-01-01T00:00:00Z
  - id: "liu-2026b"
    resource: "../sources/liu-2026b.md"
    title: "Model-Independent Measurement of Baryon Gas Fractions through Galaxy-Galaxy Lensing and the Kinematic Sunyaev-Zel'dovich Effect"
    author: "human:liu-r-henry"
    last_modified: 2026-01-01T00:00:00Z
---

# Halo Model, Splashback & Mock Simulations

## Big Picture

Modern [Cluster Cosmology](../concepts/cluster-cosmology.md) and large-scale structure (LSS) analyses bridge linear perturbation theory and the deeply nonlinear small-scale regime through calibrated halo statistics, emulator-backed [Halo Model](../concepts/halo-model.md) frameworks, and cosmological simulation and mock suites.[^mcclintock-2019a][^miyatake-2022][^schaye-2023] On linear and [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) (BAO) scales, completed spectroscopic surveys such as [SDSS](../entities/sdss.md)-III/[BOSS](../entities/boss.md) DR12 (1.2 million galaxies over $9329\,\mathrm{deg}^2$, measuring transverse and radial distance scales to $1.0\%$ and $1.6\%$ and $f\sigma_8$ to $\le 9.2\%$ per bin) and SDSS-IV eBOSS DR16 Ly$\alpha$ forests at $z \approx 2.4$ tightly anchor background expansion and linear growth within $\Lambda\mathrm{CDM}$.[^alam-2017][^du-mas-des-bourboux-2020] Extracting cosmological information from galaxy cluster counts, [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md), and [Cosmic Shear](../concepts/cosmic-shear.md) on mildly nonlinear and 1-halo scales ($R \lesssim 1\text{--}30\,h^{-1}\mathrm{Mpc}$ or $k > 0.1\,h\,\mathrm{Mpc}^{-1}$), however, requires sub-percent control over the [Halo Mass Function](../concepts/halo-mass-function.md), non-universal halo clustering, observational [Projection Effects](../concepts/projection-effects.md), and [Baryonic Feedback](../concepts/baryonic-feedback.md).[^mcclintock-2019a][^euclid-2023][^bigwood-2024]

To meet Stage-III and Stage-IV survey requirements across [DES](../entities/des.md), [HSC](../entities/hsc.md), [Euclid](../entities/euclid.md), [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), and [Roman](../entities/roman.md), the field has converged on three complementary pillars.[^euclid-2023][^to-2024a][^to-2024b] First, $N$-body emulators—including the **Aemulus** (`entities/aemulus`, candidate) HMF emulator, the [Euclid](../entities/euclid.md) $\Lambda(\nu)\mathrm{CDM}$ HMF calibration, and [Dark Emulator](../entities/dark-emulator.md)—replace universal analytic fits with percent-level predictions that capture non-universality and 1-halo/2-halo transitions down to quasi-nonlinear scales.[^mcclintock-2019a][^miyatake-2022][^euclid-2023] Second, wide-field synthetic sky catalogs such as [Cardinal](../entities/cardinal.md) (superseding [Buzzard](../entities/buzzard.md)) validate cluster finders and quantify how [Projection Effects](../concepts/projection-effects.md) mimic [Halo Assembly Bias](../concepts/assembly-bias.md) and alter apparent [Splashback Radius](../concepts/splashback-radius.md) signatures.[^busch-2017][^to-2024a] Third, large-volume hydrodynamical simulations ([IllustrisTNG](../entities/illustristng.md), [Magneticum](../entities/magneticum.md), **SIMBA** (`entities/simba`, candidate), and [FLAMINGO](../entities/flamingo.md)) and analytical baryonic correction models (`BCEmu`, DMB halo models, and quasi-adiabatic mass corrections) quantify how active galactic nuclei (AGN) gas expulsion shifts halo masses and suppresses small-scale matter power by $15\text{--}25\%$ around $k \sim 10\,h\,\mathrm{Mpc}^{-1}$.[^schneider-2019][^schaye-2023][^euclid-2024b]

## Key Concepts

- [Halo Mass Function](../concepts/halo-mass-function.md) — Calibrating $dn/dM$ to better than $1\%$ for cluster-mass halos ($M > 3 \times 10^{13}\,M_\odot$, or $> 4 \times 10^{13}\,M_\odot$ with massive neutrinos) exposes explicit non-universality with redshift, $\Omega_{\rm m}$, $\sigma_8$, power-spectrum shape, and halo-finder definition, while baryonic gas expulsion shifts virial and overdensity masses enough to bias $(\Omega_{\rm m}, \sigma_8)$ at $>3\sigma$ in [Euclid](../entities/euclid.md)-like forecasts if uncorrected.[^mcclintock-2019a][^castro-2021][^euclid-2023][^euclid-2024b]
- [Halo Model](../concepts/halo-model.md) — Combining $N$-body-trained [Dark Emulator](../entities/dark-emulator.md) predictions with [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) (HOD) parameterizations models galaxy-galaxy lensing ($\Delta\Sigma$) and projected clustering ($w_{\rm p}$ / $w_{gg}$) across the 1-halo to 2-halo regime ($2\text{--}30\,h^{-1}\mathrm{Mpc}$), while dark matter + baryon (DMB) and baryonification halo models decompose small-scale matter clustering into gas, stellar, collisionless, and 2-halo components.[^schneider-2019][^miyatake-2022][^miyatake-2023][^to-2024b]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Couples dark-matter halo statistics to observed luminosity-limited lens samples (such as [SDSS](../entities/sdss.md) LOWZ and CMASS) using $\sim 20$ nuisance parameters in emulator-based $2\times 2\mathrm{pt}$ and $3\times 2\mathrm{pt}$ analyses, enabling cosmological inference in the presence of galaxy bias uncertainties.[^miyatake-2022][^miyatake-2023]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN heating and gas ejection deplete group-scale halos ($M_{500} \sim 10^{13}\,M_\odot$) to roughly $20\text{--}50\%$ of the universal baryon fraction $\Omega_b/\Omega_m$, damping the matter power spectrum by up to $\approx 20\text{--}25\%$ on small scales ($k \sim 10\,h\,\mathrm{Mpc}^{-1}$) and suppressing the HMF by up to $\approx 20\%$.[^springel-2018][^schneider-2019][^akino-2022][^schaye-2023][^mazengo-2026]
- [Splashback Radius](../concepts/splashback-radius.md) — Physical halo boundary traced by the steepest logarithmic slope of cluster density profiles, whose apparent location and dependence on projected member concentration $c_{\rm gal}$ in [SDSS](../entities/sdss.md) [redMaPPer](../entities/redmapper.md) clusters can be strongly imprinted by the cluster-identification limiting radius $R_c$ and $c_{\rm gal}$ selection.[^busch-2017]
- [Halo Assembly Bias](../concepts/assembly-bias.md) — Secondary dependence of halo clustering on formation history or concentration at fixed mass; forward modeling in the **Millennium Simulation** (`entities/millennium-simulation`, candidate) shows that strong 2D bias splits ($b_{\rm lo}/b_{\rm hi} \sim 1.5$) in projected optical catalogs largely reflect line-of-sight [Projection Effects](../concepts/projection-effects.md) rather than the much weaker 3D signal ($b \sim 1.15$).[^busch-2017]
- [Projection Effects](../concepts/projection-effects.md) — Foreground and background galaxy groups aligned along the line of sight preferentially contaminate low-concentration optical clusters, inflating 2D assembly bias measurements and biasing richness-selected cluster counts and lensing profiles.[^busch-2017][^to-2024a]
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Stacked excess surface mass density $\Delta\Sigma(R)$ traces the halo-matter cross-correlation across $3\text{--}30\,h^{-1}\mathrm{Mpc}$ in [HSC](../entities/hsc.md) $\times$ [SDSS](../entities/sdss.md) $2\times 2\mathrm{pt}$ and $3\times 2\mathrm{pt}$ cosmology, calibrates group/cluster baryon budgets within $r_{500}^{\rm WL}$, and—when paired with identical compensated aperture filters on kSZ maps—yields model-independent radial gas fraction profiles $f_{\rm gas}(R)$.[^akino-2022][^miyatake-2022][^miyatake-2023][^liu-2026b]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Two-point shear correlations $\xi_{\pm}(\vartheta)$ are acutely sensitive to matter clustering below $1\,h^{-1}\mathrm{Mpc}$; conservatively discarding feedback-contaminated scales removes roughly one-third of the signal-to-noise in [DES-Y1](../entities/des-y1.md) and [DES-Y3](../entities/des-y3.md), while differing baryonic model assumptions shift inferred $S_8$ by $\sim 0.5\text{--}2\sigma$.[^bigwood-2024][^to-2024b]
- [S8 Tension](../concepts/s8-tension.md) — Emulator-based [HSC-Y3](../entities/hsc-y3.md) $\times$ [SDSS](../entities/sdss.md) $3\times 2\mathrm{pt}$ modeling finds $S_8 = 0.763^{+0.040}_{-0.036}$ ($\sim 2.5\sigma$ below [Planck](../entities/planck.md)), whereas joint [DES-Y3](../entities/des-y3.md) weak lensing + kSZ constraints that allow stronger baryonic feedback shift $S_8$ upward relative to weak-lensing-only analyses.[^miyatake-2023][^bigwood-2024]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) and [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Standard-ruler distance and anisotropic growth measurements from [BOSS](../entities/boss.md) DR12 and SDSS-IV eBOSS DR16 Ly$\alpha$ forests provide high-precision geometric and linear-growth anchors complementary to nonlinear halo-model probes.[^alam-2017][^du-mas-des-bourboux-2020]
- **Subhalo Abundance Matching (SHAM)** (`concepts/subhalo-abundance-matching`, candidate) and **Conditional Abundance Matching (CAM)** (`concepts/conditional-abundance-matching`, candidate) — Galaxy-halo connection techniques extended in [Cardinal](../entities/cardinal.md) with orphan subhalos and [DES-Y3](../entities/des-y3.md) photometric color matching to recover small-scale galaxy clustering ($<1\,h^{-1}\mathrm{Mpc}$) and [redMaPPer](../entities/redmapper.md) abundances.[^to-2024a]

## Key Entities

- [Dark Emulator](../entities/dark-emulator.md) — $N$-body-trained emulator package predicting halo-matter and halo-halo statistics down to mildly nonlinear scales, paired with HOD models in HSC-Y1 and [HSC-Y3](../entities/hsc-y3.md) $\times$ [SDSS](../entities/sdss.md) cosmological analyses.[^miyatake-2022][^miyatake-2023]
- **Aemulus** (`entities/aemulus`, candidate) — Suite of 40 training and 35 validation $N$-body simulations ($L = 1050\,h^{-1}\mathrm{Mpc}$, $1400^3$ particles) spanning a 7-parameter $w\mathrm{CDM}$ space to emulate the $M_{200\mathrm{b}}$ HMF with sub-percent power-law accuracy.[^mcclintock-2019a]
- **Piccolo** (`entities/piccolo`, candidate) — Nine-cosmology $N$-body calibration suite achieving percent-level convergence for the [Euclid](../entities/euclid.md) $\Lambda(\nu)\mathrm{CDM}$ HMF, tested alongside multiple gravity solvers including **RAMSES** (`entities/ramses`, candidate), which systematically underpredicts halos at $M \lesssim 10^{14}\,M_\odot$ at lower resolutions.[^euclid-2023]
- [Buzzard](../entities/buzzard.md) and [Cardinal](../entities/cardinal.md) — Wide-field synthetic sky catalog lineage for [DES](../entities/des.md), [DESI](../entities/desi.md), and [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md); [Cardinal](../entities/cardinal.md) spans one-quarter of the sky to $z = 2.35$ ($m_r = 27$) across three lightcone boxes (`L1`–`L3`) and fixes [Buzzard](../entities/buzzard.md) v2.0's $3\text{--}4\times$ [redMaPPer](../entities/redmapper.md) cluster deficit.[^to-2024a]
- **Millennium Simulation** (`entities/millennium-simulation`, candidate) — $N$-body simulation populated with semi-analytic galaxies at $z = 0.24$ used to test projected [redMaPPer](../entities/redmapper.md)-like cluster selection, [Halo Assembly Bias](../concepts/assembly-bias.md), and [Splashback Radius](../concepts/splashback-radius.md) biases.[^busch-2017]
- [FLAMINGO](../entities/flamingo.md) — Virgo Consortium hydrodynamical simulation suite built with SWIFT and calibrated via `swift-emulator` to the $z=0$ stellar mass function, $z \approx 0.1\text{--}0.3$ cluster gas fractions, and black-hole–stellar-mass relation across 12 $(1\,\mathrm{Gpc})^3$ astrophysics and cosmology variations; its fiducial run closely tracks [DESI](../entities/desi.md) DR2 $\times$ [ACT](../entities/act.md) $\times$ [HSC-Y3](../entities/hsc-y3.md) kSZ+GGL $f_{\rm gas}(R)$ measurements.[^schaye-2023][^liu-2026b]
- [Magneticum](../entities/magneticum.md) — Hydrodynamical and paired DMO simulation suite spanning boxes from $48$ to $2688\,\mathrm{Mpc}/h$; used to separate direct clustering effects from halo mass shifts in the HMF, validate DMB and quasi-adiabatic baryonic corrections, and match [eROSITA](../entities/erosita.md) group gas fractions (though with excessive galaxy quenching).[^castro-2021][^euclid-2024b][^to-2024b][^mazengo-2026]
- [IllustrisTNG](../entities/illustristng.md) (and [Illustris](../entities/illustris.md)) — AREPO magnetohydrodynamical suite (`TNG300` at $205\,h^{-1}\mathrm{Mpc}$ and `TNG100` at $75\,h^{-1}\mathrm{Mpc}$) featuring low-accretion kinetic AGN feedback; matches [SDSS](../entities/sdss.md) $z \simeq 0.1$ galaxy clustering, the **MaNGA** (`entities/manga`, candidate) star-forming main sequence, and the $28\%$ green valley fraction, while retaining higher hot gas fractions in groups than [Magneticum](../entities/magneticum.md) and bracketing kSZ+GGL observations from above at small radii.[^springel-2018][^mazengo-2026][^liu-2026b]
- **SIMBA** (`entities/simba`, candidate) — Hydrodynamical simulation suite compared alongside [Magneticum](../entities/magneticum.md) and [IllustrisTNG](../entities/illustristng.md), exhibiting intermediate group gas fractions relative to [eROSITA](../entities/erosita.md) while over-quenching central and satellite galaxies relative to **MaNGA** (`entities/manga`, candidate) DR17.[^mazengo-2026][^liu-2026b]
- [DES](../entities/des.md) ([DES-Y1](../entities/des-y1.md), [DES-Y3](../entities/des-y3.md)), [HSC](../entities/hsc.md) ([HSC-Y3](../entities/hsc-y3.md)), [SDSS](../entities/sdss.md) ([BOSS](../entities/boss.md)), [DESI](../entities/desi.md), [ACT](../entities/act.md), [SPT-3G](../entities/spt-3g.md), [eROSITA](../entities/erosita.md), [*XMM-Newton*](../entities/xmm-newton.md), and [Euclid](../entities/euclid.md) — Observational surveys and facilities providing the clustering, weak lensing, X-ray, and SZ datasets that calibrate and test halo-model and feedback prescriptions.[^alam-2017][^akino-2022][^euclid-2023][^bigwood-2024][^to-2024b][^liu-2026b]

## Relationships

- [Cardinal Supersedes Buzzard](../relationships/cardinal-supersedes-buzzard.md) — [Cardinal](../entities/cardinal.md) resolves [Buzzard](../entities/buzzard.md) v2.0's suppressed $<1\,h^{-1}\mathrm{Mpc}$ clustering and $3\text{--}4\times$ deficit in [redMaPPer](../entities/redmapper.md) counts through orphan-augmented SHAM calibrated on [SDSS](../entities/sdss.md) DR7 $w_{\rm gg}$ and $w_{\rm cg}$, improved environmental color assignment, Poisson flux noise, small-scale shear corrections, and a [DES-Y3](../entities/des-y3.md) CAM afterburner.[^to-2024a]
- [Projection Effects Biases Assembly Bias](../relationships/projection-effects-biases-assembly-bias.md) and [Splashback Radius Cross-Correlates Assembly Bias](../relationships/splashback-radius-cross-correlates-assembly-bias.md) — Forward-modeled **Millennium Simulation** (`entities/millennium-simulation`, candidate) projections (`CS60`, `CS120`, `CS250`) show that foreground/background line-of-sight contamination of low-concentration clusters inflates 2D assembly bias ($b_{\rm lo}/b_{\rm hi} \sim 1.5$ vs. 3D $b \sim 1.15$), while the cluster-finding radius $R_c$ and concentration splitting imprint artificial splashback-like slope minima.[^busch-2017]
- [Baryonic Feedback Biases Cosmic Shear](../relationships/baryonic-feedback-biases-cosmic-shear.md) — Hydrodynamical AGN gas expulsion suppresses small-scale matter power ($15\text{--}25\%$ at $k \sim 10\,h\,\mathrm{Mpc}^{-1}$) and shifts virial halo masses; in [DES-Y3](../entities/des-y3.md) cosmic shear, different feedback models shift $S_8$ by $\sim 0.5\text{--}2\sigma$, whereas in [Euclid](../entities/euclid.md) cluster counts, ignoring baryons creates Index of Inconsistency tensions of $1.8 \pm 0.1$ (TNG300) to $4.1 \pm 0.2$ ([Magneticum](../entities/magneticum.md)) under a $1\%$ richness–mass prior unless corrected via a quasi-adiabatic baryon-fraction model.[^schneider-2019][^castro-2021][^bigwood-2024][^euclid-2024b]
- [Weak Lensing DeltaSigma Calibrates Hydrostatic Mass Bias](../relationships/weak-lensing-deltasigma-calibrates-hydrostatic-mass-bias.md) and cluster tSZ mass calibration — Weak-lensing masses within $r_{500}^{\rm WL}$ anchor group/cluster baryon budgets across $10^{13}\text{--}10^{15}\,M_\odot$ (revealing a gas mass slope $\beta = 1.29^{+0.16}_{-0.10}$ steeper than self-similar unity), while weak-lensing-calibrated tSZ masses $\langle M | Y_{500c} \rangle$ in massive clusters ($7\%$ of the cosmic matter budget) constrain the $1\,h^{-1}\mathrm{Mpc}$ matter correlation suppression to $\simeq 2\%$ and keep $S_8$ biases below $0.3\sigma$ for [DES-Y3](../entities/des-y3.md) and LSST-Y1.[^akino-2022][^to-2024b]
- Halo mass shift vs. intrinsic clustering invariance — Paired Hydro and DMO [Magneticum](../entities/magneticum.md) runs demonstrate that baryonic physics alters large-scale linear halo clustering directly by less than $0.3\%$ (consistent with null), meaning baryons modify the HMF and halo bias almost entirely indirectly by shifting individual halo masses (downward at low $z$ due to AGN feedback, reversing at low masses around $z \simeq 2$ due to rapid cooling).[^castro-2021]

## Open Questions and Contradictions

- **Galaxy Demographics vs. Group Gas Fractions in AGN Feedback:** No current subgrid AGN feedback model simultaneously matches both hot gas expulsion and local galaxy populations: [Magneticum](../entities/magneticum.md) reproduces [eROSITA](../entities/erosita.md) group gas fractions ($20\text{--}40\%$ of cosmic baryon fraction at $10^{12}\text{--}10^{14}\,M_\odot$) and **SIMBA** (`entities/simba`, candidate) provides an intermediate match, yet both severely over-quench central and satellite galaxies and deplete the green valley; conversely, [IllustrisTNG](../entities/illustristng.md)100 matches the **MaNGA** (`entities/manga`, candidate) star-forming main sequence, $28\%$ green valley fraction, and stellar-to-halo mass relation, yet retains too much hot gas in massive groups and poor clusters.[^mazengo-2026]
- **WL + kSZ vs. X-Ray Feedback Strength:** Joint [DES-Y3](../entities/des-y3.md) cosmic shear and **Atacama Cosmology Telescope DR5** (`entities/act-dr5`, candidate) kSZ measurements (`BCEmu7`) prefer stronger mean baryonic feedback and lower gas/baryon fractions in $M_{500} \approx 10^{13}\,M_\odot$ groups than predicted by most hydrodynamical simulations or inferred from X-ray samples, whereas model-independent [HSC-Y3](../entities/hsc-y3.md) GGL + [ACT](../entities/act.md) DR6 kSZ ratios on [DESI](../entities/desi.md) DR2 BGS and LRGs track fiducial [FLAMINGO](../entities/flamingo.md) closely while being bracketed by Illustris-1 and TNG300-1 at small radii.[^bigwood-2024][^liu-2026b]
- **Stage-IV HMF Definition and Baryonic Error Budgets:** For [Euclid](../entities/euclid.md), LSST-Y10, and [Roman](../entities/roman.md), statistical HMF emulation uncertainties are subdominant, but discrepancies across halo-finder definitions become comparable to formal cosmological errors once richness–mass calibration reaches $<3\%$ precision, and DMB halo-model uncertainties still inflate Stage-IV $S_8$ cosmic shear uncertainties by $>0.5\sigma$ without joint cluster or gas-profile constraints.[^mcclintock-2019a][^euclid-2023][^to-2024b]
- **Hydrostatic Bias and X-Ray Calibration Spread:** Constraining baryonic correction parameters such as the gas ejection radius ($\theta_{\rm ej} = 2\text{--}8$) from X-ray group gas fractions remains degenerate with an assumed $0\text{--}40\%$ [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md), motivating weak-lensing-anchored overdensity radii ($r_{500}^{\rm WL}$) and direct kSZ + GGL measurements.[^schneider-2019][^akino-2022][^liu-2026b]
- **Projection-Induced Degeneracies in Optical Clusters:** Separating physical [Halo Assembly Bias](../concepts/assembly-bias.md) and true [Splashback Radius](../concepts/splashback-radius.md) caustics from line-of-sight [Projection Effects](../concepts/projection-effects.md) and [Optical Selection Bias](../concepts/optical-selection-bias.md) in [redMaPPer](../entities/redmapper.md) catalogs remains essential, requiring forward-modeled mock suites such as [Cardinal](../entities/cardinal.md).[^busch-2017][^to-2024a]

[^alam-2017]: The clustering of galaxies in the completed SDSS-III Baryon Oscillation Spectroscopic Survey: cosmological analysis of the DR12 galaxy sample. Shadab Alam et al. 2017.
[^busch-2017]: Assembly bias and splashback in galaxy clusters. Philipp Busch. 2017.
[^springel-2018]: First results from the IllustrisTNG simulations: matter and galaxy clustering. Volker Springel et al. 2018.
[^mcclintock-2019a]: The Aemulus Project. II. Emulating the Halo Mass Function. Thomas McClintock et al. 2019.
[^schneider-2019]: Quantifying baryon effects on the matter power spectrum and the weak lensing shear correlation. Aurel Schneider et al. 2019.
[^du-mas-des-bourboux-2020]: The Completed SDSS-IV Extended Baryon Oscillation Spectroscopic Survey: Baryon Acoustic Oscillations with Lyα Forests. Hélion du Mas des Bourboux et al. 2020.
[^castro-2021]: On the impact of baryons on the halo mass function, bias, and cluster cosmology. Tiago Castro et al. 2021.
[^akino-2022]: HSC-XXL: Baryon budget of the 136 XXL groups and clusters. Daichi Akino et al. 2022.
[^miyatake-2022]: Cosmological inference from an emulator based halo model. II. Joint analysis of galaxy-galaxy weak lensing and galaxy clustering from HSC-Y1 and SDSS. Hironao Miyatake et al. 2022.
[^euclid-2023]: Euclid preparation. XXIV. Calibration of the halo mass function in Λ(ν)CDM cosmologies. Euclid Collaboration. 2023.
[^schaye-2023]: The FLAMINGO project: cosmological hydrodynamical simulations for large-scale structure and galaxy cluster surveys. Joop Schaye et al. 2023.
[^miyatake-2023]: Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the emulator based halo model. Hironao Miyatake et al. 2023.
[^euclid-2024b]: Euclid preparation. XXXIX. The effect of baryons on the halo mass function. Euclid Collaboration. 2024.
[^to-2024a]: Buzzard to Cardinal: Improved Mock Catalogs for Large Galaxy Surveys. Chun-Hao To et al. 2024.
[^to-2024b]: Deciphering baryonic feedback with galaxy clusters. Chun-Hao To et al. 2024.
[^bigwood-2024]: Weak lensing combined with the kinetic Sunyaev-Zel'dovich effect: a study of baryonic feedback. L. Bigwood et al. 2024.
[^mazengo-2026]: What's missing in AGN feedback: Lessons learnt from Magneticum, IllustrisTNG, and Simba. D. T. Mazengo et al. 2026.
[^liu-2026b]: Model-Independent Measurement of Baryon Gas Fractions through Galaxy-Galaxy Lensing and the Kinematic Sunyaev-Zel'dovich Effect. R. Henry Liu et al. 2026.
