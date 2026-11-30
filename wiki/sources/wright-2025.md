---
type: Source
title: "KiDS-Legacy: Cosmological constraints from cosmic shear with the complete Kilo-Degree Survey"
description: "Cosmic shear cosmology from the completed 1347 deg^2 KiDS-Legacy (DR5) survey across six tomographic bins (z_B <= 2.0), yielding S_8 = 0.815^{+0.016}_{-0.021} in 0.76 sigma agreement with Planck."
tags: ["weak-lensing", "cosmic-shear", "s8-tension"]
aliases: ["2025A&A...703A.158W", "2503.19441"]
bibcode: "2025A&A...703A.158W"
arxiv: "2503.19441"
doi: "10.48550/arXiv.2503.19441"
year: 2025
first_author: "Wright, Angus H."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:15:44Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025A&A...703A.158W"
sources:
  - id: "raw"
    resource: "../../raw/2025A&A...703A.158W"
    title: "KiDS-Legacy: Cosmological constraints from cosmic shear with the complete Kilo-Degree Survey"
    author: "human:wright"
    last_modified: "2025-01-01T00:00:00Z"
---

# Wright (2025): KiDS-Legacy: Cosmological constraints from cosmic shear with the complete Kilo-Degree Survey

## Summary
This paper presents the final ("KiDS-Legacy") cosmic shear cosmological analysis of the completed [Kilo-Degree Survey (KiDS)](../entities/kids.md) based on KiDS Data Release 5, combining $1347\text{ deg}^2$ of nine-band optical and near-infrared (NIR) imaging with $23\text{ deg}^2$ of KiDS-like calibration observations of deep spectroscopic surveys.[^raw] Using an expanded spectroscopic calibration compilation (**KiDZ**, containing $2.4$–$5.0$ times the spectra of KiDS-1000), an updated `gold-weight` redshift calibration methodology, and multi-band image simulations for shape calibration, the authors extend the lensed source sample out to photometric redshift $0.1 < z_{\rm B} \leq 2.0$ across six tomographic bins.[^raw]

The fiducial cosmological analysis models two-point shear statistics using COSEBIs $E$-modes over conservative angular scales $\theta \in [2.0, 300.0]\text{ arcmin}$, powered by [CAMB](../entities/camb.md) and **HMCode2020** (`entities/hmcode2020`, candidate) within the [CosmoSIS](../entities/cosmosis.md) pipeline, alongside a new physically motivated [Intrinsic Alignments](../concepts/intrinsic-alignments.md) model depending jointly on halo mass and spectral type distributions and marginalisation over [Baryonic Feedback](../concepts/baryonic-feedback.md).[^raw] The resulting fiducial constraint $S_8 = 0.815^{+0.016}_{-0.021}$ agrees with [Planck Collaboration](../entities/planck.md) Legacy CMB results ($0.76\sigma$ Hellinger distance in $S_8$, and $0.73\sigma$ in the optimal projection $\Sigma_8$ with $\alpha = 0.58$), representing a $\sim 32\%$ improvement in optimal constraining power over previous KiDS analyses.[^raw] The upward shift in $S_8$ relative to earlier KiDS releases is attributed primarily to improved redshift distribution estimation and calibration, expanded survey area, and improved image reduction.[^raw]

