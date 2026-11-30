---
type: Concept
title: "AGN Feedback"
description: "Energy, momentum, and radiation injected by accreting supermassive black holes that expel gas from galaxy group and cluster cores, regulate central star formation, and suppress the halo mass function."
tags: ["physical-effect", "galaxy-evolution"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:29:59Z }
sources:
  - id: "calzadilla-2024"
    resource: "../sources/calzadilla-2024.md"
    title: "The SPT-Chandra BCG Spectroscopic Survey. I. Evolution of the Entropy Threshold for ICM Cooling and AGN Feedback in Galaxy Clusters over the Last 10 Gyr"
    author: "human:calzadilla-michael-s"
    last_modified: 2024-01-01T00:00:00Z
  - id: "cui-2014"
    resource: "../sources/cui-2014.md"
    title: "The effect of AGN feedback on the halo mass function"
    author: "human:weiguang-cui"
    last_modified: 2014-01-01T00:00:00Z
  - id: "davies-2026"
    resource: "../sources/davies-2026.md"
    title: "The influence of feedback on the baryonic content of haloes in the COLIBRE simulations"
    author: "human:davies-jonathan-j"
    last_modified: 2026-01-01T00:00:00Z
  - id: "mazengo-2026"
    resource: "../sources/mazengo-2026.md"
    title: "What's missing in AGN feedback: Lessons learnt from Magneticum, IllustrisTNG, and Simba"
    author: "human:mazengo-d-t"
    last_modified: 2026-01-01T00:00:00Z
  - id: "pierce-2010"
    resource: "../sources/pierce-2010.md"
    title: "Host galaxy colour gradients and accretion disc obscuration in AEGIS z ~ 1 X-ray-selected active galactic nuclei"
    author: "human:pierce-c-m"
    last_modified: 2010-01-01T00:00:00Z
  - id: "pop-2022"
    resource: "../sources/pop-2022.md"
    title: "Sunyaev-Zel'dovich effect and X-ray scaling relations of galaxies, groups and clusters in the IllustrisTNG simulations"
    author: "human:ana-roxana-pop"
    last_modified: 2022-01-01T00:00:00Z
  - id: "salim-2007"
    resource: "../sources/salim-2007.md"
    title: "UV Star Formation Rates in the Local Universe"
    author: "human:salim-samir"
    last_modified: 2007-01-01T00:00:00Z
  - id: "somboonpanyakul-2021"
    resource: "../sources/somboonpanyakul-2021.md"
    title: "The Clusters Hiding in Plain Sight (CHiPS) Survey: Complete Sample of Extreme BCG Clusters"
    author: "human:somboonpanyakul-taweewat"
    last_modified: 2021-01-01T00:00:00Z
---

# AGN Feedback

## Definition

**AGN feedback** is the energetic coupling between an active galactic nucleus (AGN)—powered by gas accretion onto a supermassive black hole—and the surrounding interstellar, circumgalactic, and intracluster medium (ICM).[^cui-2014][^mazengo-2026] In cosmological hydrodynamical simulations and galaxy-evolution theory, AGN feedback regulates central star formation and drives gas out of dark matter halos across group and cluster mass scales ($M_{\mathrm{h}} \approx 10^{12}\text{--}10^{14}\,M_\odot$ and above).[^cui-2014][^mazengo-2026] Observationally, it manifests both as radio-loud mechanical activity in [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) (BCGs) and as depleted hot-gas fractions in galaxy groups relative to the cosmic baryon fraction.[^calzadilla-2024][^mazengo-2026]

## Mathematical Formulation

In the supporting cosmological simulation and observational studies, the net physical impact of AGN feedback on halo structure and abundance is characterized through two principal observables rather than a single universal subgrid equation:

