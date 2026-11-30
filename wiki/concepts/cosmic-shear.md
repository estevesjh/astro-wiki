---
type: Concept
title: "Cosmic Shear"
description: "Weak gravitational lensing two-point correlations of coherent distortions in distant galaxy shapes used to probe the late-time matter distribution, cosmological parameters, and baryonic feedback."
tags: ["observable", "weak-lensing", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:36:57Z }
sources:
  - id: "abbott-2022"
    resource: "../sources/abbott-2022.md"
    title: "Dark Energy Survey Year 3 results: Cosmological constraints from galaxy clustering and weak lensing"
    author: "human:abbott-t-m-c"
    last_modified: 2022-01-01T00:00:00Z
  - id: "anbajagane-2025b"
    resource: "../sources/anbajagane-2025b.md"
    title: "The DECADE cosmic shear project II: photometric redshift calibration of the source galaxy sample"
    author: "human:anbajagane-d"
    last_modified: 2025-01-01T00:00:00Z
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
  - id: "des-2026a"
    resource: "../sources/des-2026a.md"
    title: "Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing"
    author: "human:des-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "mead-2015"
    resource: "../sources/mead-2015.md"
    title: "An accurate halo model for fitting non-linear cosmological power spectra and baryonic feedback models"
    author: "human:mead-a-j"
    last_modified: 2015-01-01T00:00:00Z
  - id: "miyatake-2023"
    resource: "../sources/miyatake-2023.md"
    title: "Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the emulator based halo model"
    author: "human:miyatake-hironao"
    last_modified: 2023-01-01T00:00:00Z
  - id: "schneider-2019"
    resource: "../sources/schneider-2019.md"
    title: "Quantifying baryon effects on the matter power spectrum and the weak lensing shear correlation"
    author: "human:schneider-aurel"
    last_modified: 2019-01-01T00:00:00Z
  - id: "schutt-2025"
    resource: "../sources/schutt-2025.md"
    title: "Dark Energy Survey Year 6 Results: Point-Spread Function Modeling"
    author: "human:schutt-t"
    last_modified: 2025-01-01T00:00:00Z
  - id: "to-2024b"
    resource: "../sources/to-2024b.md"
    title: "Deciphering baryonic feedback with galaxy clusters"
    author: "human:to-chun-hao"
    last_modified: 2024-01-01T00:00:00Z
  - id: "zuntz-2018"
    resource: "../sources/zuntz-2018.md"
    title: "Dark Energy Survey Year 1 results: weak lensing shape catalogues"
    author: "human:zuntz-j"
    last_modified: 2018-01-01T00:00:00Z
---

# Cosmic Shear

## Definition
Cosmic shear is the weak gravitational lensing signal extracted from coherent two-point correlations in the observed shapes of distant source galaxies across the sky, probing the projected matter distribution and growth of cosmic structure on linear and nonlinear scales.[^zuntz-2018][^schneider-2019][^des-2026a] Measured either on its own across wide-field imaging catalogs or jointly with galaxy clustering and galaxy–galaxy lensing in **3x2pt** (`concepts/3x2pt-analysis`, candidate) analyses, cosmic shear primarily constrains the amplitude parameter $S_8$ and the matter density $\Omega_{\rm m}$ while also providing sensitivity to dark energy and small-scale **Baryonic Feedback** (`concepts/baryonic-feedback`, candidate).[^abbott-2022][^bigwood-2024][^anbajagane-2026]

## Mathematical Formulation
Cosmic shear two-point statistics are commonly expressed in real space via the tomographic angular shear correlation functions $\xi_\pm(\theta)$ (denoted $\xi_\pm(\vartheta)$ in some analyses) or in harmonic space via the weak-lensing angular shear/convergence power spectrum $C(\ell)$.[^mead-2015][^schneider-2019][^miyatake-2023][^des-2026a] Because cosmic shear exhibits a degeneracy between the matter density $\Omega_{\rm m}$ and the matter clustering amplitude $\sigma_8$, constraints are conventionally summarized by the parameter $S_8$:[^miyatake-2023][^schutt-2025]

$$S_8 \equiv \sigma_8 \left(\frac{\Omega_{\rm m}}{0.3}\right)^{0.5}$$

