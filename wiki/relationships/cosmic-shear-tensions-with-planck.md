---
type: Relationship
title: "Cosmic Shear S8 Tension with Planck CMB"
description: "Low-redshift cosmic shear and 3x2pt weak-lensing measurements frequently infer lower values of the clustering amplitude S_8 than primary Planck CMB constraints, with the discrepancy ranging from mild consistency (~1-1.9 sigma) in recent large-area DECam analyses to ~2-2.9 sigma in joint Stage-III weak-lensing fits."
tags: ["relationship", "tensions-with"]
relation: "tensions-with"
between: ["concepts/cosmic-shear", "entities/planck"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:32:21Z }
sources:
  - id: "abdalla-2022"
    resource: "../sources/abdalla-2022.md"
    title: "Cosmology intertwined: A review of the particle physics, astrophysics, and cosmology associated with the cosmological tensions and anomalies"
    author: "human:abdalla-elcio"
    last_modified: 2022-01-01T00:00:00Z
  - id: "anbajagane-2025d"
    resource: "../sources/anbajagane-2025d.md"
    title: "The DECADE cosmic shear project IV: cosmological constraints from 107 million galaxies across 5,400 deg 2 of the sky"
    author: "human:anbajagane-d"
    last_modified: 2025-01-01T00:00:00Z
  - id: "anbajagane-2026"
    resource: "../sources/anbajagane-2026.md"
    title: "Dark Energy Camera All Data Everywhere cosmic shear project. V. Constraints on cosmology and astrophysics from 270 million galaxies across <inline-formula><mml:math><mml:mn>13,000</mml:mn><mml:mtext> </mml:mtext><mml:mrow><mml:msup><mml:mrow><mml:mi>deg</mml:mi></mml:mrow><mml:mrow><mml:mn>2</mml:mn></mml:mrow></mml:msup></mml:mrow></mml:math></inline-formula> of the sky"
    author: "human:anbajagane-d"
    last_modified: 2026-01-01T00:00:00Z
  - id: "des-2026a"
    resource: "../sources/des-2026a.md"
    title: "Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing"
    author: "human:des-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "des-2026b"
    resource: "../sources/des-2026b.md"
    title: "Dark Energy Survey Year 6 Results: Cosmological Constraints from Cosmic Shear"
    author: "human:des-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "miyatake-2023"
    resource: "../sources/miyatake-2023.md"
    title: "Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the emulator based halo model"
    author: "human:miyatake-hironao"
    last_modified: 2023-01-01T00:00:00Z
  - id: "semenaite-2026"
    resource: "../sources/semenaite-2026.md"
    title: "Joint cosmological fits to DESI-DR1 full-shape clustering and weak gravitational lensing in configuration space"
    author: "human:semenaite-a"
    last_modified: 2026-01-01T00:00:00Z
---

# Cosmic Shear S8 Tension with Planck CMB

## Summary

[Cosmic shear](../concepts/cosmic-shear.md) measurements—both alone and in $3\times2\mathrm{pt}$ combinations with [galaxy-galaxy lensing](../concepts/galaxy-galaxy-lensing.md) and galaxy clustering—probe the late-time amplitude of matter fluctuations parameterized by $S_8 \equiv \sigma_8(\Omega_{\rm m}/0.3)^{0.5}$, which has persistently tended to lie below the high-redshift extrapolation from [Planck](../entities/planck.md) primary cosmic microwave background (CMB) observations.[^miyatake-2023][^semenaite-2026][^des-2026b] Across Stage-III weak-lensing surveys ([DES](../entities/des.md), [HSC-Y3](../entities/hsc-y3.md), and [KiDS](../entities/kids.md)) and recent wide-field DECam compilations, reported flat $\Lambda\mathrm{CDM}$ $S_8$ values span roughly $0.763$ to $0.805$, corresponding to discrepancies ranging from $\sim 1\text{--}1.9\sigma$ consistency to $\sim 2.5\text{--}2.9\sigma$ tension with *Planck*.[^miyatake-2023][^anbajagane-2025d][^anbajagane-2026][^semenaite-2026]

