---
type: Concept
title: "Intrinsic Alignments"
description: "Astrophysical weak-lensing systematic arising from coherent galaxy shape alignments, modeled in multi-probe cosmological analyses using frameworks such as Tidal Alignment and Tidal Torquing (TATT) and Nonlinear Alignment (NLA)."
tags: ["systematic", "weak-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:37:48Z }
sources:
  - id: "abbott-2023a"
    resource: "../sources/abbott-2023a.md"
    title: "Joint analysis of Dark Energy Survey Year 3 data and CMB lensing from SPT and Planck. III. Combined cosmological constraints"
    author: "human:abbott-t-m-c"
    last_modified: 2023-01-01T00:00:00Z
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
  - id: "bigwood-2024"
    resource: "../sources/bigwood-2024.md"
    title: "Weak lensing combined with the kinetic Sunyaev-Zel'dovich effect: a study of baryonic feedback"
    author: "human:bigwood-l"
    last_modified: 2024-01-01T00:00:00Z
  - id: "des-2026c"
    resource: "../sources/des-2026c.md"
    title: "Constraints on Dynamical Dark Energy from Multiple Probes in the Full Dark Energy Survey"
    author: "human:des-collaboration"
    last_modified: 2026-01-01T00:00:00Z
---

# Intrinsic Alignments

## Definition
In weak gravitational lensing and multi-probe large-scale structure analyses (such as cosmic shear and $3\times2\mathrm{pt}$, $5\times2\mathrm{pt}$, and $6\times2\mathrm{pt}$ combinations), intrinsic alignments represent an astrophysical systematic modeled alongside $\Lambda$CDM cosmology, galaxy bias, magnification, multiplicative shear bias, and photometric redshift uncertainties.[^abbott-2023a] In the **DES Year 3** (`entities/des-y3`, candidate) joint optical and cosmic microwave background (CMB) lensing analysis, intrinsic alignments are parameterized via the Tidal Alignment and Tidal Torquing (TATT) model in the fiducial baseline and tested against the simpler Nonlinear Alignment (NLA) model.[^abbott-2023a]

## Mathematical Formulation
In the joint **DES Year 3** (`entities/des-y3`, candidate), **South Pole Telescope (SPT)** (`entities/spt-sz`, candidate), and **Planck Collaboration / CMB** (`entities/planck`, candidate) 5x2pt and 6x2pt analysis, intrinsic alignments are formulated using the Tidal Alignment and Tidal Torquing (TATT) model as the baseline parameterization, with explicit priors specified alongside $\Lambda$CDM cosmological parameters, galaxy bias, magnification, multiplicative shear bias, and photometric redshift uncertainties, while the Nonlinear Alignment (NLA) model provides a simpler alternative parameterization for systematic robustness testing.[^abbott-2023a] Explicit mathematical equations and numerical prior bounds for TATT and NLA are not included in the provided source excerpts (the [abbott-2023a](../sources/abbott-2023a.md) excerpt covers only the conclusions and parts of Appendices A–C, and the remaining source excerpts focus on cosmological constraints, baryonic feedback, and multi-probe combinations without reproducing their intrinsic alignment equations).[^abbott-2023a][^bigwood-2024][^anbajagane-2025d][^anbajagane-2026][^des-2026c]

## How It Works
Within joint weak-lensing and galaxy-clustering likelihoods, intrinsic alignment parameters are jointly marginalized alongside cosmological parameters and other astrophysical and observational nuisance parameters—such as nonlinear galaxy bias, photometric redshift calibration uncertainties, multiplicative shear bias, and small-scale baryonic suppression models—to obtain unbiased constraints on structure growth ($S_8$) and matter density ($\Omega_{\rm m}$).[^abbott-2023a][^bigwood-2024][^anbajagane-2026] Model sensitivity is evaluated by comparing the baseline TATT parameterization against the simpler NLA alternative in systematic robustness tests on the full data vector.[^abbott-2023a]

## Key Points
- In the **DES Year 3** (`entities/des-y3`, candidate) + **South Pole Telescope (SPT)** (`entities/spt-sz`, candidate) + **Planck Collaboration / CMB** (`entities/planck`, candidate) 5x2pt/6x2pt analysis (using the first four **MagLim** (`entities/maglim`, candidate) lens bins and four **MetaCalibration** (`entities/metacalibration`, candidate) source bins), switching from the baseline TATT model to the simpler NLA intrinsic alignment model produces minimal shifts relative to the baseline cosmological results.[^abbott-2023a]
- Controlling intrinsic alignments operates in tandem with other systematic mitigations in cosmic shear and $3\times2\mathrm{pt}$ analyses, including nonlinear galaxy bias modeling (which improves $S_8$ and $\Omega_{\rm m}$ precision by roughly $10\%$ in 5x2pt), **Hyperrank** (`entities/hyperrank`, candidate) source redshift-distribution sampling, survey-property split tests, and small-scale baryonic feedback modeling (`BCEmu`, `HMCode2020`, `SP(k)`, `Bacco`, `HMx`, `BFG`).[^abbott-2023a][^bigwood-2024][^anbajagane-2025d][^anbajagane-2026]
- Next-generation weak-lensing and CMB-lensing experiments—including **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate), **Nancy Grace Roman Space Telescope** (`entities/roman`, candidate), **Euclid** (`entities/euclid`, candidate), **Simons Observatory** (`entities/simons-observatory`, candidate), and **CMB-S4** (`entities/cmb-s4`, candidate)—require robust cross-correlation and systematic modeling to resolve potential **S_8 / sigma_8 cosmological tension** (`concepts/s8-tension`, candidate) and stress-test $\Lambda$CDM.[^abbott-2023a]