where survey-specific projections can further tighten constraints along modified exponents such as $S'_8 = \sigma_8(\Omega_{\rm m}/0.3)^{0.22}$.[^miyatake-2023][^schutt-2025] On small physical scales ($k > 0.1\,h\,\mathrm{Mpc}^{-1}$ or $< 1\,h^{-1}\,\mathrm{Mpc}$), theoretical predictions depend on modeling **Baryonic Feedback** (`concepts/baryonic-feedback`, candidate) in the nonlinear matter power spectrum—for example through **Halo Model** (`concepts/halo-model`, candidate) parameters such as $(A, \eta_0)$ or `HMCode2020` $\Theta_{\rm AGN}$, or through **Baryonic Correction** (`concepts/baryonic-feedback`, candidate) halo gas ejection radii $r_{\rm ej} = \theta_{\rm ej} r_{200}$.[^mead-2015][^schneider-2019][^bigwood-2024][^to-2024b][^des-2026a]

## How It Works
Wide-field imaging surveys construct cosmic shear catalogs by measuring galaxy shapes from multi-band exposures, separating stars from galaxies, and modeling the point-spread function (PSF) across the focal plane—using tools such as **Piff** (`entities/piff`, candidate)—because PSF size errors induce multiplicative shear bias and PSF shape errors cause additive shear bias.[^zuntz-2018][^schutt-2025] Modern catalogs calibrate multiplicative shear biases $m$, noise, model, detection, and blending effects using internal forward-modeling methods such as `METACALIBRATION` and `Metadetection` or image-simulation-calibrated pipelines such as `IM3SHAPE` seeded with **Hubble Space Telescope (HST)** (`entities/hst`, candidate) morphologies.[^zuntz-2018][^abbott-2022][^des-2026a]

Source galaxies are divided into tomographic redshift bins whose ensemble redshift distributions $n(z)$ are calibrated using Bayesian self-organizing maps (SOMPZ) linked to deep fields via synthetic source injection (`Balrog`) and cross-checked with spectroscopic clustering redshifts (WZ), or self-calibrated jointly with galaxy–galaxy lensing under wide priors on residual photo-$z$ shifts $\Delta z_{\rm ph}$.[^abbott-2022][^miyatake-2023][^anbajagane-2025b][^des-2026a] To extract unbiased cosmological parameters from $\xi_\pm(\theta)$, analyses either apply angular scale cuts to remove small-scale baryonic uncertainties or explicitly marginalize over baryonic-suppression models (`HMCode2020`, `BCEmu`, `SP(k)`, `Bacco`, `HMx`, `BFG`) calibrated or jointly fitted with external gas probes such as the kinetic or thermal Sunyaev-Zel'dovich effects.[^bigwood-2024][^to-2024b][^anbajagane-2026]

## Key Points
- **Sensitivity to small scales and baryonic suppression:** Cosmic shear is sensitive to the matter correlation function on scales $< 1\,h^{-1}\,\mathrm{Mpc}$, where AGN-driven feedback suppresses the matter power spectrum by $15\text{--}30\%$ around $k \sim 10\,h\,\mathrm{Mpc}^{-1}$ and reduces $C(\ell)$ by $10\text{--}20\%$ beyond $\ell \sim 200\text{--}1000$.[^schneider-2019][^bigwood-2024][^to-2024b]
- **Scale cuts vs. baryon modeling tradeoff:** Excising feedback-affected scales discards roughly one-third of the cosmic shear signal-to-noise in **DES Year 1** (`entities/des-y1`, candidate) and **DES Year 3** (`entities/des-y3`, candidate) and can leave a residual $\approx 0.3\sigma$ bias in $(S_8, \Omega_{\rm m})$, whereas analyzing all scales with flexible baryon models absorbs small-scale information into self-calibrating the baryon parameters.[^to-2024b][^anbajagane-2026]
- **External degeneracy breaking:** Combining **DES Year 3** (`entities/des-y3`, candidate) cosmic shear with **Atacama Cosmology Telescope DR5 (ACT DR5)** (`entities/act-dr5`, candidate) kinetic Sunyaev-Zel'dovich measurements shifts $S_8$ upward to $0.823^{+0.019}_{-0.020}$ and points toward stronger baryonic feedback than most hydrodynamical simulations, while weak-lensing-calibrated tSZ cluster masses $\langle M | Y_{500c} \rangle$ can constrain $1\,h^{-1}\,\mathrm{Mpc}$ suppression to $\simeq 2\%$.[^bigwood-2024][^to-2024b]
- **PSF and chromatic systematics:** Second-order ($\langle \bm{q}_2\bm{q}_2 \rangle$) and fourth-order ($\langle \bm{q}_4\bm{q}_4 \rangle$) PSF moment residuals, chromatic seeing, and differential chromatic refraction (DCR) directly contaminate cosmic shear; color-dependent PSF modeling and Gaia/IR star selection in **DES Year 6** (`entities/des-y6`, candidate) reduced $g$-band chromatic size residuals by an order of magnitude and DCR shape residuals by $\sim 80\%$ ($g$) and $>90\%$ ($riz$).[^schutt-2025]
- **Robustness to survey inhomogeneity:** Tests across 46 catalog and survey-property splits in **DECADE** (`entities/decade`, candidate) show that Stage-III cosmic shear pipelines achieve $2\text{--}3\%$ precision on $S_8$ even across inhomogeneous community DECam imaging, indicating that relaxing strict image-quality cuts could expand usable weak lensing area by $\mathcal{O}(30\%)$.[^anbajagane-2025d]

