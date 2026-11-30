---
type: Relationship
title: "Photometric Redshift Uncertainties Bias Cosmic Shear"
description: "Errors and uncalibrated uncertainties in photometric redshift distributions distort the tomographic lensing kernel and directly bias cosmic shear cosmological constraints."
tags: ["relationship", "biases"]
relation: "biases"
between: ["concepts/photometric-redshifts", "concepts/cosmic-shear"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:32:21Z }
sources:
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
  - id: "sanchez-cid-2026"
    resource: "../sources/sanchez-cid-2026.md"
    title: "Dark Energy Survey Year 6 results: Weak lensing and galaxy clustering cosmological analysis framework"
    author: "human:sanchez-cid-d"
    last_modified: 2026-01-01T00:00:00Z
  - id: "yin-2025"
    resource: "../sources/yin-2025.md"
    title: "Dark Energy Survey Year 6 Results: Redshift Calibration of the Weak Lensing Source Galaxies"
    author: "human:yin-b"
    last_modified: 2025-01-01T00:00:00Z
---

# Photometric Redshift Uncertainties Bias Cosmic Shear

## Summary

[Photometric Redshifts](../concepts/photometric-redshifts.md) provide the tomographic redshift distributions $n(z)$ required to interpret [Cosmic Shear](../concepts/cosmic-shear.md) two-point correlation measurements $\xi_{\pm}(\vartheta)$ and infer cosmological parameters such as $S_8$ [des-2026b, sanchez-cid-2026, yin-2025, miyatake-2023][^des-2026b][^sanchez-cid-2026][^yin-2025][^miyatake-2023]. Because wide-field weak-lensing imaging surveys rely on broad-band photometry rather than spectroscopy for their source catalogs, residual biases in the mean bin redshifts ($\Delta z_{\rm ph}$) or mischaracterized $n(z)$ shapes distort the predicted lensing signal and propagate into biased cosmological inference unless explicitly calibrated and marginalized [yin-2025, sanchez-cid-2026, miyatake-2023][^yin-2025][^sanchez-cid-2026][^miyatake-2023].

Modern weak-lensing analyses therefore treat photometric redshift calibration in parallel with shear calibration and [Intrinsic Alignments](../concepts/intrinsic-alignments.md) inside the cosmological likelihood [des-2026b, sanchez-cid-2026][^des-2026b][^sanchez-cid-2026]. In [DES Year 6](../entities/des-y6.md), a multi-stage SOMPZ, clustering-redshift, image-simulation blending, and mode-projection pipeline constrains source bin uncertainties to $\sigma_{\langle z \rangle} \sim 0.008\text{--}0.024$ for a $1.8\%\text{--}2.5\%$ measurement of $S_8$ [yin-2025, des-2026b][^yin-2025][^des-2026b], whereas the [HSC-Y3](../entities/hsc-y3.md) plus [SDSS](../entities/sdss.md) $3\times 2$pt analysis adopts an uninformative residual bias prior $\Pi(\Delta z_{\rm ph}) = \mathcal{U}(-1, 1)$ to self-calibrate high-redshift photo-$z$ offsets directly from the data [miyatake-2023][^miyatake-2023].

## Key Differences

Rather than comparing two competing methods, this relationship captures a directional systematic bias: inaccuracies in [Photometric Redshifts](../concepts/photometric-redshifts.md) shift the predicted amplitude and redshift scaling of [Cosmic Shear](../concepts/cosmic-shear.md) [yin-2025, sanchez-cid-2026, miyatake-2023][^yin-2025][^sanchez-cid-2026][^miyatake-2023]. Three main mechanisms govern how photo-$z$ errors impact cosmic shear analyses:

