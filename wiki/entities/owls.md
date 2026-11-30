---
type: Entity
title: "OverWhelmingly Large Simulations (OWLS)"
description: "A suite of cosmological hydrodynamical simulations with varied sub-grid baryon physics recipes used to quantify baryonic feedback effects on the non-linear matter power spectrum and weak gravitational lensing."
tags: ["simulation", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:33:45Z }
sources:
  - id: "bigwood-2024"
    resource: "../sources/bigwood-2024.md"
    title: "Weak lensing combined with the kinetic Sunyaev-Zel'dovich effect: a study of baryonic feedback"
    author: "human:bigwood-l"
    last_modified: 2024-01-01T00:00:00Z
  - id: "mead-2015"
    resource: "../sources/mead-2015.md"
    title: "An accurate halo model for fitting non-linear cosmological power spectra and baryonic feedback models"
    author: "human:mead-a-j"
    last_modified: 2015-01-01T00:00:00Z
  - id: "schneider-2019"
    resource: "../sources/schneider-2019.md"
    title: "Quantifying baryon effects on the matter power spectrum and the weak lensing shear correlation"
    author: "human:schneider-aurel"
    last_modified: 2019-01-01T00:00:00Z
  - id: "semboloni-2011"
    resource: "../sources/semboloni-2011.md"
    title: "Quantifying the effect of baryon physics on weak lensing tomography"
    author: "human:semboloni-elisabetta"
    last_modified: 2011-01-01T00:00:00Z
---

# OverWhelmingly Large Simulations (OWLS)

## Overview

The OverWhelmingly Large Simulations (OWLS) are a suite of cosmological hydrodynamical simulations paired with a matched dark-matter-only (`DMONLY`) run to isolate how baryonic processes—radiative cooling, star formation, supernova winds, and active galactic nuclei (AGN) feedback—modify the matter power spectrum.[^semboloni-2011] Across its sub-grid variations (including `REF`, `DBLIMFV1618`, and `AGN`), the `AGN` run best reproduces observed X-ray and optical properties of galaxy groups while producing the strongest large-scale power suppression.[^semboloni-2011]

Within the cosmology and weak-lensing literature, tabulated matter power spectra from OWLS serve as a primary benchmark for testing and calibrating analytical baryonic feedback mitigation frameworks, such as extended multi-component halo models and halo-structure parameterizations.[^semboloni-2011][^mead-2015]

## Key Facts

- **Subtype:** simulation[^semboloni-2011]
- **Domain:** cosmology, baryonic feedback, and weak gravitational lensing[^semboloni-2011][^mead-2015]
- **Key Specifications:** Hydrodynamical simulation suite containing a matched gravity-only `DMONLY` run and varied baryonic physics models (`REF`, `DBLIMFV1618`, and `AGN`), with power spectra tabulated up to $k < 10\,h\,\mathrm{Mpc}^{-1}$ (and fitted over $k \leq 10\,\mathrm{Mpc}^{-1}$, $z \leq 1$).[^semboloni-2011][^mead-2015] In the `AGN` model, early AGN gas ejection ($2 \lesssim z \lesssim 4$) suppresses cooling and lowers total matter power by $\sim 10\%$ relative to `DMONLY` on scales of $0.1\text{--}10\,h^{-1}\,\mathrm{Mpc}$ at $z = 0$.[^semboloni-2011]

## Relevance

OWLS demonstrated that ignoring baryonic feedback in cosmic shear tomography introduces severe cosmological parameter biases: interpreting the OWLS `AGN` shear signal with a dark-matter-only power spectrum biases the dark energy equation of state $w_0$ by $\sim 40\%$, far exceeding the $\sim 1\%$ to few-percent statistical precision targeted by Euclid-like missions, while discarding angular scales below $\sim 40$ arcminutes inflates statistical uncertainties by a factor of three.[^semboloni-2011] To avoid this loss of statistical power, OWLS power spectra were used to validate an extended halo model with separate dark matter, gas, and stellar components calibrated on $z = 0$ group/cluster gas fractions and stellar masses, reducing the $w_0$ bias to the level of Euclid-like statistical errors.[^semboloni-2011]