## Measurement & Model Evolution
- **2026 (DECADE NGC + SGC + DES Y3):** Joint cosmic shear analysis of 270 million galaxies across $13,000\,\mathrm{deg}^2$ constrains $S_8 = 0.805^{+0.019}_{-0.019}$ and $\Omega_{\rm m} = 0.262^{+0.023}_{-0.036}$ in $\Lambda\text{CDM}$, consistent within $1.9\sigma$ of **Planck Collaboration / CMB** (`entities/planck`, candidate) constraints, and yields consistent baryon suppression across six nonlinear models when astrophysical priors are wide.[^anbajagane-2026]
- **2026 (DES Y6 $3\times2\mathrm{pt}$):** Combining cosmic shear ($\sim 140$ million `Metadetection` galaxies, $n_{\rm eff} \approx 6.55\,\mathrm{arcmin}^{-2}$, 4 tomographic bins up to $z \lesssim 2$) with `MagLim++` galaxy clustering and galaxy–galaxy lensing over $\sim 5,000\,\mathrm{deg}^2$ yields $S_8 = 0.789 \pm 0.012$, $\Omega_{\rm m} = 0.333^{+0.023}_{-0.028}$, and $\sigma_8 = 0.751^{+0.034}_{-0.036}$ in flat $\Lambda\mathrm{CDM}$ (linear galaxy bias; $S_8 = 0.789 \pm 0.011$ with nonlinear bias), doubling $\Omega_{\rm m}\text{--}\sigma_8$ constraining power relative to **DES Year 3** (`entities/des-y3`, candidate).[^des-2026a]
- **2025 (DECADE NGC + DES Y3):** Shape measurements of 107 million galaxies across $5,412\,\mathrm{deg}^2$ calibrated with SOMPZ ($\sigma_{\langle z \rangle} \approx 0.01$) yield $S_8 = 0.791^{+0.027}_{-0.032}$ and $\Omega_{\rm m} = 0.269^{+0.034}_{-0.050}$ alone, and $S_8 = 0.791 \pm 0.023$ ($\Omega_{\rm m} = 0.277^{+0.034}_{-0.046}$) when combined at the likelihood level with **DES Year 3** (`entities/des-y3`, candidate) over $\approx 10,000\,\mathrm{deg}^2$ *(superseded by [anbajagane-2026](../sources/anbajagane-2026.md) for the full $13,000\,\mathrm{deg}^2$ DECADE + DES Y3 combination)*.[^anbajagane-2025b][^anbajagane-2025d]
- **2025 (DES Y6 PSF calibration):** `Piff` v1.2.4/v1.3.3 introduces Gaia EDR3 + VHS/VIKING IR star selection, linear color-dependent PSF interpolation, and fourth-order moment diagnostics, enabling $g$-band inclusion for photometric redshifts *(superseding DES Y3 PSF modeling)*.[^schutt-2025]
- **2024 (Joint cosmic shear + baryonic probes):** Combining **DES Year 3** (`entities/des-y3`, candidate) cosmic shear with **ACT DR5** (`entities/act-dr5`, candidate) kSZ on **BOSS CMASS** (`entities/boss-cmass`, candidate) galaxies under `BCEmu7` gives $S_8 = 0.823^{+0.019}_{-0.020}$ and reveals tension with X-ray-calibrated feedback models, while **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) tSZ mass calibration is shown to constrain $1\,h^{-1}\,\mathrm{Mpc}$ baryonic clustering suppression to $\simeq 2\%$.[^bigwood-2024][^to-2024b]
- **2023 (HSC-Y3 + SDSS $3\times2\mathrm{pt}$):** Blinded joint analysis of **Hyper Suprime-Cam Year 3 (HSC-Y3)** (`entities/hsc-y3`, candidate) cosmic shear ($\sim 7$ million sources, $z_{\rm ph} > 0.75$, $416\,\mathrm{deg}^2$, $S/N \sim 19$) with **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) DR11 clustering and lensing via **Dark Emulator** (`entities/dark-emulator`, candidate) and an uninformative $\Delta z_{\rm ph}$ prior constrains $S_8 = 0.763^{+0.040}_{-0.036}$ ($\sim 2.5\sigma$ tension with *Planck*).[^miyatake-2023]
- **2022 (DES Y3 $3\times2\mathrm{pt}$):** Over $\sim 3\times$ the area of **DES Year 1** (`entities/des-y1`, candidate), **DES Year 3** (`entities/des-y3`, candidate) doubles $\sigma_8\text{--}\Omega_{\mathrm{m}}$ statistical power and yields $S_8 = 0.776^{+0.017}_{-0.017}$ and $\Omega_{\mathrm{m}} = 0.339^{+0.032}_{-0.031}$ in $\Lambda$CDM ($w = -0.98^{+0.32}_{-0.20}$ in $w$CDM) *(superseded by [des-2026a](../sources/des-2026a.md))*.[^abbott-2022]
- **2019 (Baryonic correction model):** Updates the Schneider & Teyssier (2015) BC model using X-ray gas fractions ($\theta_{\rm ej} = 2\text{--}8$), predicting $15\text{--}25\%$ suppression in the $z=0$ matter power spectrum around $k \sim 10\,h\,\mathrm{Mpc}^{-1}$ and $10\text{--}20\%$ suppression in $C(\ell)$ beyond $\ell \sim 200\text{--}1000$.[^schneider-2019]
- **2018 (DES Y1 shape catalogues):** Validates `METACALIBRATION` ($34.8$ million galaxies, $\sigma_m = 0.013$) and `IM3SHAPE` ($21.9$ million galaxies, $\sigma_m = 0.025$) over $1500\,\mathrm{deg}^2$ *(superseded by [abbott-2022](../sources/abbott-2022.md) and [des-2026a](../sources/des-2026a.md))*.[^zuntz-2018]
- **2015 (Optimized halo model):** Calibrates an analytical halo model to Coyote Universe $N$-body and **OWLS** (`entities/owls`, candidate) hydrodynamical simulations ($\simeq 5\%$ accuracy for $k \leq 10\,\mathrm{Mpc}^{-1}$), finding that baryonic feedback alone cannot resolve the **CFHTLenS** (`entities/cfhtlens`, candidate)–*Planck* tension *(later updated to `HMCode2020` in [bigwood-2024](../sources/bigwood-2024.md) and [des-2026a](../sources/des-2026a.md))*.[^mead-2015]