## Key Claims & Measurements
- **Survey footprint and depth:** Completed KiDS DR5 covers $1347\text{ deg}^2$ of nine-band optical + NIR imaging (paired with VIKING), plus $23\text{ deg}^2$ of deep spectroscopic calibration fields (**KiDZ**, $2.4$–$5.0\times$ more spectra than KiDS-1000).[^raw]
- **Tomographic redshift range:** Six tomographic bins spanning $0.1 < z_{\rm B} \leq 2.0$, with source redshift distribution calibration precision up to $6\times$ higher than previously possible.[^raw]
- **Fiducial $S_8$ constraint (COSEBIs):** $S_8 \equiv \sigma_8 \sqrt{\Omega_{\rm m}/0.3} = 0.815^{+0.016}_{-0.021}$ over $\theta \in [2.0, 300.0]\text{ arcmin}$, a $\sim 15\%$ improvement in constraining power over previous KiDS analyses.[^raw]
- **Optimal $\Sigma_8$ constraint:** $\Sigma_8 \equiv \sigma_8 (\Omega_{\rm m}/0.3)^\alpha = 0.821^{+0.014}_{-0.016}$ with $\alpha = 0.58$ optimised for the higher-redshift degeneracy direction, yielding a $\sim 32\%$ improvement in optimal constraining power over previous KiDS analyses.[^raw]
- **Agreement with Planck Legacy:** Consistent with Planck ($S_8 = 0.834^{+0.016}_{-0.016}$) at a Hellinger distance of $0.76\sigma$ in $S_8$ and $0.73\sigma$ in $\Sigma_8$.[^raw]
- **Baryonic feedback constraint:** Unconstrained in the fiducial run (with MAP at the lower prior boundary $\log_{10}(T_{\rm AGN}/\mathrm{K}) = 7.3$); under an informative Planck cosmology prior, KiDS-Legacy places a one-sided upper limit $\log_{10}(T_{\rm AGN}/\mathrm{K}) \leq 7.71$ ($68\%$ confidence) and $\leq 8.01$ ($95\%$ confidence).[^raw]
- **Matter power spectrum sensitivity:** Cosmic shear probes Fourier scales $0.1\,h\,\mathrm{Mpc}^{-1} \lesssim k \lesssim 1\,h\,\mathrm{Mpc}^{-1}$; differences between CAMB + HMCode2020 and **BACCO** / **EuclidEmulator2** lie within the $0.1\sigma$ credible interval of the posterior $P(k)$.[^raw]

## Key Equations & Formalism
- **Limber-approximated shear power spectrum:**
  $$C^{(ij)}_{\rm GG}(\ell) = \int^{\chi_{\rm hor}}_0 \mathrm{d}\chi\; \frac{W^{(i)}_{\rm G}(\chi)\; W^{(j)}_{\rm G}(\chi)}{f^2_K(\chi)}\; P_{\rm m, nl}\left(\frac{\ell+1/2}{f_K(\chi)}, z(\chi)\right)$$
  where $C^{(ij)}_{\rm GG}(\ell)$ is the gravitational shear cross-power spectrum between tomographic bins $i$ and $j$, $\chi$ is comoving distance up to the horizon $\chi_{\rm hor}$, $f_K(\chi)$ is the comoving angular diameter distance, and $P_{\rm m, nl}$ is the non-linear matter power spectrum.[^raw]
- **Weak lensing efficiency kernel:**
  $$W^{(i)}_{\rm G}(\chi) = \frac{3 H_0^2 \Omega_{\rm m}}{2\, c^2} \frac{f_K(\chi)}{a(\chi)} \int_{\chi}^{\chi_{\rm hor}} \mathrm{d}\chi'\; n^{(i)}_{\rm S}(\chi')\; \frac{f_K(\chi' - \chi)}{f_K(\chi')}$$
  where $H_0$ is the Hubble constant, $\Omega_{\rm m}$ is the matter density parameter today, $c$ is the speed of light, $a(\chi)$ is the scale factor, and $n^{(i)}_{\rm S}(\chi)$ is the source comoving distance distribution satisfying $n(z)\,\mathrm{d}z = n_{\rm S}(\chi)\,\mathrm{d}\chi$.[^raw]
- **Structure growth parameterisations:**
  $$S_8 \equiv \sigma_8 \sqrt{\frac{\Omega_{\rm m}}{0.3}}, \qquad \Sigma_8 \equiv \sigma_8 \left(\frac{\Omega_{\rm m}}{0.3}\right)^{\alpha}$$
  where $\sigma_8$ is the linear matter fluctuation amplitude on $8\,h^{-1}\mathrm{Mpc}$ scales and $\alpha = 0.58$ matches the $\sigma_8$–$\Omega_{\rm m}$ degeneracy direction of KiDS-Legacy.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Lensing amplitude parameter $\sigma_8\sqrt{\Omega_{\rm m}/0.3}$ | dimensionless |