- **Halo gas mass fraction–halo mass relation ($f_{\mathrm{gas}}^{200}\text{--}M_{200}$):** The baryon retention of halos within the spherical overdensity radius $R_{200}$ is quantified via $f_{\mathrm{gas}}^{200}$ as a function of $M_{200}$, where [eROSITA](../entities/erosita.md) X-ray stacking and kinetic Sunyaev–Zel'dovich (kSZ) measurements indicate that galaxy groups of mass $M_{\mathrm{h}} \approx 10^{12}\text{--}10^{14}\,M_\odot$ retain only $\approx (20\text{--}40)\%$ of the cosmic baryon fraction within $R_{200}$.[^davies-2026][^mazengo-2026]
- **Halo mass correction across spherical overdensities ($\Delta_c = 2500, 500, 200$):** Because AGN gas expulsion lowers enclosed halo masses relative to dark-matter-only (DM-only) expectations, the modified [Halo Mass Function](../concepts/halo-mass-function.md) (HMF) can be mapped from the DM-only HMF using redshift-independent sigmoid mass-correction functions calibrated to matched halos, recovering hydrodynamical HMFs to within $\lesssim 5\%$ random scatter for $M > 10^{13}\,h^{-1}\,M_\odot$.[^cui-2014]

## How It Works

Radiative cooling and kinetic supernova feedback alone steepen inner halo density profiles through adiabatic contraction, increasing enclosed halo masses and boosting the HMF above DM-only levels.[^cui-2014] Adding AGN feedback reverses this behavior: energy released by gas accretion onto supermassive black holes expels large amounts of gas from inner halo regions, shallowing density profiles and reducing enclosed masses—an effect that is strongest at higher spherical overdensities ($\Delta_c = 2500$ vs. $500$ and $200$) and lower halo masses.[^cui-2014]

In modern hydrodynamical suites, AGN feedback is implemented via distinct subgrid channels—including purely thermal energy injection ([Magneticum](../entities/magneticum.md), fiducial **COLIBRE** (`entities/colibre`, candidate), [GADGET-3](../entities/gadget-3.md) AGN runs), dual-mode thermal and kinetic feedback ([IllustrisTNG](../entities/illustristng.md)), jet-driven plus X-ray feedback ([SIMBA](../entities/simba.md)), and hybrid thermal/jet models (**COLIBRE** (`entities/colibre`, candidate)).[^cui-2014][^davies-2026][^mazengo-2026] In galaxy clusters, central cooling of low-entropy ICM gas fuels both BCG star formation and radio-loud AGN outbursts that heat the core and regulate cooling flows.[^calzadilla-2024]

## Key Points

- **Group-scale gas depletion:** [eROSITA](../entities/erosita.md) X-ray stacking and kSZ observations require strong AGN feedback to expel gas so that $M_{\mathrm{h}} \approx 10^{12}\text{--}10^{14}\,M_\odot$ groups retain only $\approx (20\text{--}40)\%$ of their cosmic baryon fraction within $R_{200}$.[^mazengo-2026]
- **Depletion vs. quenching trade-off:** Confronting [Magneticum](../entities/magneticum.md), [IllustrisTNG](../entities/illustristng.md), and [SIMBA](../entities/simba.md) against **MaNGA** (`entities/manga`, candidate) DR17 galaxy demographics, **LoTSS DR2** (`entities/lotss-dr2`, candidate) $144\,\mathrm{MHz}$ radio AGN, and [eROSITA](../entities/erosita.md) hot-gas fractions exposes a persistent tension: models strong enough to match group gas depletion ([Magneticum](../entities/magneticum.md)) over-quench galaxies, whereas models matching main-sequence and green-valley demographics ([IllustrisTNG](../entities/illustristng.md)) overpredict group hot gas, and [SIMBA](../entities/simba.md) yields intermediate $f_{\mathrm{gas}}$ with premature [galaxy quenching](../concepts/galaxy-quenching.md).[^mazengo-2026]
- **High-redshift ICM cooling vs. radio-loud AGN:** Across 95 [SPT-SZ](../entities/spt-sz.md) clusters at $0.3 < z < 1.7$, the central ICM entropy threshold for BCG star formation persists over the last $10\,\mathrm{Gyr}$ with minimal evolution, while radio-loud AGN feedback exhibits no high-redshift entropy dichotomy.[^calzadilla-2024]
- **Suppression of the halo mass function:** Thermal AGN feedback suppresses the HMF below DM-only predictions across $\Delta_c = 2500, 500, 200$, slightly relaxing the [Planck](../entities/planck.md) SZ cluster-count versus CMB cosmological tension.[^cui-2014]
- **Observational AGN contamination:** Central AGN emission can bias host-galaxy optical/UV colors blueward in $z \sim 1$ X-ray-selected systems—correlated with X-ray obscuration—and can cause extreme BCG clusters to appear as X-ray point sources in [ROSAT](../entities/rosat.md) catalogs (occurring in $2 \pm 1\%$ of clusters).[^pierce-2010][^somboonpanyakul-2021]

