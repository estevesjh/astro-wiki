---
type: Concept
title: "Dark Energy Equation of State"
description: "Parameterization of dark energy through a constant $w$ or time-varying $w(a) = w_0 + (1-a)w_a$ used to test late-time cosmic expansion and structure growth beyond flat $\\Lambda$CDM."
tags: ["model", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:37:00Z }
sources:
  - id: "adame-2025b"
    resource: "../sources/adame-2025b.md"
    title: "DESI 2024 VI: cosmological constraints from the measurements of baryon acoustic oscillations"
    author: "human:adame-a-g"
    last_modified: 2025-01-01T00:00:00Z
  - id: "alam-2017"
    resource: "../sources/alam-2017.md"
    title: "The clustering of galaxies in the completed SDSS-III Baryon Oscillation Spectroscopic Survey: cosmological analysis of the DR12 galaxy sample"
    author: "human:alam-shadab"
    last_modified: 2017-01-01T00:00:00Z
  - id: "benson-2013"
    resource: "../sources/benson-2013.md"
    title: "Cosmological Constraints from Sunyaev-Zel'dovich-selected Clusters with X-Ray Observations in the First 178 deg<SUP>2</SUP> of the South Pole Telescope Survey"
    author: "human:benson-b-a"
    last_modified: 2013-01-01T00:00:00Z
  - id: "beutler-2011"
    resource: "../sources/beutler-2011.md"
    title: "The 6dF Galaxy Survey: baryon acoustic oscillations and the local Hubble constant"
    author: "human:beutler-florian"
    last_modified: 2011-01-01T00:00:00Z
  - id: "semboloni-2011"
    resource: "../sources/semboloni-2011.md"
    title: "Quantifying the effect of baryon physics on weak lensing tomography"
    author: "human:semboloni-elisabetta"
    last_modified: 2011-01-01T00:00:00Z
---

# Dark Energy Equation of State

## Definition

The dark energy equation of state is a phenomenological extension beyond the spatially flat $\Lambda$CDM cosmological model, parameterized either as a constant parameter $w$[^benson-2013][^beutler-2011][^alam-2017] or as a time-varying function of the cosmological scale factor $a$, $w(a) = w_0 + (1-a)w_a$.[^adame-2025b] Deviations from the $\Lambda$CDM expectation—such as dynamical behavior with $w_0 > -1$ and $w_a < 0$—probe the physical nature of cosmic acceleration across redshift.[^adame-2025b]

## Mathematical Formulation

$$w(a) = w_0 + (1 - a)w_a$$

In this time-varying parameterization, $w_0$ represents the present-day equation-of-state parameter and $w_a$ describes its evolution with scale factor $a$, while constant-equation-of-state analyses fix $w_a = 0$ and fit a single parameter $w$ (or $w_0$).[^adame-2025b][^beutler-2011][^semboloni-2011]

At low redshift, distance-redshift measurements constrain matter density with explicit sensitivity to $w$ and spatial curvature $\Omega_k$; for example, a WMAP-7-independent fit to 6dFGS clustering yields:[^beutler-2011]

$$\Omega_m = 0.287 + 0.039(1+w) + 0.039\Omega_k \pm 0.027$$

[^beutler-2011]

## How It Works

Cosmic microwave background (CMB) data alone exhibit a geometric degeneracy between the Hubble constant $H_0$ and the dark energy equation of state $w$.[^beutler-2011] Combining CMB likelihoods with late-time geometric and growth-of-structure probes—such as **Baryon Acoustic Oscillations (BAO)** (`concepts/baryon-acoustic-oscillations`, candidate), Type Ia supernovae (SNe), galaxy cluster counts, and weak lensing tomography—breaks these geometric degeneracies and isolates $w$, $w_0$, and $w_a$.[^beutler-2011][^benson-2013][^alam-2017][^adame-2025b]

Specifically, low-redshift BAO measurements (such as 6dFGS at $z_{\rm eff} = 0.106$) provide an inferred distance scale $D_V(z_{\rm eff})$ that is nearly insensitive to $\Omega_k$ and $w$, anchoring $H_0$ directly when calibrated by the CMB sound horizon and thereby breaking the $H_0$–$w$ degeneracy when paired with higher-redshift BAO.[^beutler-2011] At intermediate and high redshifts ($0.1 < z < 4.2$), separating the transverse scale $D_{\mathrm{M}}(z)/r_{\mathrm{d}}$ from the line-of-sight scale $D_{\mathrm{H}}(z)/r_{\mathrm{d}}$ via BAO and the **Alcock–Paczynski Effect** (`concepts/alcock-paczynski-effect`, candidate) sharpens constraints on expansion history and dynamical dark energy.[^alam-2017][^adame-2025b]