Recent legacy and expanded analyses narrow this gap while highlighting how strongly the inferred $S_8$ depends on area, depth, and systematic modeling choices.[^anbajagane-2026][^des-2026a][^des-2026b] In particular, the full six-year [DES Year 6](../entities/des-y6.md) cosmic shear and $3\times2\mathrm{pt}$ analyses and the $13{,}000\,\mathrm{deg}^2$ **DECADE** (`entities/decade`, candidate) + [DES Year 3](../entities/des-y3.md) combination find statistical consistency with *Planck* 2018 (and combined *Planck* + [ACT](../entities/act.md) + [SPT-3G](../entities/spt-3g.md)) primary CMB constraints, whereas joint fits pairing [DESI](../entities/desi.md)-DR1 full-shape clustering with Stage-III weak-lensing footprints still sit $1.9\sigma\text{--}2.9\sigma$ below *Planck*.[^anbajagane-2026][^des-2026a][^des-2026b][^semenaite-2026]

## Key Differences

Rather than a single uniform offset, the relationship between [cosmic shear](../concepts/cosmic-shear.md) and [Planck](../entities/planck.md) reflects differences in redshift lever arm, scale sensitivity, and astrophysical or calibration modeling:[^miyatake-2023][^anbajagane-2026][^des-2026b]

- **Early-universe extrapolation vs. late-time growth:** *Planck* anchors primary CMB anisotropies in the early universe and predicts late-time $S_8$ under flat $\Lambda\mathrm{CDM}$, whereas cosmic shear directly measures the integrated gravitational lensing of matter structures at $z \lesssim 1.2\text{--}2$.[^des-2026a][^des-2026b]
- **Nonlinear scales and baryonic suppression:** Cosmic shear data vectors probe nonlinear physical scales sensitive to [baryonic feedback](../concepts/baryonic-feedback.md), requiring either conservative small-scale cuts or marginalization over baryonic-suppression models such as `HMCode2020`, `BCemu`, `Bacco`, `HMx`, and `BFG`.[^anbajagane-2026][^des-2026a][^des-2026b]
- **Photometric redshifts and intrinsic alignments:** Weak-lensing $S_8$ posteriors depend directly on [photometric redshift](../concepts/photometric-redshifts.md) calibration (e.g., SOMPZ or self-calibrated residual shifts $\Delta z_{\rm ph}$) and [intrinsic alignment](../concepts/intrinsic-alignments.md) models (such as NLA versus TATT), which can shift marginalized $S_8$ at the $\sim 0.6\sigma$ level or more.[^miyatake-2023][^anbajagane-2025d][^des-2026b]
- **Blind cross-probe verification:** Community assessments emphasize that evaluating whether the [$S_8$ tension](../concepts/s8-tension.md) signals new physics or residual systematics requires multiple blind, independent measurements across complementary probes and testable theoretical predictions.[^abdalla-2022]

## Evidence

