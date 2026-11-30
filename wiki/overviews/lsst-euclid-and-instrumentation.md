---
type: Overview
title: "Rubin/LSST, Euclid & Instrumentation"
description: "Synthesis of Stage-IV optical and space-based cosmological surveys, focal-plane PSF and shear instrumentation, Euclid cluster and likelihood pipelines, Core Cosmology Library (CCL) theory infrastructure, and photometric redshift requirements."
tags: ["overview", "instrumentation"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:51:16Z }
sources:
  - id: "euclid-2019"
    resource: "../sources/euclid-2019.md"
    title: "Euclid preparation. III. Galaxy cluster detection in the wide photometric survey, performance and algorithm selection"
    author: "human:euclid-collaboration"
    last_modified: 2019-01-01T00:00:00Z
  - id: "ivezic-2019"
    resource: "../sources/ivezic-2019.md"
    title: "LSST: From Science Drivers to Reference Design and Anticipated Data Products"
    author: "human:ivezic-zeljko"
    last_modified: 2019-01-01T00:00:00Z
  - id: "chisari-2019"
    resource: "../sources/chisari-2019.md"
    title: "Core Cosmology Library: Precision Cosmological Predictions for LSST"
    author: "human:chisari-nora-elisa"
    last_modified: 2019-01-01T00:00:00Z
  - id: "euclid-2020"
    resource: "../sources/euclid-2020.md"
    title: "Euclid preparation. VII. Forecast validation for Euclid cosmological probes"
    author: "human:euclid-collaboration"
    last_modified: 2020-01-01T00:00:00Z
  - id: "eifler-2021"
    resource: "../sources/eifler-2021.md"
    title: "Cosmology with the Roman Space Telescope - multiprobe strategies"
    author: "human:eifler-tim"
    last_modified: 2021-01-01T00:00:00Z
  - id: "euclid-2022"
    resource: "../sources/euclid-2022.md"
    title: "Euclid preparation. I. The Euclid Wide Survey"
    author: "human:euclid-collaboration"
    last_modified: 2022-01-01T00:00:00Z
  - id: "sheldon-2023"
    resource: "../sources/sheldon-2023.md"
    title: "Metadetection Weak Lensing for the Vera C. Rubin Observatory"
    author: "human:sheldon-erin-s"
    last_modified: 2023-01-01T00:00:00Z
  - id: "esteves-2023"
    resource: "../sources/esteves-2023.md"
    title: "Photometry, Centroid and Point-spread Function Measurements in the LSST Camera Focal Plane Using Artificial Stars"
    author: "human:esteves-johnny-h"
    last_modified: 2023-01-01T00:00:00Z
  - id: "euclid-2024a"
    resource: "../sources/euclid-2024a.md"
    title: "Euclid preparation. XXXII. Evaluating the weak-lensing cluster mass biases using the Three Hundred Project hydrodynamical simulations"
    author: "human:euclid-collaboration"
    last_modified: 2024-01-01T00:00:00Z
  - id: "euclid-2024c"
    resource: "../sources/euclid-2024c.md"
    title: "Euclid preparation: L. Calibration of the halo linear bias in Λ(v)CDM cosmologies"
    author: "human:euclid-collaboration"
    last_modified: 2024-01-01T00:00:00Z
  - id: "euclid-2025b"
    resource: "../sources/euclid-2025b.md"
    title: "Euclid preparation: LXVI. Impact of line-of-sight projections on the covariance between galaxy cluster multi-wavelength observable properties: insights from hydrodynamic simulations"
    author: "human:euclid-collaboration"
    last_modified: 2025-01-01T00:00:00Z
  - id: "euclid-2025c"
    resource: "../sources/euclid-2025c.md"
    title: "Euclid: I. Overview of the Euclid mission"
    author: "human:euclid-collaboration"
    last_modified: 2025-01-01T00:00:00Z
  - id: "anbajagane-2025b"
    resource: "../sources/anbajagane-2025b.md"
    title: "The DECADE cosmic shear project II: photometric redshift calibration of the source galaxy sample"
    author: "human:anbajagane-d"
    last_modified: 2025-01-01T00:00:00Z
  - id: "schutt-2025"
    resource: "../sources/schutt-2025.md"
    title: "Dark Energy Survey Year 6 Results: Point-Spread Function Modeling"
    author: "human:schutt-t"
    last_modified: 2025-01-01T00:00:00Z
  - id: "fumagalli-2026"
    resource: "../sources/fumagalli-2026.md"
    title: "Euclid: Modelling observational effects in cluster counts and cluster clustering"
    author: "human:fumagalli-a"
    last_modified: 2026-01-01T00:00:00Z
  - id: "euclid-2026b"
    resource: "../sources/euclid-2026b.md"
    title: "Euclid Quick Data Release (Q1): XXXIV. First detections from the Euclid galaxy cluster workflow"
    author: "human:euclid-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "euclid-2026c"
    resource: "../sources/euclid-2026c.md"
    title: "Euclid preparation: XCVI. Cosmology Likelihood for Observables in Euclid (CLOE). 3. Inference and forecasts"
    author: "human:euclid-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "fu-2026"
    resource: "../sources/fu-2026.md"
    title: "Constraining Galaxy Cluster Triaxiality via Weak Lensing --- I. Preparation for the Rubin Data Beyond Leading Order"
    author: "human:fu-shenming"
    last_modified: 2026-01-01T00:00:00Z