## Key Points

- **Geometric degeneracy breaking:** Combining BAO distance measurements with CMB data breaks the $H_0$–$w$ degeneracy present in CMB-only analyses; adding Type Ia supernova compilations further constrains dynamical $(w_0, w_a)$ parameter space.[^beutler-2011][^adame-2025b]
- **Multi-probe complementarity:** Galaxy clustering (BAO and redshift-space distortions), Sunyaev–Zel'dovich (SZ) selected galaxy cluster abundance with X-ray mass calibration, and **Weak Lensing Tomography** (`concepts/weak-lensing-tomography`, candidate) provide independent and complementary constraints on $w$.[^benson-2013][^alam-2017][^semboloni-2011]
- **Sensitivity to baryonic systematics in cosmic shear:** In **Weak Lensing Tomography** (`concepts/weak-lensing-tomography`, candidate), interpreting matter power spectra affected by active galactic nuclei (AGN) feedback using dark-matter-only predictions induces a $\sim 40\%$ bias in $w_0$, exceeding the $\sim 1\%$ to few-percent statistical errors targeted by Euclid-like surveys.[^semboloni-2011]
- **Mitigation trade-offs:** Discarding small angular scales ($\lesssim 40$ arcminutes) in cosmic shear mitigates baryonic bias in $w_0$ at the cost of a factor of three increase in dark energy parameter uncertainties, whereas calibrating an extended **Halo Model** (`concepts/halo-model`, candidate) on halo gas fractions and stellar masses reduces the $w_0$ bias to the level of Euclid-like statistical errors.[^semboloni-2011]

## Measurement & Model Evolution

- **2025:** Using over 6 million extragalactic redshifts ($0.1 < z < 4.2$) from **Dark Energy Spectroscopic Instrument (DESI)** (`entities/desi`, candidate) DR1 BAO combined with **Planck** (`entities/planck`, candidate) and ACT CMB data and Type Ia supernovae (Pantheon+, Union3, or DES-SN5YR), a time-varying equation of state $w(a) = w_0 + (1-a)w_a$ with hints of $w_0 > -1$ and $w_a < 0$ is favored over $\Lambda$CDM at $2.5\sigma$–$3.9\sigma$ significance depending on the supernova dataset.[^adame-2025b]
- **2017:** The completed **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) III BOSS DR12 consensus BAO and full-shape RSD/AP analysis ($1.2\;\text{million}$ galaxies at $z_{\rm eff} = 0.38, 0.51, 0.61$) combined with **Planck** (`entities/planck`, candidate) 2015 CMB likelihoods (and JLA Type Ia supernovae in extended runs) constrains the dark energy equation of state while strongly affirming spatially flat $\Lambda$CDM with General Relativity *(partially superseded in BAO precision and extended to dynamical $(w_0, w_a)$ evidence by [adame-2025b](../sources/adame-2025b.md))*.[^alam-2017]
- **2013:** Analyzing 18 SZ-selected clusters ($z > 0.3$) in the first $178\;\text{deg}^2$ of **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) with **Chandra X-ray Observatory** (`entities/chandra`, candidate) and **XMM-Newton** (`entities/xmm-newton`, candidate) $Y_X$ mass calibration alongside external CMB, BAO, SNe, and $H_0$ datasets constrains the constant dark energy equation of state $w$ together with other extensions beyond flat $\Lambda$CDM.[^benson-2013]
- **2011:** Combining **6dF Galaxy Survey (6dFGS)** (`entities/6dfgs`, candidate) low-redshift BAO ($z_{\rm eff} = 0.106$, $D_V(z_{\rm eff}) = 456 \pm 27\;\mathrm{Mpc}$) with WMAP-7 CMB and higher-redshift BAO breaks the $H_0$–$w$ degeneracy to measure $w = -0.97 \pm 0.13$ *(superseded by [alam-2017](../sources/alam-2017.md) and [adame-2025b](../sources/adame-2025b.md))*.[^beutler-2011]
- **2011:** Hydrodynamic simulations from **OverWhelmingly Large Simulations (OWLS)** (`entities/owls`, candidate) show that AGN feedback suppresses the total matter power spectrum by $\sim 10\%$ on scales of $0.1 - 10\,h^{-1}\,{\rm Mpc}$ at $z = 0$ relative to dark-matter-only runs, biasing $w_0$ by $\sim 40\%$ in uncorrected cosmic shear tomography unless mitigated by angular scale cuts or a baryon-calibrated **Halo Model** (`concepts/halo-model`, candidate).[^semboloni-2011]

## Applications