## Applications
- **Cosmological parameter inference and $S_8$ tension tests:** Constraining $\Lambda$CDM ($S_8$, $\Omega_{\rm m}$, $\sigma_8$), $w$CDM ($w$), and neutrino masses ($\sum m_\nu$), both as a standalone probe and combined with galaxy clustering, galaxy–galaxy lensing, BAO, SNe Ia, clusters, and CMB observations.[^abbott-2022][^miyatake-2023][^anbajagane-2025d][^anbajagane-2026][^des-2026a]
- **Empirical constraints on AGN and baryonic feedback:** Probing small-scale matter power spectrum suppression, halo gas ejection, and group-scale baryon fractions when combined with kSZ or tSZ cluster measurements and tested against hydrodynamical simulations such as **Magneticum** (`entities/magneticum`, candidate), **IllustrisTNG** (`entities/illustristng`, candidate), and **OWLS** (`entities/owls`, candidate).[^mead-2015][^schneider-2019][^bigwood-2024][^to-2024b][^anbajagane-2026]
- **Pathfinder calibration for Stage-IV surveys:** Developing PSF, shear, and SOMPZ photo-$z$ calibration pipelines and testing inhomogeneous wide-field coverage across **Dark Energy Survey (DES)** (`entities/des`, candidate) and **DECADE** (`entities/decade`, candidate) at areas and depths directly informing **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) Year 1 and Year 10 analyses.[^to-2024b][^anbajagane-2025b][^anbajagane-2025d][^schutt-2025][^anbajagane-2026]