## Measurement & Model Evolution

- **2026 — Hybrid vs. thermal AGN feedback in COLIBRE:** **COLIBRE** (`entities/colibre`, candidate) simulations—run with [SWIFT](../entities/swift.md) and **CHIMES** (`entities/chimes`, candidate) non-equilibrium chemistry down to $\approx 10\ {\rm K}$—compare fiducial thermal and hybrid thermal/jet AGN models on $f_{\rm gas}^{200}\text{--}M_{200}$ against X-ray, kSZ, and contemporary suites, finding that COLIBRE hybrid m7 closely matches [FLAMINGO](../entities/flamingo.md)'s $f_{\rm gas}-8\sigma$ model (*supersedes* the predecessor [EAGLE](../entities/eagle.md) ISM and feedback framework).[^davies-2026]
- **2026 — Multi-probe test of group gas vs. galaxy quenching:** Confronting [Magneticum](../entities/magneticum.md), [IllustrisTNG](../entities/illustristng.md), and [SIMBA](../entities/simba.md) with $6{,}709$ **MaNGA** (`entities/manga`, candidate) DR17 galaxies, **LoTSS DR2** (`entities/lotss-dr2`, candidate) radio AGN, and [eROSITA](../entities/erosita.md)/kSZ $f_{\mathrm{gas}}\text{--}M_{\mathrm{h}}$ measurements establishes that no single feedback implementation simultaneously matches $\approx (20\text{--}40)\%$ group baryon retention and local galaxy demographics (extending beyond pre-[eROSITA](../entities/erosita.md) [Chandra](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) group gas benchmarks).[^davies-2026][^mazengo-2026]
- **2024 — Cluster core entropy and radio-loud AGN out to $z \sim 1.7$:** Combining [SPT-SZ](../entities/spt-sz.md), [Chandra](../entities/chandra.md), optical spectroscopy, and **ATCA** (`entities/atca`, candidate) radio imaging shows minimal evolution in the BCG star-formation entropy threshold relative to low-$z$ ($0 < z < 0.3$) **ACCEPT** (`entities/accept`, candidate) clusters, but no high-redshift entropy dichotomy for radio-loud AGN feedback.[^calzadilla-2024]
- **2022 — Group-to-cluster X-ray and SZ scaling in IllustrisTNG:** Analysis of $>30{,}000$ TNG300 central haloes ($M_{500{\rm crit}} \in [10^{12}, 2\times 10^{15}]\,M_\odot$) with mock [Chandra](../entities/chandra.md) observations models X-ray and thermal [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) scaling relations as a smoothly broken power law across the transition from galaxy groups to massive clusters.[^pop-2022]
- **2021 — AGN/starburst BCGs mimicking X-ray point sources:** The CHiPS survey follows up 470 [ROSAT](../entities/rosat.md) point sources with [WISE](../entities/wise.md), **NVSS** (`entities/nvss`, candidate)/**SUMSS** (`entities/sumss`, candidate), and [Chandra](../entities/chandra.md) imaging, confirming extreme BCG clusters (`CHIPS1356-3421`, `CHIPS1911+4455`) and measuring a $2 \pm 1\%$ occurrence rate for X-ray point-source-like clusters.[^somboonpanyakul-2021]
- **2014 — AGN-induced suppression of the HMF:** [GADGET-3](../entities/gadget-3.md) hydrodynamical runs ($L = 410\,\mathrm{Mpc}$) demonstrate that thermal AGN feedback reverses cooling-driven HMF enhancement, suppresses the HMF below DM-only values across $\Delta_c = 2500, 500, 200$, and can be modeled via sigmoid mass corrections to within $\lesssim 5\%$ for $M > 10^{13}\,h^{-1}\,M_\odot$.[^cui-2014]
- **2010 — AGN continuum contamination in $z \sim 1$ hosts:** [HST](../entities/hst.md)/ACS and [Chandra](../entities/chandra.md) observations in **AEGIS** (`entities/aegis`, candidate) quantify how blue accretion-disc light biases nuclear ($r < 0.15\ {\rm arcsec}$) and integrated host $(U-B)$ and $\mathrm{NUV}-R$ colors as a function of X-ray luminosity and hardness ratio.[^pierce-2010]
- **2007 — AGN-bridged galaxy evolution in the local Universe:** [GALEX](../entities/galex.md) + [SDSS](../entities/sdss.md) DR4 SED fitting for $\approx 50{,}000$ galaxies ($0.005 < z \leq 0.22$) combined with **MPA/JHU SDSS Catalogs** (`entities/mpa-jhu`, candidate) BPT diagnostics maps an AGN-bridged evolutionary sequence across the specific star formation rate–stellar mass plane.[^salim-2007]

## Applications

- **Subgrid calibration in cosmological simulations:** Matching observed $f_{\mathrm{gas}}^{200}\text{--}M_{200}$ relations from [eROSITA](../entities/erosita.md), [Chandra](../entities/chandra.md), [XMM-Newton](../entities/xmm-newton.md), and kSZ data alongside [SDSS](../entities/sdss.md)/**MaNGA** (`entities/manga`, candidate) galaxy stellar masses and star-formation demographics constrains thermal, kinetic, and hybrid jet AGN feedback models in **COLIBRE** (`entities/colibre`, candidate), [FLAMINGO](../entities/flamingo.md), [BAHAMAS](../entities/bahamas.md), [IllustrisTNG](../entities/illustristng.md), [Magneticum](../entities/magneticum.md), and [SIMBA](../entities/simba.md).[^davies-2026][^mazengo-2026]
- **Cluster cosmology and mass calibration:** Mass-correction functions for AGN-suppressed [Halo Mass Functions](../concepts/halo-mass-function.md) and broken power-law X-ray/SZ scaling relations enable baryonic systematics to be folded into [Cluster Cosmology](../concepts/cluster-cosmology.md) analyses such as [Planck](../entities/planck.md) SZ counts, [SPT-SZ](../entities/spt-sz.md), [DES](../entities/des.md), [eROSITA](../entities/erosita.md), [Euclid](../entities/euclid.md), [Rubin/LSST](../entities/rubin-lsst.md), and [CMB-S4](../entities/cmb-s4.md).[^cui-2014][^pop-2022]
- **Cluster selection and BCG astrophysics:** High-resolution X-ray follow-up ([Chandra](../entities/chandra.md)) and radio/mid-IR cross-matching mitigate AGN point-source contamination in X-ray cluster catalogs ([ROSAT](../entities/rosat.md)) and probe the link between ICM cooling, BCG star formation, and radio-loud AGN duty cycles out to $z \sim 1.7$.[^somboonpanyakul-2021][^calzadilla-2024]

## Related Concepts

- [Baryonic Feedback](../concepts/baryonic-feedback.md) — broader umbrella encompassing AGN and supernova feedback impacts on matter clustering and halo baryon profiles.[^davies-2026][^cui-2014]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — suppression of star formation in central and massive galaxies tightly coupled to AGN feedback strength.[^mazengo-2026][^salim-2007]
- [Halo Mass Function](../concepts/halo-mass-function.md) — halo abundance suppressed below DM-only expectations by thermal AGN gas expulsion.[^cui-2014]
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — central cluster galaxies hosting radio-loud AGN and starbursts regulated by ICM entropy thresholds.[^calzadilla-2024][^somboonpanyakul-2021]
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — thermal and kinetic SZ observables sensitive to AGN-driven gas depletion and group/cluster pressure profiles.[^mazengo-2026][^pop-2022]
- [Baryonic Feedback Tensions With FLAMINGO](../relationships/baryonic-feedback-tensions-with-flamingo.md) — compares strong feedback models such as [FLAMINGO](../entities/flamingo.md) $f_{\rm gas}-8\sigma$ against lensing and simulation benchmarks.[^davies-2026]
- [Galaxy Quenching Validates On IllustrisTNG](../relationships/galaxy-quenching-validates-on-illustristng.md) — examines [IllustrisTNG](../entities/illustristng.md) dual-mode AGN feedback against observed quenching demographics.[^mazengo-2026]

## Source History

- [davies-2026](../sources/davies-2026.md) — Compares fiducial thermal and hybrid thermal/jet AGN feedback models in **COLIBRE** (`entities/colibre`, candidate) on the $f_{\rm gas}^{200}\text{--}M_{200}$ relation against X-ray, kSZ, and contemporary hydrodynamical suites.
- [mazengo-2026](../sources/mazengo-2026.md) — Demonstrates the trade-off between matching [eROSITA](../entities/erosita.md)/kSZ group gas depletion and avoiding galaxy over-quenching across [Magneticum](../entities/magneticum.md), [IllustrisTNG](../entities/illustristng.md), and [SIMBA](../entities/simba.md).
- [calzadilla-2024](../sources/calzadilla-2024.md) — Investigates ICM cooling entropy thresholds and radio-loud AGN feedback in 95 [SPT-SZ](../entities/spt-sz.md) BCGs over $0.3 < z < 1.7$.
- [pop-2022](../sources/pop-2022.md) — Characterizes $z=0$ X-ray and thermal SZ scaling relations across $>30{,}000$ [IllustrisTNG](../entities/illustristng.md) TNG300 haloes spanning galaxies, groups, and clusters.
- [somboonpanyakul-2021](../sources/somboonpanyakul-2021.md) — Quantifies the $2 \pm 1\%$ occurrence rate of clusters with AGN/starburst-dominated BCGs misclassified as [ROSAT](../entities/rosat.md) X-ray point sources.
- [cui-2014](../sources/cui-2014.md) — Quantifies thermal AGN feedback suppression of the [Halo Mass Function](../concepts/halo-mass-function.md) across $\Delta_c = 2500, 500, 200$ and provides sigmoid mass-correction functions.
- [pierce-2010](../sources/pierce-2010.md) — Quantifies accretion-disc continuum contamination of host-galaxy optical/UV colors and its link to X-ray obscuration in $z \sim 1$ **AEGIS** (`entities/aegis`, candidate) AGNs.
- [salim-2007](../sources/salim-2007.md) — Maps an AGN-bridged evolutionary sequence on the sSFR–stellar mass plane using [GALEX](../entities/galex.md) + [SDSS](../entities/sdss.md) DR4 SED fitting and BPT classifications.

[^calzadilla-2024]: The SPT-Chandra BCG Spectroscopic Survey. I. Evolution of the Entropy Threshold for ICM Cooling and AGN Feedback in Galaxy Clusters over the Last 10 Gyr. human:calzadilla-michael-s. 2024.
[^cui-2014]: The effect of AGN feedback on the halo mass function. human:weiguang-cui. 2014.
[^davies-2026]: The influence of feedback on the baryonic content of haloes in the COLIBRE simulations. human:davies-jonathan-j. 2026.
[^mazengo-2026]: What's missing in AGN feedback: Lessons learnt from Magneticum, IllustrisTNG, and Simba. human:mazengo-d-t. 2026.
[^pierce-2010]: Host galaxy colour gradients and accretion disc obscuration in AEGIS z ~ 1 X-ray-selected active galactic nuclei. human:pierce-c-m. 2010.
[^pop-2022]: Sunyaev-Zel'dovich effect and X-ray scaling relations of galaxies, groups and clusters in the IllustrisTNG simulations. human:ana-roxana-pop. 2022.
[^salim-2007]: UV Star Formation Rates in the Local Universe. human:salim-samir. 2007.
[^somboonpanyakul-2021]: The Clusters Hiding in Plain Sight (CHiPS) Survey: Complete Sample of Extreme BCG Clusters. human:somboonpanyakul-taweewat. 2021.