Subsequently, OWLS feedback recipes provided the calibration target for an optimized **Halo Model** (`concepts/halo-model`, candidate) that fits all investigated OWLS baryonic feedback models to $5\%$ accuracy for $z \leq 1$ and $k \leq 10\,\mathrm{Mpc}^{-1}$ using two redshift-independent halo-structure parameters ($A$ and $\eta_0$).[^mead-2015] Applying those OWLS-calibrated models to a **CFHTLenS** (`entities/cfhtlens`, candidate)-like survey ($z_\mathrm{s} = 0.7$) showed that baryonic feedback modifies $\xi_+$ by $> 1\%$ only for $\theta < 0.1^\circ$ and $\xi_-$ for $\theta < 1^\circ$, and cannot by itself resolve the tension between CFHTLenS and **Planck** (`entities/planck`, candidate).[^mead-2015] More broadly, discrepancies across hydrodynamical simulation sub-grid AGN feedback prescriptions motivated particle-displacement `baryonification` models (`BC` / `BCEmu`) and comparative multi-model weak-lensing plus kinetic Sunyaev-Zel'dovich analyses.[^schneider-2019][^bigwood-2024]

## Related

- **Halo Model** (`concepts/halo-model`, candidate) — extended with separate baryon/DM profiles or halo-structure parameters ($A$, $\eta_0$) to reproduce OWLS matter power spectra[^semboloni-2011][^mead-2015]
- **Coyote Universe** (`entities/coyote-universe`, candidate) — $N$-body emulator used alongside OWLS to calibrate the dark-matter-only baseline of the optimized halo model[^mead-2015]
- **Euclid** (`entities/euclid`, candidate) — Stage-IV space survey whose $w_0$ sensitivity motivated the OWLS weak-lensing tomography bias forecast[^semboloni-2011]
- **CFHTLenS** (`entities/cfhtlens`, candidate) — weak-lensing survey evaluated with OWLS-fitted halo-model feedback predictions[^mead-2015]
- **Planck** (`entities/planck`, candidate) — CMB dataset compared against CFHTLenS under OWLS-calibrated baryonic feedback[^mead-2015]
- **DES Year 3** (`entities/des-y3`, candidate) — cosmic shear dataset analyzed with subsequent halo-model (`HMCode2020`), emulator (`SP(k)`), and `baryonification` (`BCEmu`) feedback frameworks[^bigwood-2024]
- **S8 Tension** (`concepts/s8-tension`, candidate) — cosmological amplitude parameter $S_8$ whose inference depends on small-scale baryonic feedback modeling[^bigwood-2024]

## Source History

- [semboloni-2011](../sources/semboloni-2011.md) — Uses OWLS (`DMONLY`, `REF`, `DBLIMFV1618`, `AGN`) power spectra to quantify AGN-induced $\sim 10\%$ power suppression and $\sim 40\%$ $w_0$ bias in cosmic shear tomography, and calibrates a three-component baryonic halo model.[^semboloni-2011]
- [mead-2015](../sources/mead-2015.md) — Fits an optimized halo model to all investigated OWLS baryonic feedback models at $5\%$ accuracy ($z \leq 1$, $k \leq 10\,\mathrm{Mpc}^{-1}$) via parameters $A$ and $\eta_0$, and propagates the impact to CFHTLenS weak lensing.[^mead-2015]
- [schneider-2019](../sources/schneider-2019.md) — Addresses the spread across hydrodynamical sub-grid AGN feedback predictions by updating the X-ray-calibrated baryonic correction (`BC`) particle-displacement model for $P(k)$, $C(\ell)$, and $\xi_\pm(\theta)$.[^schneider-2019]
- [bigwood-2024](../sources/bigwood-2024.md) — Benchmarks `HMCode2020`, `SP(k)`, and `BCEmu` against hydrodynamical simulation predictions and combines **DES Year 3** (`entities/des-y3`, candidate) cosmic shear with **ACT DR5** (`entities/act-dr5`, candidate) + **BOSS CMASS** (`entities/boss-cmass`, candidate) kSZ data to constrain feedback and $S_8$.[^bigwood-2024]

[^bigwood-2024]: Weak lensing combined with the kinetic Sunyaev-Zel'dovich effect: a study of baryonic feedback. Bigwood, L. 2024.
[^mead-2015]: An accurate halo model for fitting non-linear cosmological power spectra and baryonic feedback models. Mead, A. J. 2015.
[^schneider-2019]: Quantifying baryon effects on the matter power spectrum and the weak lensing shear correlation. Schneider, Aurel. 2019.
[^semboloni-2011]: Quantifying the effect of baryon physics on weak lensing tomography. Semboloni, Elisabetta. 2011.