- **Spectroscopic BAO and RSD surveys:** Measuring $D_{\mathrm{M}}(z)/r_{\mathrm{d}}$, $D_{\mathrm{H}}(z)/r_{\mathrm{d}}$, $D_{\mathrm{V}}(z)/r_{\mathrm{d}}$, and $f\sigma_8(z)$ across $0.1 < z < 4.2$ in 6dFGS, BOSS DR12, and DESI DR1 to constrain constant $w$ and dynamical $(w_0, w_a)$ when combined with CMB and Type Ia supernovae.[^beutler-2011][^alam-2017][^adame-2025b]
- **Cluster Cosmology (`concepts/cluster-cosmology`, candidate):** Jointly fitting cosmological parameters—including $w$—and observable–mass scaling relations ($Y_X$–$M_{500}$ and SZ significance–mass) in **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) cluster samples combined with external CMB, BAO, SNe, and $H_0$ priors.[^benson-2013]
- **Stage-IV Weak Lensing Surveys:** Forecasting statistical uncertainties and controlling baryonic feedback systematics on $w_0$ at the $\sim 1\%$ to few-percent level for Euclid-like weak lensing tomography missions.[^semboloni-2011]

## Related Concepts

- **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) — Constrains $w$ via SZ-selected cluster counts combined with X-ray mass calibration and external geometric probes.[^benson-2013]
- **Halo Model** (`concepts/halo-model`, candidate) — Extended with separate dark matter, gas, and stellar components calibrated on group/cluster gas fractions to mitigate $\sim 40\%$ baryonic biases in $w_0$.[^semboloni-2011]
- **Baryon Acoustic Oscillations (BAO)** (`concepts/baryon-acoustic-oscillations`, candidate) — Standard-ruler distance measurements that break CMB geometric degeneracies on $H_0$, $w$, and $(w_0, w_a)$.[^beutler-2011][^alam-2017][^adame-2025b]
- **Weak Lensing Tomography** (`concepts/weak-lensing-tomography`, candidate) — Cosmic shear probe targeting percent-level $w_0$ precision while requiring control of AGN feedback power suppression.[^semboloni-2011]

## Source History

- [adame-2025b](../sources/adame-2025b.md) — Presents DESI DR1 BAO constraints across $0.1 < z < 4.2$ and reports $2.5\sigma$–$3.9\sigma$ preference for time-varying $w(a) = w_0 + (1-a)w_a$ ($w_0 > -1$, $w_a < 0$) over $\Lambda$CDM when combined with CMB and Type Ia supernovae.[^adame-2025b]
- [alam-2017](../sources/alam-2017.md) — Delivers consensus BAO and RSD/AP cosmological constraints from BOSS DR12 combined with Planck 2015 CMB likelihoods, tightly constraining the dark energy equation of state and affirming flat $\Lambda$CDM.[^alam-2017]
- [benson-2013](../sources/benson-2013.md) — Combines 18 SPT-SZ clusters ($z > 0.3$) and Chandra/XMM-Newton $Y_X$ mass calibration with external CMB, BAO, SNe, and $H_0$ data to constrain $w$ alongside other $\Lambda$CDM extensions.[^benson-2013]
- [beutler-2011](../sources/beutler-2011.md) — Detects the BAO peak in 6dFGS at $z_{\rm eff} = 0.106$ and breaks the CMB $H_0$–$w$ degeneracy with WMAP-7 and higher-redshift BAO to measure $w = -0.97 \pm 0.13$.[^beutler-2011]
- [semboloni-2011](../sources/semboloni-2011.md) — Quantifies a $\sim 40\%$ baryonic feedback bias on $w_0$ in dark-matter-only weak lensing tomography analyses using OWLS simulations and demonstrates mitigation via scale cuts or a calibrated halo model.[^semboloni-2011]

[^adame-2025b]: DESI 2024 VI: cosmological constraints from the measurements of baryon acoustic oscillations. Adame, A. G. 2025.
[^alam-2017]: The clustering of galaxies in the completed SDSS-III Baryon Oscillation Spectroscopic Survey: cosmological analysis of the DR12 galaxy sample. Alam, Shadab. 2017.
[^benson-2013]: Cosmological Constraints from Sunyaev-Zel'dovich-selected Clusters with X-Ray Observations in the First 178 deg<SUP>2</SUP> of the South Pole Telescope Survey. Benson, B. A. 2013.
[^beutler-2011]: The 6dF Galaxy Survey: baryon acoustic oscillations and the local Hubble constant. Beutler, Florian. 2011.
[^semboloni-2011]: Quantifying the effect of baryon physics on weak lensing tomography. Semboloni, Elisabetta. 2011.