- **HSC-Y3 $\times$ SDSS DR11 $3\times2\mathrm{pt}$ ($\sim 2.5\sigma$ tension):** Using $\sim 7$ million [HSC-Y3](../entities/hsc-y3.md) source galaxies ($z_{\rm ph} > 0.75$ over $416\,\mathrm{deg}^2$) combined with [SDSS](../entities/sdss.md) DR11 spectroscopic lenses ($0.15 < z < 0.7$) and modeled via [Dark Emulator](../entities/dark-emulator.md) + [HOD](../concepts/halo-occupation-distribution.md) with an uninformative flat prior $\Pi(\Delta z_{\rm ph}) = \mathcal{U}(-1, 1)$, flat $\Lambda\mathrm{CDM}$ yields $S_8 = 0.763^{+0.040}_{-0.036}$, an approximately $2.5\sigma$ tension with *Planck* alongside a hint of non-zero residual photo-$z$ bias suggesting a higher true mean source redshift.[^miyatake-2023]
- **DESI-DR1 $\times$ Stage-III weak lensing ($1.9\sigma\text{--}2.9\sigma$ below *Planck*):** A joint configuration-space $3\times2\mathrm{pt}$ (shear$\times$RSD) analysis combining [DESI](../entities/desi.md)-DR1 BGS and LRG full-shape multipoles with overlapping weak lensing yields $S_{8}^{\mathrm{DESI\times HSC}} = 0.787 \pm 0.020$ ($441\,\mathrm{deg}^2$), $S_{8}^{\mathrm{DESI\times DES}} = 0.791 \pm 0.016$ ($851\,\mathrm{deg}^2$), and $S_{8}^{\mathrm{DESI\times KiDS}} = 0.771 \pm 0.017$ ($447\,\mathrm{deg}^2$), all $1.9\sigma\text{--}2.9\sigma$ below the *Planck* value while mutually consistent across surveys.[^semenaite-2026]
- **DECADE NGC and DECADE + DES Y3 ($1\sigma\text{--}1.5\sigma$ consistency):** From $107$ million [Metacalibration](../entities/metacalibration.md) galaxies across $5{,}412\,\mathrm{deg}^2$ outside the DES footprint, DECADE constrains $S_8 = 0.791^{+0.027}_{-0.032}$ and $\Omega_{\rm m} = 0.269^{+0.034}_{-0.050}$ (reported as $S_8 = 0.791^{+0.026}_{-0.032}$ and $\Omega_{\rm m} = 0.268^{+0.033}_{-0.050}$ in conclusions); combining DECADE with [DES Year 3](../entities/des-y3.md) over $\approx 10{,}000\,\mathrm{deg}^2$ gives $S_8 = 0.791 \pm 0.023$ and $\Omega_{\rm m} = 0.277^{+0.034}_{-0.046}$, consistent within $1\sigma$ to $1.5\sigma$ with *Planck* 2018.[^anbajagane-2025d]
- **DECADE (NGC + SGC) + DES Y3 over $13{,}000\,\mathrm{deg}^2$ ($1.9\sigma$ consistency):** Combining $270$ million DECam galaxies across DECADE NGC ($5{,}400\,\mathrm{deg}^2$), DECADE SGC ($3{,}400\,\mathrm{deg}^2$), and DES Y3 ($\approx 4{,}000\,\mathrm{deg}^2$) gives $S_8 = 0.805^{+0.019}_{-0.019}$ and $\Omega_{\rm m} = 0.262^{+0.023}_{-0.036}$ in $\Lambda\mathrm{CDM}$, consistent within $1.9\sigma$ of *Planck* CMB constraints.[^anbajagane-2026]
- **DES Year 6 $3\times2\mathrm{pt}$:** Using $\sim 140$ million source galaxies calibrated with `Metadetection` and $\sim 9$ million `MagLim++` lenses over $\sim 5{,}000\,\mathrm{deg}^2$ with `HMCode2020` ($\Theta_{\rm AGN} = 7.7$), fiducial flat $\Lambda\mathrm{CDM}$ yields $S_8 = 0.789 \pm 0.012$ (linear galaxy bias) and $S_8 = 0.789 \pm 0.011$ (nonlinear galaxy bias), doubling the $\Omega_{\rm m}\text{--}\sigma_8$ constraining power relative to DES Y3.[^des-2026a]
- **DES Year 6 Cosmic Shear (consistent with primary CMB):** Across $139{,}662{,}173$ galaxies over $4031\,\mathrm{deg}^2$ ($S/N = 83$ overall; $S/N = 40$ and $43$ after small-scale cuts for NLA and TATT), blind flat $\Lambda\mathrm{CDM}$ fits give $S_8 = 0.798^{+0.014}_{-0.015}$ (NLA, $1.8\%$ precision) and $S_8 = 0.783^{+0.019}_{-0.015}$ (TATT, $2.5\%$ precision), consistent with primary CMB constraints from *Planck* 2018 + [ACT](../entities/act.md) DR6 + [SPT-3G](../entities/spt-3g.md) DR1 as well as [CMB lensing](../concepts/cmb-lensing.md) and DESI [redshift-space distortions](../concepts/redshift-space-distortions.md).[^des-2026b]