## Measurement & Model Evolution
- **2026 ([des-2026c](../sources/des-2026c.md)):** The full six-year **Dark Energy Survey (DES)** (`entities/des`, candidate) multi-probe analysis combines $3\times2\mathrm{pt}$ (cosmic shear, galaxy-galaxy lensing, and galaxy clustering across $\sim 4,300\,\mathrm{deg}^2$) with DES-SN5YR ($\sim 1,500$ SNe Ia) and DES Y6 angular BAO ($z_{\mathrm{eff}} = 0.85$), finding $w_0 = -0.84 \pm 0.10$ and $w_a = -0.44^{+0.60}_{-0.55}$ internally ($w_0 = -0.82 \pm 0.05$, $w_a = -0.63^{+0.21}_{-0.18}$ with DESI DR2 BAO and primary CMB) and confirming that the $S_8$ offset between $3\times2\mathrm{pt}$ and primary CMB remains at $1.7\sigma$ ($1.2\sigma$ in 2D $\Omega_m\text{--}S_8$) in $w_0\text{--}w_a$ space (explicit intrinsic alignment parameters are not detailed in the provided summary excerpt).[^des-2026c]
- **2026 ([anbajagane-2026](../sources/anbajagane-2026.md)):** Joint cosmic shear analysis of 270 million galaxies across $13,\!000\text{ deg}^2$ combining **DECADE** (`entities/decade`, candidate) NGC ($5,\!400\text{ deg}^2$) and SGC ($3,\!400\text{ deg}^2$) with **DES Year 3** (`entities/des-y3`, candidate) ($\approx 4,\!000\text{ deg}^2$) constrains $S_8 = 0.805^{+0.019}_{-0.019}$ and $\Omega_{\rm m} = 0.262^{+0.023}_{-0.036}$ in $\Lambda\mathrm{CDM}$ (consistent within $1.9\sigma$ of **Planck Collaboration / CMB** (`entities/planck`, candidate)) alongside six baryonic-suppression models (explicit intrinsic alignment parameters are not detailed in the provided summary excerpt).[^anbajagane-2026]
- **2025 ([anbajagane-2025d](../sources/anbajagane-2025d.md)):** The **DECADE** (`entities/decade`, candidate) cosmic shear analysis of $107$ million galaxies across $5{,}412\,\mathrm{deg}^2$ achieves $S_8 = 0.791^{+0.027}_{-0.032}$ alone and $S_8 = 0.791 \pm 0.023$ jointly with **DES Year 3** (`entities/des-y3`, candidate) over $\approx 10{,}000\,\mathrm{deg}^2$, validated across 46 survey-property split tests *(superseded in sky coverage and sample size by [anbajagane-2026](../sources/anbajagane-2026.md))* (explicit intrinsic alignment parameters are not detailed in the provided summary excerpt).[^anbajagane-2025d]
- **2024 ([bigwood-2024](../sources/bigwood-2024.md)):** Joint analysis of **DES Year 3** (`entities/des-y3`, candidate) cosmic shear with **Atacama Cosmology Telescope DR5** (`entities/act-dr5`, candidate) and **BOSS CMASS** (`entities/boss-cmass`, candidate) kinetic Sunyaev-Zel'dovich measurements using `BCEmu7` baryonification yields $S_8 = 0.823^{+0.019}_{-0.020}$ and constrains small-scale matter power spectrum suppression (explicit intrinsic alignment parameters are not detailed in the provided summary excerpt).[^bigwood-2024]
- **2023 ([abbott-2023a](../sources/abbott-2023a.md)):** Joint **DES Year 3** (`entities/des-y3`, candidate) + **South Pole Telescope (SPT)** (`entities/spt-sz`, candidate) + **Planck Collaboration / CMB** (`entities/planck`, candidate) 5x2pt/6x2pt analysis establishes TATT intrinsic alignment priors as its baseline and demonstrates minimal cosmological parameter shifts when switching to NLA *(DES Y3 $3\times2\mathrm{pt}$ weak lensing dataset superseded in survey duration by the full six-year DES analysis in [des-2026c](../sources/des-2026c.md))*.[^abbott-2023a]