| $\Sigma_8$ | Optimised lensing amplitude $\sigma_8(\Omega_{\rm m}/0.3)^\alpha$ | dimensionless ($\alpha = 0.58$) |
| $\sigma_8$ | RMS linear matter fluctuation in $8\,h^{-1}\mathrm{Mpc}$ spheres | dimensionless |
| $\Omega_{\rm m}$ | Total matter density parameter today | dimensionless |
| $z_{\rm B}$ | Bayesian photometric redshift | dimensionless |
| $C^{(ij)}_{\rm GG}(\ell)$ | Gravitational shear angular cross-power spectrum | dimensionless |
| $W^{(i)}_{\rm G}(\chi)$ | Weak lensing kernel for source bin $i$ | $\mathrm{Mpc}^{-1}$ |
| $\chi$ | Comoving radial distance | $\mathrm{Mpc}$ |
| $f_K(\chi)$ | Comoving angular diameter distance | $\mathrm{Mpc}$ |
| $P_{\rm m, nl}(k, z)$ | Non-linear matter power spectrum | $(h^{-1}\mathrm{Mpc})^3$ |
| $T_{\rm AGN}$ | AGN feedback heating temperature parameter (HMCode2020) | $\mathrm{K}$ (prior $\log_{10} T_{\rm AGN} \geq 7.3$) |
| $\theta$ | Angular separation on the sky | $\mathrm{arcmin}$ |

## Data, Mocks & Tools Used
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — DR5 optical imaging ($1347\text{ deg}^2$) and $23\text{ deg}^2$ spectroscopic calibration fields.[^raw]
- [VIKING](../entities/viking.md) — Near-infrared partner survey providing nine-band optical+NIR photometry.[^raw]
- **KiDZ** (`entities/kidz`, candidate) — Expanded spectroscopic calibration compilation ($2.4$–$5.0\times$ KiDS-1000 spectra).[^raw]
- [CosmoSIS](../entities/cosmosis.md) — Modular cosmological inference and sampling pipeline.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann solver for the linear matter power spectrum.[^raw]
- **HMCode2020** (`entities/hmcode2020`, candidate) — Augmented halo-model non-linear matter power spectrum and baryonic feedback model.[^raw]
- **CosmoPower** (`entities/cosmopower`, candidate) — Neural-network emulator for non-linear power spectra inside CosmoSIS.[^raw]
- [FLAMINGO](../entities/flamingo.md) — Hydrodynamical simulation suite used as a reference for baryonic feedback suppression.[^raw]
- **BACCO** (`entities/bacco`, candidate) and **EuclidEmulator2** (`entities/euclidemulator2`, candidate) — Matter power spectrum emulators used to benchmark systematic modelling uncertainty.[^raw]