## Tradeoffs / Physical Mechanism

Evaluating whether cosmic shear truly diverges from *Planck* involves several modeling and observational tradeoffs:

- **Scale cuts vs. baryonic-feedback marginalization:** Removing small angular scales reduces sensitivity to nonlinear [baryonic feedback](../concepts/baryonic-feedback.md) at the cost of signal-to-noise (e.g., dropping DES Y6 cosmic shear $S/N$ from $83$ to $40\text{--}43$), whereas retaining nonlinear scales requires marginalizing over astrophysical feedback models (`BCemu`, `Bacco`, `HMx`, `BFG`, `HMCode2020`) with sufficiently wide priors to keep cosmology unbiased.[^anbajagane-2026][^des-2026a][^des-2026b]
- **Intrinsic alignment model flexibility:** Adopting the more flexible TATT [intrinsic alignment](../concepts/intrinsic-alignments.md) model rather than NLA in DES Y6 shifts the marginalized mean $S_8$ downward by $0.6\sigma$ (from $0.798^{+0.014}_{-0.015}$ to $0.783^{+0.019}_{-0.015}$) and broadens the uncertainty from $1.8\%$ to $2.5\%$.[^des-2026b]
- **Photometric redshift calibration vs. self-calibration:** Enforcing tight external photo-$z$ priors maximizes precision, whereas adopting an uninformative flat prior $\Pi(\Delta z_{\rm ph}) = \mathcal{U}(-1, 1)$ in HSC-Y3 $\times$ SDSS allows the data to self-calibrate residual photo-$z$ biases at the expense of wider $S_8$ errors and reveals sensitivity to the high-$z$ ($z_{\rm ph} > 0.75$) source redshift distribution.[^miyatake-2023]
- **Survey homogeneity vs. sky area:** Relaxing strict image-quality cuts across heterogeneous DECam community programs in DECADE proves robust across 46 catalog and survey-property split tests, indicating that upcoming Stage-IV surveys such as [Rubin Observatory / LSST](../entities/rubin-lsst.md) could expand usable weak-lensing sky area by $\mathcal{O}(30\%)$ to shrink statistical uncertainties on $S_8$.[^anbajagane-2025d][^anbajagane-2026]
- **Extended [dark energy](../concepts/dark-energy.md) models:** Opening the dark energy equation of state $w\mathrm{CDM}$ yields $w = -1.12^{+0.26}_{-0.20}$ with $S_8 = 0.782^{+0.021}_{-0.020}$ in DES Y6 $3\times2\mathrm{pt}$ and $w = -1.57^{+0.38}_{-0.16}$ in DECADE + DES Y3, while weak lensing adds only minor improvements over supernovae and BAO for dynamical dark energy.[^anbajagane-2025d][^des-2026a][^anbajagane-2026]

## Related

- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak-lensing observable probing the late-time matter clustering amplitude $S_8$.
- [Planck](../entities/planck.md) — Primary CMB benchmark whose $\Lambda\mathrm{CDM}$ extrapolation defines the high-redshift $S_8$ reference.
- [$S_8$ Tension](../concepts/s8-tension.md) — Broader cosmological tension between early-universe CMB predictions and late-time structure growth probes.
- [Baryonic Feedback Biases Cosmic Shear](../relationships/baryonic-feedback-biases-cosmic-shear.md) — Nonlinear matter-power suppression affecting small-scale cosmic shear $S_8$ inference.
- [DES Y1 Tensions with Planck](../relationships/des-y1-tensions-with-planck.md) — Earlier DES Year 1 comparison against *Planck* CMB constraints.
- [DES Y3 vs HSC Y3](../relationships/des-y3-vs-hsc-y3.md) — Cross-survey comparison of Stage-III weak-lensing $S_8$ constraints.
- [DES Year 6](../entities/des-y6.md) — Legacy DES cosmic shear and $3\times2\mathrm{pt}$ datasets achieving consistency with primary CMB constraints.
- [HSC-Y3](../entities/hsc-y3.md) — Deep Stage-III survey exhibiting a $\sim 2.5\sigma$ $S_8$ offset in $3\times2\mathrm{pt}$ with SDSS DR11.
- [DESI](../entities/desi.md) — Spectroscopic survey combined with Stage-III weak lensing in shear$\times$RSD fits.
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Astrophysical shear systematic modeled via NLA and TATT prescriptions.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Source redshift calibration systematic capable of shifting inferred $S_8$.