## Applications
- **Optical + CMB Lensing Multi-Probe Analyses ($5\times2\mathrm{pt}$ / $6\times2\mathrm{pt}$):** Used in **DES Year 3** (`entities/des-y3`, candidate) + **South Pole Telescope (SPT)** (`entities/spt-sz`, candidate) + **Planck Collaboration / CMB** (`entities/planck`, candidate) cross-correlations to test TATT vs. NLA sensitivity in joint structure-growth constraints.[^abbott-2023a]
- **Wide-Field Cosmic Shear and Baryon-Suppression Studies:** Part of the weak-lensing modeling pipeline across Stage-III cosmic shear surveys such as **DES Year 3** (`entities/des-y3`, candidate) and **DECADE** (`entities/decade`, candidate) ($5{,}412\,\mathrm{deg}^2$ to $13,\!000\,\mathrm{deg}^2$), including joint weak-lensing and kSZ constraints on baryonic feedback.[^bigwood-2024][^anbajagane-2025d][^anbajagane-2026]
- **Full-Survey Dynamical Dark Energy Combinations ($3\times2\mathrm{pt}$ + SN Ia + BAO):** Contributes to the $3\times2\mathrm{pt}$ growth-of-structure likelihood in the full six-year **Dark Energy Survey (DES)** (`entities/des`, candidate) multi-probe constraints on $w_0$ and $w_a$.[^des-2026c]

## Related Concepts
- **S_8 / sigma_8 cosmological tension** (`concepts/s8-tension`, candidate) — Weak lensing and multi-probe analyses rely on controlling systematics such as intrinsic alignments and baryonic feedback to evaluate $S_8$ consistency between late-time structure probes and primary CMB measurements.[^abbott-2023a][^bigwood-2024][^des-2026c]
- **Baryonic feedback** (`concepts/baryonic-feedback`, candidate) — Co-modeled systematic alongside intrinsic alignments in small-scale cosmic shear analyses that suppresses the nonlinear matter power spectrum and trades off against $S_8$.[^bigwood-2024][^anbajagane-2026]

## Source History
- [abbott-2023a](../sources/abbott-2023a.md) — Establishes TATT intrinsic alignment priors in the DES Y3 + SPT + Planck 5x2pt/6x2pt analysis and shows minimal sensitivity when switching to NLA.[^abbott-2023a]
- [bigwood-2024](../sources/bigwood-2024.md) — Combines DES Y3 cosmic shear with ACT DR5 + BOSS CMASS kSZ to constrain $S_8$ and baryonic feedback suppression (intrinsic alignment details not included in the provided summary excerpt).[^bigwood-2024]
- [anbajagane-2025d](../sources/anbajagane-2025d.md) — Presents DECADE cosmic shear constraints from $107$ million galaxies across $5{,}412\,\mathrm{deg}^2$ and joint DECADE + DES Y3 constraints (intrinsic alignment details not included in the provided summary excerpt).[^anbajagane-2025d]
- [anbajagane-2026](../sources/anbajagane-2026.md) — Combines DECADE NGC + SGC and DES Y3 across 270 million galaxies and $13,\!000\,\mathrm{deg}^2$ to constrain $\Lambda\mathrm{CDM}$, dynamical dark energy, and six baryonic-suppression models (intrinsic alignment details not included in the provided summary excerpt).[^anbajagane-2026]
- [des-2026c](../sources/des-2026c.md) — Combines full six-year DES $3\times2\mathrm{pt}$ with DES-SN5YR and DES Y6 BAO to constrain dynamical dark energy and probe the $S_8$ offset with primary CMB (intrinsic alignment details not included in the provided summary excerpt).[^des-2026c]

[^abbott-2023a]: Joint analysis of Dark Energy Survey Year 3 data and CMB lensing from SPT and Planck. III. Combined cosmological constraints. Abbott, T. M. C. 2023.
[^anbajagane-2025d]: The DECADE cosmic shear project IV: cosmological constraints from 107 million galaxies across 5,400 deg 2 of the sky. Anbajagane, D. 2025.
[^anbajagane-2026]: Dark Energy Camera All Data Everywhere cosmic shear project. V. Constraints on cosmology and astrophysics from 270 million galaxies across <inline-formula><mml:math><mml:mn>13,000</mml:mn><mml:mtext> </mml:mtext><mml:mrow><mml:msup><mml:mrow><mml:mi>deg</mml:mi></mml:mrow><mml:mrow><mml:mn>2</mml:mn></mml:mrow></mml:msup></mml:mrow></mml:math></inline-formula> of the sky. Anbajagane, D. 2026.
[^bigwood-2024]: Weak lensing combined with the kinetic Sunyaev-Zel'dovich effect: a study of baryonic feedback. Bigwood, L. 2024.
[^des-2026c]: Constraints on Dynamical Dark Energy from Multiple Probes in the Full Dark Energy Survey. DES Collaboration. 2026.