---

# Rubin/LSST, Euclid & Instrumentation

## Big Picture

Stage-IV cosmological surveys—led by the ground-based [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) and the space-based [Euclid](../entities/euclid.md) mission, alongside the [Nancy Grace Roman Space Telescope](../entities/roman.md)—shift cosmic shear, galaxy clustering, and [Cluster Cosmology](../concepts/cluster-cosmology.md) from statistically limited experiments into systematics-dominated regimes requiring sub-percent control over hardware, algorithms, and theoretical predictions.[^ivezic-2019][^euclid-2025c][^eifler-2021] Ranked as the top ground-based priority in the 2010 U.S. Decadal Survey, Rubin/LSST is designed to image half of the Celestial Sphere roughly 1,000 times over ten years, generating 15 TB of raw data per night (60 PB lifetime) and cataloging roughly 20 billion galaxies and 20 billion stars across 32 trillion observations.[^ivezic-2019] Launched on 1 July 2023 to the Sun–Earth L2 point for a six-year mission, [Euclid](../entities/euclid.md) pairs a wide-field optical imager (VIS, targeting shapes for $\sim 1.5 \times 10^9$ galaxies) with the near-infrared NISP imager and slitless spectrograph ($Y_{\rm E}, J_{\rm E}, H_{\rm E}$) over a common $0.54\,\mathrm{deg}^2$ field of view, executing a $14\,000\,\mathrm{deg}^2$ Wide Survey (with the reference `RSD_2021A` schedule covering $14\,514\,\mathrm{deg}^2$) and a $53\,\mathrm{deg}^2$ Deep Survey.[^euclid-2022][^euclid-2025c] Combining space-based NIR photometry from missions such as Euclid or Roman ($2000\,\mathrm{deg}^2$ High Latitude Survey) with deep ground-based optical imaging from Rubin/LSST dramatically sharpens [Photometric Redshifts](../concepts/photometric-redshifts.md), shear densities, and multi-probe [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) constraints.[^euclid-2019][^eifler-2021]

Meeting Stage-IV precision targets demands end-to-end calibration across four coupled pillars: focal-plane instrumentation and [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md), image-level shear and [Photometric Redshifts](../concepts/photometric-redshifts.md) pipelines, validated cluster detection and mass-calibration workflows, and numerically benchmarked theory and likelihood engines.[^chisari-2019][^esteves-2023][^sheldon-2023][^euclid-2026c] On the hardware and pixel-processing side, laboratory spot-projector characterization of the **LSST Camera (LSSTCam)** (`entities/lsstcam`, candidate) focal plane demonstrates sub-$0.1\%$ sensor-induced PSF residuals, while Stage-III advances in **Piff** (`entities/piff`, candidate) PSF modeling in [DES Year 6](../entities/des-y6.md), cell-based **Metadetection** (`entities/metadetection`, candidate) shear recovery ($|m| < 2 \times 10^{-3}$), and SOMPZ+[Balrog](../entities/balrog.md) photo-$z$ calibration establish the algorithmic foundation for Rubin.[^esteves-2023][^sheldon-2023][^schutt-2025][^anbajagane-2025b] On the modeling and survey side, [Euclid](../entities/euclid.md) has validated its [AMICO](../entities/amico.md)+[PZWav](../entities/pzwav.md) cluster workflow on Quick Data Release (Q1) data (426 joint detections over $0.2 \leq z_p \leq 1.5$), calibrated halo linear bias to $<2\%$ across $\Lambda(\nu)$CDM cosmologies, and demonstrated dark energy Figures of Merit (FoM) exceeding $400$ with **CLOE** (`entities/cloe`, candidate), while [LSST DESC](../entities/lsst-desc.md) maintains the **Core Cosmology Library (CCL)** (`entities/ccl`, candidate) and **CLMM** (`entities/clmm`, candidate) for precision theory and beyond-leading-order cluster lensing.[^chisari-2019][^euclid-2024c][^euclid-2026b][^euclid-2026c][^fu-2026]