## Related Concepts
- **S_8 / sigma_8 Cosmological Tension** (`concepts/s8-tension`, candidate) — primary cosmological tension probed by cosmic shear relative to **Planck Collaboration / CMB** (`entities/planck`, candidate) predictions, also analyzed in [DES Y3 vs. HSC-Y3](../relationships/des-y3-vs-hsc-y3.md) and [DES Y1 Tensions With Planck](../relationships/des-y1-tensions-with-planck.md).[^abbott-2022][^miyatake-2023][^des-2026a]
- **Halo Model** (`concepts/halo-model`, candidate) — theoretical framework underlying `HMCode2020`, **Dark Emulator** (`entities/dark-emulator`, candidate)+HOD, and DMB modeling of nonlinear cosmic shear and baryonic feedback.[^mead-2015][^miyatake-2023][^bigwood-2024][^to-2024b]
- **PSF and Sensor Effects** (`concepts/psf-and-sensor-effects`, candidate) — instrumental PSF size, ellipticity, chromatic, and higher-order moment systematics that directly induce multiplicative and additive shear biases.[^zuntz-2018][^schutt-2025]
- **Weak Lensing Excess Surface Mass Density** (`concepts/weak-lensing-deltasigma`, candidate) — galaxy–galaxy lensing observable ($\Delta\Sigma(R)$) paired with cosmic shear in $3\times2\mathrm{pt}$ analyses and cluster mass calibration.[^miyatake-2023][^to-2024b]
- **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) — complementary probe combined with $3\times2\mathrm{pt}$ in DES Y6 and used via tSZ mass calibration to break cosmic shear baryonic-feedback degeneracies.[^to-2024b][^des-2026a]
- **Baryonic Feedback** (`concepts/baryonic-feedback`, candidate) — dominant theoretical systematic on small angular scales in cosmic shear.[^mead-2015][^schneider-2019][^bigwood-2024][^to-2024b][^anbajagane-2026]
- **Photometric Redshift Calibration** (`concepts/photometric-redshift-calibration`, candidate) — SOMPZ, `Balrog`, clustering-redshift, and self-calibration methods governing tomographic source redshift accuracy.[^abbott-2022][^miyatake-2023][^anbajagane-2025b][^des-2026a]