- **Calibration sample incompleteness and narrow-band bias:** The lack of faint, representative spectroscopic redshifts and potential systematic biases in narrow-band calibration catalogs (such as `PAUS` and `COSMOS2020`) limit direct color-redshift mapping at faint magnitudes [yin-2025][^yin-2025].
- **Shear-dependent blending and color-redshift degeneracies:** Broad-band photometric degeneracies and galaxy blending couple the effective source redshift distribution $n(z)$ to multiplicative shear bias $\mathbf{m}$, requiring joint modeling in realistic image simulations [yin-2025, sanchez-cid-2026][^yin-2025][^sanchez-cid-2026].
- **Residual mean-redshift shifts at high $z$:** At $z_{\rm ph} > 0.75$, uncalibrated residual photo-$z$ biases $\Delta z_{\rm ph}$ alter the inferred lensing efficiency and can drive apparent shifts in $S_8$ relative to primary CMB constraints [miyatake-2023][^miyatake-2023].

## Evidence

- **DES Y6 tomographic redshift precision and cosmic shear modeling:** Across $139,662,173$ source galaxies over $4031\,\mathrm{deg}^2$, [DES Year 6](../entities/des-y6.md) measures real-space cosmic shear across $\theta \in [2.5', 250']$ ($S/N = 83$ total; $S/N = 40\text{--}43$ after scale cuts) in four tomographic bins with calibrated mean redshifts $\langle z \rangle = [0.414, 0.538, 0.846, 1.157]$ and uncertainties $\sigma_{\langle z \rangle} = [0.012, 0.008, 0.009, 0.024]$ [des-2026b, yin-2025][^des-2026b][^yin-2025]. Modeling photo-$z$ uncertainties alongside shear calibration and [Intrinsic Alignments](../concepts/intrinsic-alignments.md) yields $S_8 = 0.798^{+0.014}_{-0.015}$ (NLA) and $S_8 = 0.783^{+0.019}_{-0.015}$ (TATT), consistent with [Planck](../entities/planck.md) 2018 + [ACT](../entities/act.md) DR6 + [SPT-3G](../entities/spt-3g.md) DR1 and [DESI](../entities/desi.md) RSD constraints [des-2026b][^des-2026b].
- **Mode projection and $m$–$u_s$ correlation validation:** In [DES Year 6](../entities/des-y6.md), $10^8$ initial SOMPZ $n(z)$ realizations are importance-sampled with eBOSS clustering redshifts ($10^4$ realizations), corrected for shear-dependent blending via multi-band image simulations ($8 \times 10^4$ joint posterior realizations), and compressed into $M = 7$ cosmology-sensitive mode-projection components $u_s$ correlated with multiplicative shear bias $\mathbf{m}$ [yin-2025][^yin-2025]. Pipeline validation confirms that incorporating correlations between $m$ and $u_s$ has negligible impact on the final cosmological parameter constraints [sanchez-cid-2026][^sanchez-cid-2026].
- **HSC-Y3 self-calibration of high-$z$ photo-$z$ bias:** Combining [HSC-Y3](../entities/hsc-y3.md) cosmic shear ($S/N \sim 19$ over $8' \le \vartheta \le 50'$ for $\xi_+$ and $30' \le \vartheta \le 150'$ for $\xi_-$) with [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) ($\Delta\Sigma(R)$, $S/N \sim 24$) and [SDSS](../entities/sdss.md) DR11 clustering ($0.15 < z < 0.7$) under an uninformative prior $\Pi(\Delta z_{\rm ph}) = \mathcal{U}(-1, 1)$ yields $S_8 = 0.763^{+0.040}_{-0.036}$ ($\sim 2.5\sigma$ tension with [Planck](../entities/planck.md)) and hints at a non-zero residual $\Delta z_{\rm ph}$, indicating that the true mean redshift of $z_{\rm ph} > 0.75$ sources is higher than the original photo-$z$ estimates [miyatake-2023][^miyatake-2023].

## Tradeoffs / Physical Mechanism