## Key Concepts

- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Laboratory Bench for Optical Testing (BOT) measurements of **LSST Camera (LSSTCam)** (`entities/lsstcam`, candidate) ITL and Teledyne e2v CCDs isolate mid-line breaks, 16 amplifier segmentation boundaries, support-frame imprints, quantum-efficiency patterns, and silicon "tree-rings," establishing overall PSF size ($T$) and ellipticity ($e_1, e_2$) residuals below $0.1\%$ (with e2v mid-line breaks exceeding specification over $<0.5\%$ of CCD area and removable via masking).[^esteves-2023] Lessons from [DES Year 6](../entities/des-y6.md) further show that empirical first-order stellar-color PSF interpolation, [Gaia](../entities/gaia.md)+IR star-galaxy separation, and fourth-order moment diagnostics ($\langle \bm{q}_4\bm{q}_4 \rangle$) are essential to suppress chromatic seeing and differential chromatic refraction (DCR), unlocking $g$-band imaging for weak lensing and motivating composite PSF models for Rubin.[^schutt-2025]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Stage-IV shear pipelines must control multiplicative shear bias to $|m| < 2 \times 10^{-3}$ in the presence of blending, stellar contamination, and coaddition artifacts.[^sheldon-2023] Using `descwl-shear-sims`, the Rubin metadetection pipeline meets this threshold ($m \approx 0.4 \times 10^{-3}$ at $99.7\%$ confidence) by warping exposures onto continuous $250 \times 250$-pixel cells (50-pixel overlap), rejecting edge-crossing frames, apodizing saturated star masks with a triweight kernel ($h = 1.5$ pixels), and cancelling correlated warping noise with matched noise images.[^sheldon-2023]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Wide-field optical surveys rely on multi-band depth and space-based NIR complements to control mean redshift uncertainties ($\sigma_{\langle z \rangle} \approx 0.01$ demonstrated in DECADE via [DES Year 3](../entities/des-y3.md) SOMPZ + [Balrog](../entities/balrog.md) transfer functions and clustering-redshift cross-checks within $\Delta\langle z \rangle < 0.1$).[^anbajagane-2025b] For clusters, combining [Euclid](../entities/euclid.md) $YJH$ with ground-based $grizY$ photometry enables $>80\%$ completeness at $80\%$ purity down to $10^{14}\,\mathrm{M}_\odot$ up to $z=2$, though Q1 data show $z > 1.5$ photo-$z$ scatter remains a key target for DR1 improvements, and photo-$z$ errors dominate cluster clustering distortions and counts covariance biases if unmodeled.[^euclid-2019][^euclid-2026b][^fumagalli-2026]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) & [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Jointly analyzing cluster counts, cluster clustering (2PCF monopole), and weak-lensing mass calibration boosts the cosmological FoM by $>300\%$ over counts plus weak lensing alone.[^fumagalli-2026] Realizing this gain requires sub-2% calibrations of the [Halo Mass Function](../concepts/halo-mass-function.md) and halo linear bias across massive-neutrino cosmologies, plus accounting for $5\text{--}10\%$ NFW mass-concentration biases, $\pm 25\%$ triaxiality-induced mass excursions, and [Projection Effects](../concepts/projection-effects.md) that can flip 3D observable correlations (e.g., gas-stellar mass $\rho = -0.24$ to $+0.57$ in 2D).[^euclid-2024a][^euclid-2024c][^euclid-2025b] Beyond leading order, stacked quadrupole weak lensing on [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters yields $\epsilon = 0.307^{+0.013}_{-0.014}$ ($q = 0.530^{+0.016}_{-0.015}$), paving the way for triaxiality calibration in Rubin.[^fu-2026]
- [Halo Model](../concepts/halo-model.md) & [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Validated multi-probe predictions require consistent modeling of linear/non-linear matter power spectra, beyond-Limber angular correlations, halo-model spectra, and RSDs in both galaxy clustering (GCsp/GCph) and cluster clustering covariances.[^chisari-2019][^euclid-2020][^fumagalli-2026]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Validated Fisher and MCMC/nested-sampling forecasts establish that combining photometric 3x2pt (cosmic shear, galaxy clustering, galaxy-galaxy lensing) with spectroscopic clustering yields $(w_0, w_a)$ FoMs $> 400$ for [Euclid](../entities/euclid.md) and $\sim 300.11$ for [WFIRST](../entities/wfirst.md)/[Nancy Grace Roman Space Telescope](../entities/roman.md) multi-probe strategies.[^eifler-2021][^euclid-2020][^euclid-2026c]

## Key Entities

- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Ground-based optical survey covering half the sky across $\sim 1,000$ visits per pointing to catalog $\sim 20$ billion galaxies, issuing transient alerts within 60 seconds and providing essential optical $ugrizY$ depth for joint space-ground cosmology.[^ivezic-2019][^eifler-2021]
- **LSST Camera (LSSTCam)** (`entities/lsstcam`, candidate) — Focal plane composed of $4\mathrm{k}\times 4\mathrm{k}$, $100\,\mu\mathrm{m}$-thick back-illuminated ITL and Teledyne e2v CCDs verified in SLAC BOT Run 3 and Run 5 campaigns to meet the $<0.1\%$ sensor PSF residual budget.[^esteves-2023]
- [LSST Dark Energy Science Collaboration (DESC)](../entities/lsst-desc.md) — Collaboration developing Rubin's cosmological analysis software, including **Core Cosmology Library (CCL)** (`entities/ccl`, candidate), **CLMM** (`entities/clmm`, candidate), and **Metadetection** (`entities/metadetection`, candidate) shear validation (`descwl-shear-sims`).[^chisari-2019][^sheldon-2023][^fu-2026]
- **Core Cosmology Library (CCL)** (`entities/ccl`, candidate) — Open-source C/Python library (v1.0.0, BSD 3-Clause) computing validated background quantities, growth functions, matter power spectra, halo mass functions, halo bias, beyond-Limber spectra, and correlation functions across $\Lambda$CDM, CPL $w$CDM, $N_{\rm eff}$, massive neutrinos, and modified gravity (`hi_class`), agreeing with independent codes to well within LSST statistical errors.[^chisari-2019]
- [Euclid](../entities/euclid.md) — ESA L2 space mission carrying VIS and NISP to execute the $14\,000\,\mathrm{deg}^2$ Wide Survey and $53\,\mathrm{deg}^2$ Deep Survey, delivering weak lensing, photometric/spectroscopic clustering, and $>10^5$ forecasted galaxy clusters to $z=2$.[^euclid-2019][^euclid-2022][^euclid-2025c]
- [AMICO](../entities/amico.md) & [PZWav](../entities/pzwav.md) — Optimal matched-filter and adaptive-wavelet cluster finders selected from the fourth Euclid Cluster Finder Challenge and jointly validated on Euclid Q1 deep fields (EDFF, EDFS, EDFN) to produce a purity-focused catalog of 426 high-S/N clusters ($0.2 \leq z_p \leq 1.5$).[^euclid-2019][^euclid-2026b]
- **CLOE** (`entities/cloe`, candidate) — Cosmology Likelihood for Observables in Euclid, paired with **cobaya** (`entities/cobaya`, candidate) and **nautilus** (`entities/nautilus`, candidate) on **ESA datalabs** (`entities/esa-datalabs`, candidate) to perform 58–61 dimensional multi-probe inference across $\Lambda$CDM, $w_0 w_a$CDM, $\Omega_K$, and $\gamma_{\rm MG}$.[^euclid-2026c]
- [Nancy Grace Roman Space Telescope](../entities/roman.md) / [WFIRST](../entities/wfirst.md) — Space NIR survey (2000 $\mathrm{deg}^2$ HLIS to $\sim 26.5$ mag in $YJH$ plus HLSS slitless grism spectroscopy beyond $z=3$) whose optical synergy with Rubin/LSST reaches $\bar{n}_{\rm source} = 51\,\mathrm{arcmin}^{-2}$ and $\bar{n}_{\rm lens} = 66\,\mathrm{arcmin}^{-2}$.[^eifler-2021]
- [Dark Energy Survey (DES)](../entities/des.md) ([DES Year 3](../entities/des-y3.md), [DES Year 6](../entities/des-y6.md)) & [DECam](../entities/decam.md) — Stage-III precursors providing **Piff** (`entities/piff`, candidate) PSF modeling upgrades, [Balrog](../entities/balrog.md)+SOMPZ inhomogeneous photo-$z$ calibration (DECADE, 107 million galaxies over $5,\!412\,\mathrm{deg}^2$), and baseline [redMaPPer](../entities/redmapper.md) + [DNF](../entities/dnf.md) cluster triaxiality measurements.[^anbajagane-2025b][^schutt-2025][^fu-2026]
- [GalSim](../entities/galsim.md), [Magneticum](../entities/magneticum.md), and **PINOCCHIO** (`entities/pinocchio`, candidate) — Simulation infrastructure supporting cell-based shear verification (`descwl-shear-sims`), hydrodynamical multi-wavelength LoS projection covariances, and 200–1,000 light-cone mocks for halo bias and cluster counts/clustering covariances.[^sheldon-2023][^euclid-2024c][^euclid-2025b][^fumagalli-2026]

## Relationships

- [AMICO vs. PZWav](../relationships/amico-vs-pzwav.md) — Selected jointly from six competitors in the Euclid Cluster Finder Challenge (matching uncertainty $<3\%$), combining matched filtering and adaptive wavelets in Euclid Q1 yields 426 high-purity detections across EDFF, EDFS, and EDFN (349 matched to external catalogs, 77 new candidates, 20 flagged likely spurious).[^euclid-2019][^euclid-2026b]
- [Projection Effects Bias Weak Lensing DeltaSigma](../relationships/projection-effects-biases-weak-lensing-deltasigma.md) & [Projection Effects Bias Mass-Richness Relation](../relationships/projection-effects-biases-mass-richness-relation.md) — Hydrodynamic simulations (`Magneticum` `Box2b/hr`, Three Hundred Project) show that LoS interlopers within $35\,\mathrm{Mpc}$ cylinders and halo triaxiality induce up to $30\%$ scatter in $M_{\rm wl}$ ($\pm 25\%$ along major/minor axes), degrade weak-lensing concentration residuals, and generate strong positive off-diagonal correlations in projected multi-wavelength observables.[^euclid-2024a][^euclid-2025b]
- [Miscentering Biases Weak Lensing DeltaSigma](../relationships/miscentering-biases-weak-lensing-deltasigma.md) & [Optical Selection Bias Biases Weak Lensing DeltaSigma](../relationships/optical-selection-bias-biases-weak-lensing-deltasigma.md) — Cluster miscentering dominates the percent-level systematic budget of second-order stacked quadrupole triaxiality measurements, while optical triaxiality selection drives $\sim 20\%$ individual WL mass scatter and percent-level stacked biases.[^fu-2026]
- [Multiwavelength Calibration Calibrates Cluster Cosmology](../relationships/multiwavelength-calibration-calibrates-cluster-cosmology.md) — Combining Euclid counts, clustering, and weak-lensing masses—or cross-checking Q1 optical/NIR detections against external X-ray, SZ, and spectroscopic samples plus NISP $\mathrm{H}\alpha$ spectroscopy—mitigates purity losses and breaks scaling-relation degeneracies.[^euclid-2019][^euclid-2026b][^fumagalli-2026]

## Open Questions and Contradictions

- **Chromatic and higher-order PSF modeling at Stage-IV depth:** While **LSSTCam** (`entities/lsstcam`, candidate) sensor residuals meet the $<0.1\%$ requirement in monochromatic ($450\,\mathrm{nm}$) lab spots and **Piff** (`entities/piff`, candidate) first-order color interpolation enabled $g$-band inclusion in [DES Year 6](../entities/des-y6.md), fourth-order PSF moments ($\langle \bm{q}_4\bm{q}_4 \rangle$) and chromatic/DCR effects still require composite optical+sensor models for Rubin/LSST broadband imaging.[^esteves-2023][^schutt-2025]
- **High-redshift ($z > 1.5$) cluster completeness and photo-$z$ scatter:** Euclid Q1 cluster detections at $1.5 \leq z \leq 2$ (58 detections, 15 clear visual overdensities) remain limited by low-redshift bright-galaxy incompleteness and elevated $z > 1.5$ photometric redshift scatter, which must be reduced by DR1 and modeled accurately in 2PCF and counts covariances.[^euclid-2026b][^fumagalli-2026]
- **Mass-concentration and projection-induced biases in WL cluster masses:** Jointly fitting mass and concentration with a truncated NFW model biases Euclid-like $M_{\rm wl}$ low by $5\text{--}10\%$ (rising toward higher $z$), whereas fixing $c_{200}=3$ limits average bias to $\le 5\%$ up to $z=0.7$ at the cost of assuming concentration universality; simultaneously, LoS projections across tens of Mpc—well inside typical photo-$z$ widths—distort multi-wavelength observable covariances.[^euclid-2024a][^euclid-2025b]
- **Theory accuracy vs. numerical precision:** While **CCL** (`entities/ccl`, candidate) and **CLOE** (`entities/cloe`, candidate) validate numerical agreement across independent implementations to well below Stage-IV statistical errors, physical systematics such as halo bias calibration shifts (exceeding $0.25\,\sigma$ when using legacy Tinker et al. 2010 prescriptions), cluster triaxiality, and prior-volume effects in 58–61 parameter likelihoods remain critical modeling frontiers.[^chisari-2019][^euclid-2020][^euclid-2024c][^fumagalli-2026][^euclid-2026c][^fu-2026]

[^euclid-2019]: Euclid preparation. III. Galaxy cluster detection in the wide photometric survey, performance and algorithm selection. Euclid Collaboration. 2019.
[^ivezic-2019]: LSST: From Science Drivers to Reference Design and Anticipated Data Products. Željko Ivezić et al. 2019.
[^chisari-2019]: Core Cosmology Library: Precision Cosmological Predictions for LSST. Nora Elisa Chisari et al. 2019.
[^euclid-2020]: Euclid preparation. VII. Forecast validation for Euclid cosmological probes. Euclid Collaboration. 2020.
[^eifler-2021]: Cosmology with the Roman Space Telescope - multiprobe strategies. Tim Eifler et al. 2021.
[^euclid-2022]: Euclid preparation. I. The Euclid Wide Survey. Euclid Collaboration. 2022.
[^sheldon-2023]: Metadetection Weak Lensing for the Vera C. Rubin Observatory. Erin S. Sheldon et al. 2023.
[^esteves-2023]: Photometry, Centroid and Point-spread Function Measurements in the LSST Camera Focal Plane Using Artificial Stars. Johnny H. Esteves et al. 2023.
[^euclid-2024a]: Euclid preparation. XXXII. Evaluating the weak-lensing cluster mass biases using the Three Hundred Project hydrodynamical simulations. Euclid Collaboration. 2024.
[^euclid-2024c]: Euclid preparation: L. Calibration of the halo linear bias in Λ(v)CDM cosmologies. Euclid Collaboration. 2024.
[^euclid-2025b]: Euclid preparation: LXVI. Impact of line-of-sight projections on the covariance between galaxy cluster multi-wavelength observable properties: insights from hydrodynamic simulations. Euclid Collaboration. 2025.
[^euclid-2025c]: Euclid: I. Overview of the Euclid mission. Euclid Collaboration. 2025.
[^anbajagane-2025b]: The DECADE cosmic shear project II: photometric redshift calibration of the source galaxy sample. D. Anbajagane et al. 2025.
[^schutt-2025]: Dark Energy Survey Year 6 Results: Point-Spread Function Modeling. T. Schutt et al. 2025.
[^fumagalli-2026]: Euclid: Modelling observational effects in cluster counts and cluster clustering. A. Fumagalli et al. 2026.
[^euclid-2026b]: Euclid Quick Data Release (Q1): XXXIV. First detections from the Euclid galaxy cluster workflow. Euclid Collaboration. 2026.
[^euclid-2026c]: Euclid preparation: XCVI. Cosmology Likelihood for Observables in Euclid (CLOE). 3. Inference and forecasts. Euclid Collaboration. 2026.
[^fu-2026]: Constraining Galaxy Cluster Triaxiality via Weak Lensing --- I. Preparation for the Rubin Data Beyond Leading Order. Shenming Fu et al. 2026.