## Entities Mentioned
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Primary survey analysed in its completed DR5 ("KiDS-Legacy") release.
- [Planck Collaboration](../entities/planck.md) — CMB Legacy reference dataset compared against KiDS-Legacy ($0.76\sigma$ in $S_8$).
- [Dark Energy Survey (DES)](../entities/des.md) — Stage-III cosmic shear survey referenced for $S_8$ comparisons and `HMCode2020` validation.
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Stage-III cosmic shear survey referenced for $S_8$ comparisons.
- [CFHTLenS](../entities/cfhtlens.md) — Earlier weak lensing survey referenced for historical $S_8$ context.
- [Euclid Mission](../entities/euclid.md) — Stage-IV weak lensing survey referenced for upcoming constraints.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Stage-IV weak lensing survey referenced for upcoming constraints.
- [Roman Space Telescope](../entities/roman.md) — Stage-IV weak lensing mission referenced for upcoming constraints.
- [CAMB](../entities/camb.md) — Linear matter power spectrum solver.
- [CosmoSIS](../entities/cosmosis.md) — Cosmological parameter estimation pipeline.
- [FLAMINGO](../entities/flamingo.md) — Hydrodynamical simulations for baryonic feedback comparison.

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary two-point weak gravitational lensing observable (COSEBIs, band powers, correlation functions).
- [S8 Tension](../concepts/s8-tension.md) — Comparison between low-redshift LSS growth and Planck CMB predictions, finding $0.76\sigma$ agreement.
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — New physically motivated model depending jointly on halo mass and spectral type distributions.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Marginalised via $\log_{10}(T_{\rm AGN}/\mathrm{K})$ in HMCode2020, with upper limits derived under a Planck prior.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Six tomographic bins ($0.1 < z_{\rm B} \leq 2.0$) calibrated with `gold-weight` and KiDZ.
- [Halo Model](../concepts/halo-model.md) — Augmented halo model (HMCode2020) for non-linear matter power spectra.
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF leakage and shear calibration systematics assessed via multi-band image simulations.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Analytical covariance modelling and validation.
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Early-Universe / expansion-history probe supporting $\Lambda$CDM.

## Limitations & Caveats
- The marginal posterior on the baryonic feedback parameter $\log_{10}(T_{\rm AGN}/\mathrm{K})$ is unconstrained in the fiducial analysis without an informative external prior, with the MAP value lying at the lower prior boundary ($\log_{10}(T_{\rm AGN}/\mathrm{K}) = 7.3$).[^raw]
- The prior range for $h^2\Omega_{\mathrm{m}}$ extends slightly beyond the parameter range on which HMCode2020 was originally fitted to simulations, though the authors note the analysis remains unaffected.[^raw]
- Non-linear $P(k)$ modelling differences between CAMB + HMCode2020 and emulators (BACCO, EuclidEmulator2) are within $0.1\sigma$ of KiDS-Legacy's current constraining power, but will become significant for stage-IV surveys.[^raw]

## Key Figures
- `Om_S8_comparisons.pdf` — Comparison of $\Omega_{\rm m}$ and $S_8$ constraints across analyses.[^raw]
- `Om_S8_nautilus_B_summary_massdep.pdf` — Summary of $\Omega_{\rm m}$ and $S_8$ constraints for the mass-dependent intrinsic alignment model.[^raw]
- `Om_S8_nautilus_B_summary_massdep_scalecut.pdf` — Summary of $\Omega_{\rm m}$ and $S_8$ constraints with scale cuts.[^raw]
- `TAGN_nautilus_B_summary_massdep_scalecut.pdf` — Constraints on the baryonic feedback parameter $\log_{10}(T_{\rm AGN}/\mathrm{K})$.[^raw]
- `TPD1_nautilus_B_massdep_iteration_1_cosebis.pdf` — COSEBIs two-point data vector and model fit.[^raw]
- `TPD1_nautilus_B_massdep_iteration_1_bandpowers.pdf` — Band powers two-point data vector and model fit.[^raw]
- `TPD1_nautilus_B_massdep_iteration_1_xipm.pdf` — Real-space correlation functions $\xi_\pm$ data vector and model fit.[^raw]
- `bmodes_2.00-300.00__massdep_v2_R.pdf` — $B$-mode null test over $\theta \in [2.00, 300.00]\text{ arcmin}$.[^raw]
- `cosebis_blindB_ia_amplitude_posteriors.png` — Intrinsic alignment amplitude posteriors from COSEBIs.[^raw]
- `2D_cterm_e1.png` — Two-dimensional additive shear bias ($c$-term) in $e_1$.[^raw]
- `2D_cterm_e2.png` — Two-dimensional additive shear bias ($c$-term) in $e_2$.[^raw]

[^raw]: Wright, Angus H. (2025). "KiDS-Legacy: Cosmological constraints from cosmic shear with the complete Kilo-Degree Survey." 2025A&A...703A.158W.
