---
type: Relationship
title: "DES Y3 Weak Lensing and Galaxy Cross-Correlations with ACT"
description: "Cross-correlating DES Year 3 weak-lensing shapes and galaxy catalogs with Atacama Cosmology Telescope thermal and kinetic Sunyaev-Zel'dovich observations across their ~4600 deg^2 overlap probes cluster mass calibration, baryonic feedback, dark matter self-interactions, splashback boundaries, and selection biases."
tags: ["cluster-cosmology", "weak-lensing", "sunyaev-zeldovich"]
relation: "cross-correlates"
between: ["entities/des-y3", "entities/act"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:50:36Z }
sources:
  - id: "adhikari-2025"
    resource: "../sources/adhikari-2025.md"
    title: "Constraints on Dark Matter Self-interactions from Weak Lensing of Galaxies from the Dark Energy Survey around Clusters from the Atacama Cosmology Telescope Survey"
    author: "human:adhikari-susmita"
    last_modified: 2025-01-01T00:00:00Z
  - id: "bigwood-2024"
    resource: "../sources/bigwood-2024.md"
    title: "Weak lensing combined with the kinetic Sunyaev-Zel'dovich effect: a study of baryonic feedback"
    author: "human:bigwood-l"
    last_modified: 2024-01-01T00:00:00Z
  - id: "shin-2019"
    resource: "../sources/shin-2019.md"
    title: "Measurement of the splashback feature around SZ-selected Galaxy clusters with DES, SPT, and ACT"
    author: "human:shin-t"
    last_modified: 2019-01-01T00:00:00Z
  - id: "shin-2026"
    resource: "../sources/shin-2026.md"
    title: "Weak Lensing Mass Calibration of the ACT DR5 Galaxy Clusters with the DES Year 3 Weak Lensing Data"
    author: "human:shin-t"
    last_modified: 2026-01-01T00:00:00Z
  - id: "srinivasan-2026"
    resource: "../sources/srinivasan-2026.md"
    title: "Brightest Cluster Galaxy ellipticity as proxy for halo shape: Orientation bias, assembly bias, and potential selection effects in SZ-selected clusters"
    author: "human:srinivasan-radhakrishnan"
    last_modified: 2026-01-01T00:00:00Z
---

# DES Y3 Weak Lensing and Galaxy Cross-Correlations with ACT

## Summary

[DES Year 3](../entities/des-y3.md) optical imaging and [Atacama Cosmology Telescope (ACT)](../entities/act.md) millimeter-wave observations share a wide-field sky overlap of $\sim 4552\text{--}4600\ \mathrm{deg}^2$ (with $\sim 4100\ \mathrm{deg}^2$ covered by the [DES Year 3](../entities/des-y3.md) shape catalog), enabling multiwavelength cross-correlations between galaxy tracers, gravitational shear, and Sunyaev-Zel'dovich (SZ) signals.[^adhikari-2025][^shin-2026] Because thermal SZ (tSZ) and kinetic SZ (kSZ) observables probe the ionized intracluster and circumgalactic gas whereas [DES Year 3](../entities/des-y3.md) [weak lensing](../concepts/weak-lensing-deltasigma.md) and galaxy catalogs trace total projected matter and stellar distributions, their joint measurements separate astrophysical gas physics from total gravitational mass and optical selection effects.[^bigwood-2024][^shin-2019][^shin-2026]

Across five cross-correlation studies, pairing [DES Year 3](../entities/des-y3.md) with [ACT](../entities/act.md) (including **ACTPol** (`entities/actpol`, candidate) and **ACT DR5** (`entities/act-dr5`, candidate)) anchors the absolute cluster mass scale and its redshift evolution via [hydrostatic mass bias](../concepts/hydrostatic-mass-bias.md),[^shin-2026] tests dark matter self-interactions from cluster cores to infall scales,[^adhikari-2025] breaks degeneracies between [$S_8$](../concepts/s8-tension.md) and [baryonic feedback](../concepts/baryonic-feedback.md),[^bigwood-2024] confirms $\Lambda$CDM [splashback radius](../concepts/splashback-radius.md) expectations without optical richness selection biases,[^shin-2019] and disentangles orientation-driven [projection effects](../concepts/projection-effects.md) from [halo assembly bias](../concepts/assembly-bias.md) in SZ-selected clusters.[^srinivasan-2026]