## Source History

- [anbajagane-2026](../sources/anbajagane-2026.md) — Combined DECADE (NGC + SGC) and DES Y3 cosmic shear over $13{,}000\,\mathrm{deg}^2$, obtaining $S_8 = 0.805 \pm 0.019$ within $1.9\sigma$ of *Planck* across six baryonic-suppression models.
- [des-2026b](../sources/des-2026b.md) — Reported legacy DES Y6 cosmic shear constraints ($S_8 = 0.798^{+0.014}_{-0.015}$ NLA; $0.783^{+0.019}_{-0.015}$ TATT), consistent with *Planck* 2018 + ACT DR6 + SPT-3G DR1.
- [des-2026a](../sources/des-2026a.md) — Presented flagship DES Y6 $3\times2\mathrm{pt}$ constraints ($S_8 = 0.789 \pm 0.012$ linear bias; $0.789 \pm 0.011$ nonlinear bias), doubling $\Omega_{\rm m}\text{--}\sigma_8$ precision over DES Y3.
- [semenaite-2026](../sources/semenaite-2026.md) — Performed joint DESI-DR1 full-shape clustering and Stage-III weak-lensing $3\times2\mathrm{pt}$ fits, finding $S_8$ values $1.9\sigma\text{--}2.9\sigma$ below *Planck* across DES-Y3, HSC-Y3, and KiDS-1000.
- [anbajagane-2025d](../sources/anbajagane-2025d.md) — Derived DECADE NGC ($S_8 = 0.791^{+0.027}_{-0.032}$) and DECADE + DES Y3 ($S_8 = 0.791 \pm 0.023$) cosmic shear constraints, consistent within $1\text{--}1.5\sigma$ of *Planck* 2018.
- [miyatake-2023](../sources/miyatake-2023.md) — Conducted blinded HSC-Y3 $\times$ SDSS DR11 $3\times2\mathrm{pt}$ analysis yielding $S_8 = 0.763^{+0.040}_{-0.036}$ ($\sim 2.5\sigma$ below *Planck*) with self-calibrated photo-$z$ bias.
- [abdalla-2022](../sources/abdalla-2022.md) — Outlined the Snowmass 2021 roadmap emphasizing blind multi-probe measurements and testable theoretical predictions to resolve cosmological tensions.

[^abdalla-2022]: Cosmology intertwined: A review of the particle physics, astrophysics, and cosmology associated with the cosmological tensions and anomalies. human:abdalla-elcio. 2022.
[^anbajagane-2025d]: The DECADE cosmic shear project IV: cosmological constraints from 107 million galaxies across 5,400 deg 2 of the sky. human:anbajagane-d. 2025.
[^anbajagane-2026]: Dark Energy Camera All Data Everywhere cosmic shear project. V. Constraints on cosmology and astrophysics from 270 million galaxies across <inline-formula><mml:math><mml:mn>13,000</mml:mn><mml:mtext> </mml:mtext><mml:mrow><mml:msup><mml:mrow><mml:mi>deg</mml:mi></mml:mrow><mml:mrow><mml:mn>2</mml:mn></mml:mrow></mml:msup></mml:mrow></mml:math></inline-formula> of the sky. human:anbajagane-d. 2026.
[^des-2026a]: Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing. human:des-collaboration. 2026.
[^des-2026b]: Dark Energy Survey Year 6 Results: Cosmological Constraints from Cosmic Shear. human:des-collaboration. 2026.
[^miyatake-2023]: Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the emulator based halo model. human:miyatake-hironao. 2023.
[^semenaite-2026]: Joint cosmological fits to DESI-DR1 full-shape clustering and weak gravitational lensing in configuration space. human:semenaite-a. 2026.