Weak-lensing observables depend on the source redshift distribution through the geometric lensing efficiency along the line of sight, so an error in the mean or shape of $n(z)$ acts as a multiplicative shift in the predicted [Cosmic Shear](../concepts/cosmic-shear.md) amplitude that is partially degenerate with $\sigma_8$ and $\Omega_{\rm m}$ (and thus $S_8$) [yin-2025, sanchez-cid-2026, miyatake-2023][^yin-2025][^sanchez-cid-2026][^miyatake-2023]. Two complementary calibration strategies illustrate the fundamental tradeoff between tight external priors and data-driven self-calibration:

1. **Multi-probe external calibration and mode compression:** Combining deep-field $ugriz + JHK_s$ photometry, [Balrog](../entities/balrog.md) synthetic injections, `Metadetection`, `SOMF` faint-galaxy SOMPZ mapping to $i < 24.7$ in `COSMOS2020`, eBOSS clustering redshifts, and image-simulation blending corrections breaks color-redshift degeneracies and enables compact marginalization over $M = 7$ cosmology-sensitive $n(z)$ modes, cross-checked against small-scale shear ratios [yin-2025][^yin-2025]. This approach preserves high statistical precision but requires careful accounting for calibration-sample incompleteness and narrow-band photo-$z$ systematics [yin-2025][^yin-2025].
2. **Joint $3\times 2$pt self-calibration:** Leaving $\Delta z_{\rm ph}$ free under a broad uninformative prior $\mathcal{U}(-1, 1)$ and breaking the degeneracy using the relative amplitudes of $\Delta\Sigma(R)$ across multiple spectroscopic lens redshift bins ($0.15 < z < 0.7$) alongside $\xi_{\pm}(\vartheta)$ guards against unknown high-redshift photo-$z$ biases at the cost of increased parameter marginalization uncertainty [miyatake-2023][^miyatake-2023].

## Related

- [Photometric Redshifts](../concepts/photometric-redshifts.md) — source redshift estimation and calibration methods (`SOMPZ`, clustering redshifts, blending corrections, and mode projection)
- [Cosmic Shear](../concepts/cosmic-shear.md) — weak-lensing two-point correlation probe whose cosmological amplitude is biased by $n(z)$ errors
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — astrophysical weak-lensing systematic modeled jointly with photo-$z$ uncertainties in cosmic shear analyses
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — cross-correlation with spectroscopic lenses used to self-calibrate residual source photo-$z$ bias $\Delta z_{\rm ph}$
- [S8 Tension](../concepts/s8-tension.md) — late-time amplitude constraints sensitive to residual photo-$z$ biases

## Source History

- [des-2026b](../sources/des-2026b.md) — jointly models photometric redshift calibration, shear calibration, and intrinsic alignments in DES Y6 cosmic shear to constrain $S_8$ to $1.8\%\text{--}2.5\%$ precision
- [sanchez-cid-2026](../sources/sanchez-cid-2026.md) — validates the DES Y6 cosmic shear and $3\times 2$pt systematic pipeline and shows negligible cosmological impact from $m$–$u_s$ correlations
- [yin-2025](../sources/yin-2025.md) — calibrates the four DES Y6 tomographic source $n(z)$ bins via SOMPZ, eBOSS clustering redshifts, blending simulations, and $M = 7$ cosmology-sensitive modes
- [miyatake-2023](../sources/miyatake-2023.md) — self-calibrates residual HSC-Y3 photo-$z$ bias $\Delta z_{\rm ph}$ with an uninformative flat prior in a $3\times 2$pt analysis with SDSS DR11 lenses

[^des-2026b]: Dark Energy Survey Year 6 Results: Cosmological Constraints from Cosmic Shear. human:des-collaboration. 2026.
[^miyatake-2023]: Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the emulator based halo model. human:miyatake-hironao. 2023.
[^sanchez-cid-2026]: Dark Energy Survey Year 6 results: Weak lensing and galaxy clustering cosmological analysis framework. human:sanchez-cid-d. 2026.
[^yin-2025]: Dark Energy Survey Year 6 Results: Redshift Calibration of the Weak Lensing Source Galaxies. human:yin-b. 2025.