## Key Differences

Because this relationship is a cross-correlation between complementary survey observables rather than a direct survey comparison, its scientific leverage arises from combining distinct physical tracers over the shared footprint:

- **Total matter vs. hot gas thermodynamics:** [DES Year 3](../entities/des-y3.md) [Metacalibration](../entities/metacalibration.md) shapes measure total projected mass profiles ($\Delta\Sigma(R)$ or reduced tangential shear) and [cosmic shear](../concepts/cosmic-shear.md) sensitive to $S_8$ and small-scale matter suppression, whereas [ACT](../entities/act.md) tSZ cluster catalogs and kSZ measurements trace integrated electron pressure and momentum in halos.[^adhikari-2025][^bigwood-2024][^shin-2026]
- **SZ selection vs. optical galaxy and richness selection:** SZ selection in [ACT](../entities/act.md) depends on the rounder intracluster gas potential and avoids aperture-induced optical [projection effects](../concepts/projection-effects.md) and [optical selection bias](../concepts/optical-selection-bias.md), providing an independent benchmark against [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters and galaxy density profiles $\Sigma_g(R)$.[^shin-2019][^srinivasan-2026]

## Evidence

- **Cluster weak-lensing mass calibration and hydrostatic bias:** Forward-modeling stacked [DES Year 3](../entities/des-y3.md) reduced tangential shear profiles around 443 **ACT DR5** (`entities/act-dr5`, candidate) clusters (${\rm SNR}_{2.4} > 5.5$, $z \in [0.15, 0.70]$) yields a constant [hydrostatic mass bias](../concepts/hydrostatic-mass-bias.md) of $1 - b = 0.74^{+0.06}_{-0.05}$, with separate redshift-bin fits giving $1 - b = 0.81^{+0.08}_{-0.06}$ at $z \in [0.15, 0.43]$ and $1 - b = 0.58^{+0.06}_{-0.05}$ at $z \in [0.43, 0.70]$.[^shin-2026] Freeing mass and redshift evolution reveals an increasing [hydrostatic mass bias](../concepts/hydrostatic-mass-bias.md) with redshift at $99.95\%$ significance (power-law slope $1.8^{+0.6}_{-0.5}$) and no significant mass trend.[^shin-2026]
- **Constraints on self-interacting dark matter (SIDM):** Cross-correlating [DES Year 3](../entities/des-y3.md) [Metacalibration](../entities/metacalibration.md) shapes with 908 **ACT DR5** (`entities/act-dr5`, candidate) clusters ($\mathrm{SNR} > 4$, $0.15 < z < 0.7$, mean mass $3.1 \times 10^{14}\,h^{-1}M_\odot$) over $0.2\,h^{-1}\mathrm{Mpc} \le R \le 10\,h^{-1}\mathrm{Mpc}$ constrains the elastic isotropic SIDM cross section to $\sigma/m < 1.05\,\mathrm{cm}^2\,\mathrm{g}^{-1}$ at $95\%$ CL.[^adhikari-2025] At $R < 0.4\,h^{-1}\mathrm{Mpc}$, the stacked [$\Delta\Sigma(R)$](../concepts/weak-lensing-deltasigma.md) profile is cuspier than dark-matter-only CDM predictions from **Gadget-2** (`entities/gadget-2`, candidate) simulations and is best fit by the dissipative `dSIDM-600` benchmark ($\sigma/m = \sigma'/m = 1.0\,\mathrm{cm}^2\,\mathrm{g}^{-1}$, $\nu_{\mathrm{loss}} = 600\,\mathrm{km}\,\mathrm{s}^{-1}$).[^adhikari-2025]
- **Joint cosmic shear + kSZ baryonic feedback and $S_8$:** Combining [DES Year 3](../entities/des-y3.md) [cosmic shear](../concepts/cosmic-shear.md) with **ACT DR5** (`entities/act-dr5`, candidate) kSZ measurements stacked on **BOSS CMASS** (`entities/boss-cmass`, candidate) galaxies using the `BCEmu7` baryonification model yields $S_8 = 0.823^{+0.019}_{-0.020}$—higher than WL-only analyses—and prefers stronger [baryonic feedback](../concepts/baryonic-feedback.md) than most hydrodynamical simulations as well as lower halo gas and baryon fractions than X-ray inferences in $M_{500} \approx 10^{13}\,M_\odot$ groups.[^bigwood-2024]
- **Splashback radius around SZ-selected clusters:** Cross-correlating [DES Year 3](../entities/des-y3.md) galaxies with 89 **ACTPol** (`entities/actpol`, candidate) clusters ($0.25 < z < 0.7$, $\mathrm{SNR} > 4$, $\langle z \rangle = 0.49$) and 256 [SPT-SZ](../entities/spt-sz.md) clusters yields [splashback radius](../concepts/splashback-radius.md) measurements statistically consistent with $\Lambda$CDM $N$-body simulations, whereas a mass- and redshift-matched [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) sample gives a $\sim 2\sigma$ smaller $r_{\rm sp}$.[^shin-2019] Splitting [DES Year 3](../entities/des-y3.md) tracer galaxies by color reveals clear splashback steepening for red and green galaxies, while the bluest galaxies follow a nearly featureless power-law infall profile.[^shin-2019]
- **BCG ellipticity, richness orientation boost, and assembly bias:** Matching [ACT](../entities/act.md) and SPT SZ-selected clusters to [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters over $0.15 \le z \le 0.7$ shows that round-BCG clusters exhibit $\lambda_{\rm round} / \lambda_{\rm ellip} \approx 1.10 \pm 0.03$ ($\sim 10\%$ higher [cluster richness](../concepts/cluster-richness.md) at fixed $M_{500}$ and $z$, $>3\sigma$ significance with KS $p = 0.0006$).[^srinivasan-2026] However, stacked [$\Delta\Sigma$](../concepts/weak-lensing-deltasigma.md) and $\Sigma_g$ profiles are nearly identical in the 1-halo regime ($R < 6\,h^{-1}\,\mathrm{Mpc}$) while elliptical-BCG clusters show a significant excess in the 2-halo regime ($R > 6\,h^{-1}\,\mathrm{Mpc}$), alongside $\sim 30\%$ lower projected galaxy concentrations and higher blue galaxy fractions ($f_{\rm blue}$) than round-BCG clusters.[^srinivasan-2026]

## Tradeoffs / Physical Mechanism

- **Degeneracy breaking between gravity, gas physics, and cosmology:** Weak lensing alone suffers from degeneracies between $S_8$ and small-scale matter power suppression ($k > 0.1\,h\,\mathrm{Mpc}^{-1}$, up to $\sim 30\%$ from AGN feedback), which [ACT](../entities/act.md) kSZ gas-distribution constraints break without relying on restrictive simulation priors.[^bigwood-2024] Conversely, [ACT](../entities/act.md) tSZ mass proxies ($M_{\rm SZ}$) inherit X-ray hydrostatic assumptions that [DES Year 3](../entities/des-y3.md) weak lensing calibrates directly, provided systematic uncertainties—multiplicative shear bias, photometric redshift biases, boost factors, [miscentering](../concepts/miscentering.md), and gNFW baryonic feedback—are marginalized in forward models.[^shin-2026]
- **Insensitive to optical richness projection, yet subject to SZ concentration selection:** Because SZ selection is far less sensitive than optical finders to line-of-sight [projection effects](../concepts/projection-effects.md), [ACT](../entities/act.md) clusters recover unbiased $\Lambda$CDM splashback boundaries and clean dark-matter radial profiles across $0.2\text{--}10\,h^{-1}\mathrm{Mpc}$.[^adhikari-2025][^shin-2019] Nevertheless, [DES Year 3](../entities/des-y3.md) lensing and galaxy clustering around matched SZ clusters reveal that older, earlier-forming halos with round BCGs and $\sim 30\%$ higher central galaxy concentrations experience enhanced SZ detectability alongside suppressed 2-halo clustering via [halo assembly bias](../concepts/assembly-bias.md).[^srinivasan-2026]

## Related

- [DES Year 3](../entities/des-y3.md) — Optical weak-lensing shape catalog ([Metacalibration](../entities/metacalibration.md)), [redMaPPer](../entities/redmapper.md) cluster catalog, and galaxy tracer sample
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Millimeter-wave CMB survey providing **ACTPol** (`entities/actpol`, candidate) and **ACT DR5** (`entities/act-dr5`, candidate) tSZ clusters and kSZ measurements
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint optical weak-lensing and SZ mass calibration framework
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Mass bias $1 - b$ between X-ray/SZ hydrostatic masses and weak-lensing true mass
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN gas ejection constrained jointly by [DES Year 3](../entities/des-y3.md) cosmic shear and [ACT](../entities/act.md) kSZ
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Stacked $\Delta\Sigma(R)$ observable used for SIDM, mass calibration, and assembly-bias tests
- [Splashback Radius](../concepts/splashback-radius.md) — Physical halo boundary measured via [DES Year 3](../entities/des-y3.md) galaxy profiles around [ACT](../entities/act.md) SZ clusters
- [Halo Assembly Bias](../concepts/assembly-bias.md) — Formation-time dependence of 2-halo clustering and SZ selection revealed in DES Y3 $\times$ ACT/SPT splits

## Source History

- [shin-2019](../sources/shin-2019.md) — Cross-correlated [DES Year 3](../entities/des-y3.md) galaxies with 89 **ACTPol** (`entities/actpol`, candidate) and 256 [SPT-SZ](../entities/spt-sz.md) clusters to measure $r_{\rm sp}$ in agreement with $\Lambda$CDM simulations.
- [bigwood-2024](../sources/bigwood-2024.md) — Combined [DES Year 3](../entities/des-y3.md) cosmic shear with **ACT DR5** (`entities/act-dr5`, candidate) kSZ stacked on **BOSS CMASS** (`entities/boss-cmass`, candidate) galaxies to jointly constrain $S_8$ and baryonic feedback.
- [adhikari-2025](../sources/adhikari-2025.md) — Cross-correlated [DES Year 3](../entities/des-y3.md) [Metacalibration](../entities/metacalibration.md) weak lensing with 908 **ACT DR5** (`entities/act-dr5`, candidate) clusters to constrain elastic and dissipative SIDM.
- [shin-2026](../sources/shin-2026.md) — Calibrated the mass scale and redshift evolution of $1 - b$ for 443 **ACT DR5** (`entities/act-dr5`, candidate) clusters using [DES Year 3](../entities/des-y3.md) tangential shear.
- [srinivasan-2026](../sources/srinivasan-2026.md) — Matched [ACT](../entities/act.md) and SPT SZ clusters to [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) and weak-lensing profiles by BCG ellipticity, detecting a $\sim 10\%$ richness orientation boost and 2-halo assembly bias.

[^adhikari-2025]: Constraints on Dark Matter Self-interactions from Weak Lensing of Galaxies from the Dark Energy Survey around Clusters from the Atacama Cosmology Telescope Survey. Adhikari, Susmita. 2025.
[^bigwood-2024]: Weak lensing combined with the kinetic Sunyaev-Zel'dovich effect: a study of baryonic feedback. Bigwood, L. 2024.
[^shin-2019]: Measurement of the splashback feature around SZ-selected Galaxy clusters with DES, SPT, and ACT. Shin, T. 2019.
[^shin-2026]: Weak Lensing Mass Calibration of the ACT DR5 Galaxy Clusters with the DES Year 3 Weak Lensing Data. Shin, T. 2026.
[^srinivasan-2026]: Brightest Cluster Galaxy ellipticity as proxy for halo shape: Orientation bias, assembly bias, and potential selection effects in SZ-selected clusters. Srinivasan, Radhakrishnan. 2026.