## Source History
- [anbajagane-2026](../sources/anbajagane-2026.md) — Combined DECADE (NGC + SGC) and DES Y3 cosmic shear across 270 million galaxies ($13,000\,\mathrm{deg}^2$), constraining $S_8 = 0.805^{+0.019}_{-0.019}$ and benchmarking six baryonic-suppression models.[^anbajagane-2026]
- [des-2026a](../sources/des-2026a.md) — Presented the DES Y6 $3\times2\mathrm{pt}$ analysis using $\sim 140$ million `Metadetection` cosmic shear galaxies, tightening $S_8 = 0.789 \pm 0.012$ and combining all four DES cosmological probes.[^des-2026a]
- [anbajagane-2025d](../sources/anbajagane-2025d.md) — Derived DECADE NGC cosmic shear constraints from 107 million galaxies ($5,412\,\mathrm{deg}^2$) and its joint $\approx 10,000\,\mathrm{deg}^2$ combination with DES Y3, validating robustness to survey inhomogeneity.[^anbajagane-2025d]
- [anbajagane-2025b](../sources/anbajagane-2025b.md) — Calibrated the four-bin tomographic $n(z)$ distributions for DECADE cosmic shear using SOMPZ, `Balrog`, and clustering redshifts to $\sigma_{\langle z \rangle} \approx 0.01$.[^anbajagane-2025b]
- [schutt-2025](../sources/schutt-2025.md) — Upgraded DES Y6 `Piff` PSF modeling with Gaia/IR star selection, linear color interpolation, and fourth-order moment diagnostics to suppress chromatic shear biases.[^schutt-2025]
- [bigwood-2024](../sources/bigwood-2024.md) — Combined DES Y3 cosmic shear with ACT DR5 kSZ measurements using `BCEmu7`, finding $S_8 = 0.823^{+0.019}_{-0.020}$ and tighter constraints on small-scale baryonic power suppression.[^bigwood-2024]
- [to-2024b](../sources/to-2024b.md) — Showed that weak-lensing-calibrated tSZ cluster mass scaling relations constrain $1\,h^{-1}\,\mathrm{Mpc}$ baryonic clustering modulation to $\simeq 2\%$ and limit $S_8$ bias in DES Y3 and LSST-Y1.[^to-2024b]
- [miyatake-2023](../sources/miyatake-2023.md) — Performed a blinded HSC-Y3 + SDSS $3\times2\mathrm{pt}$ analysis with `Dark Emulator` and self-calibrated photo-$z$ bias, finding $S_8 = 0.763^{+0.040}_{-0.036}$.[^miyatake-2023]
- [abbott-2022](../sources/abbott-2022.md) — Presented the DES Y3 $3\times2\mathrm{pt}$ cosmological constraints ($S_8 = 0.776^{+0.017}_{-0.017}$) using `MagLim` lenses and upgraded shear, PSF, and redshift calibrations.[^abbott-2022]
- [schneider-2019](../sources/schneider-2019.md) — Updated the baryonic correction model against X-ray gas fractions to quantify $10\text{--}25\%$ baryonic suppression in $P(k)$, $C(\ell)$, and $\xi_\pm(\theta)$.[^schneider-2019]
- [zuntz-2018](../sources/zuntz-2018.md) — Constructed and validated the DES Y1 `METACALIBRATION` ($34.8$ million galaxies) and `IM3SHAPE` ($21.9$ million galaxies) weak lensing shape catalogues over $1500\,\mathrm{deg}^2$.[^zuntz-2018]
- [mead-2015](../sources/mead-2015.md) — Introduced an optimized halo model calibrated to Coyote Universe and OWLS simulations for non-linear matter power spectra, baryonic feedback, $C(\ell)$, and $\xi_\pm(\theta)$.[^mead-2015]

[^abbott-2022]: Dark Energy Survey Year 3 results: Cosmological constraints from galaxy clustering and weak lensing. Abbott, T. M. C. 2022.
[^anbajagane-2025b]: The DECADE cosmic shear project II: photometric redshift calibration of the source galaxy sample. Anbajagane, D. 2025.
[^anbajagane-2025d]: The DECADE cosmic shear project IV: cosmological constraints from 107 million galaxies across 5,400 deg 2 of the sky. Anbajagane, D. 2025.
[^anbajagane-2026]: Dark Energy Camera All Data Everywhere cosmic shear project. V. Constraints on cosmology and astrophysics from 270 million galaxies across $13,000\ \mathrm{deg}^2$ of the sky. Anbajagane, D. 2026.
[^bigwood-2024]: Weak lensing combined with the kinetic Sunyaev-Zel'dovich effect: a study of baryonic feedback. Bigwood, L. 2024.
[^des-2026a]: Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing. DES Collaboration. 2026.
[^mead-2015]: An accurate halo model for fitting non-linear cosmological power spectra and baryonic feedback models. Mead, A. J. 2015.
[^miyatake-2023]: Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the emulator based halo model. Miyatake, Hironao. 2023.
[^schneider-2019]: Quantifying baryon effects on the matter power spectrum and the weak lensing shear correlation. Schneider, Aurel. 2019.
[^schutt-2025]: Dark Energy Survey Year 6 Results: Point-Spread Function Modeling. Schutt, T. 2025.
[^to-2024b]: Deciphering baryonic feedback with galaxy clusters. To, Chun-Hao. 2024.
[^zuntz-2018]: Dark Energy Survey Year 1 results: weak lensing shape catalogues. Zuntz, J. 2018.
