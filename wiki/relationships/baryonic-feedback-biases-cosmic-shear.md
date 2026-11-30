---
type: Relationship
title: "Baryonic Feedback Suppression of Cosmic Shear"
description: "Baryonic feedback, primarily from AGN gas heating and ejection in galaxy groups and clusters, suppresses the small-scale nonlinear matter power spectrum and biases cosmological parameters inferred from cosmic shear unless excised or modeled."
tags: ["cosmology", "weak-lensing", "baryonic-feedback"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:49:43Z }
relation: "biases"
between: ["concepts/baryonic-feedback", "concepts/cosmic-shear"]
sources:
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
  - id: "mead-2015"
    resource: "../sources/mead-2015.md"
    title: "An accurate halo model for fitting non-linear cosmological power spectra and baryonic feedback models"
    author: "human:mead-a-j"
    last_modified: 2015-01-01T00:00:00Z
  - id: "schaye-2023"
    resource: "../sources/schaye-2023.md"
    title: "The FLAMINGO project: cosmological hydrodynamical simulations for large-scale structure and galaxy cluster surveys"
    author: "human:schaye-joop"
    last_modified: 2023-01-01T00:00:00Z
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
  - id: "to-2024b"
    resource: "../sources/to-2024b.md"
    title: "Deciphering baryonic feedback with galaxy clusters"
    author: "human:to-chun-hao"
    last_modified: 2024-01-01T00:00:00Z
---

# Baryonic Feedback Suppression of Cosmic Shear

## Summary

[Baryonic Feedback](../concepts/baryonic-feedback.md)—dominated by active galactic nuclei (AGN) heating and ejecting gas out of galaxy groups and clusters—redistributes matter on nonlinear scales and suppresses the total matter power spectrum by $\sim 10\text{--}30\%$ relative to gravity-only dark-matter predictions at $k \gtrsim 0.1\text{--}10\,h\,\mathrm{Mpc}^{-1}$.[^semboloni-2011][^schneider-2019][^schaye-2023][^bigwood-2024] Because [Cosmic Shear](../concepts/cosmic-shear.md) probes the integrated matter distribution down to scales $< 1\,h^{-1}\,\mathrm{Mpc}$, unmodeled baryonic suppression reduces the small-scale lensing amplitude—lowering the angular shear power spectrum $C(\ell)$ and real-space correlation functions $\xi_\pm(\theta)$—and biases inferred cosmological parameters such as $S_8$ and the dark energy equation of state $w_0$.[^semboloni-2011][^schneider-2019][^bigwood-2024][^to-2024b]

Across Stage-III and Stage-IV weak-lensing surveys, mitigating this bias forces a trade-off between signal-to-noise loss from conservative angular scale cuts and parameter degeneracy when marginalizing flexible feedback prescriptions over cosmic shear alone.[^semboloni-2011][^bigwood-2024][^to-2024b][^anbajagane-2026] Combining cosmic shear with external baryonic probes—such as X-ray cluster gas fractions, kinetic Sunyaev-Zel'dovich (kSZ) stacks, or weak-lensing-calibrated thermal Sunyaev-Zel'dovich (tSZ) cluster masses—breaks the cosmology–feedback degeneracy and tightens constraints on both $S_8$ and small-scale matter clustering.[^schneider-2019][^bigwood-2024][^to-2024b]

## Key Differences

Baryonic feedback modifies cosmic shear predictions asymmetrically relative to dark-matter-only models rather than acting as a scale-independent shift:

- **Scale and redshift dependence of suppression:** Baryons induce a $>1\%$ deviation in the $z = 0$ matter power spectrum above $k = 0.2\text{--}1.0\,h\,\mathrm{Mpc}^{-1}$, peaking at $15\text{--}25\%$ (and up to $\sim 30\%$ in strong-feedback scenarios) around $k \sim 10\,h\,\mathrm{Mpc}^{-1}$ before weakening below $20\%$ at $z \gtrsim 1$.[^schneider-2019][^bigwood-2024] In [OWLS](../entities/owls.md), AGN suppression on $0.1\text{--}10\,h^{-1}\,\mathrm{Mpc}$ scales grows toward lower redshift because early AGN gas ejection at $2 \lesssim z \lesssim 4$ prevents subsequent gas cooling.[^semboloni-2011]
- **Impact on cosmic shear observables:** In weak-lensing observables, a Stage-II/IV-like source distribution ($z_0 = 0.24$) experiences a $10\text{--}20\%$ suppression in $C(\ell)$ beyond $\ell \sim 200\text{--}1000$, while for a [CFHTLenS](../entities/cfhtlens.md)-like survey at $z_{\mathrm{s}} = 0.7$, $\xi_+$ changes by $>1\%$ only for $\theta < 0.1^\circ$.[^mead-2015][^schneider-2019] Even scales above [DES Year 3](../entities/des-y3.md) angular scale cuts remain sensitive to the matter correlation function at $0.5\text{--}1\,h^{-1}\,\mathrm{Mpc}$, where excluding those physical scales shifts theoretical predictions by $>1\sigma$.[^to-2024b]
- **Cosmological parameter bias vs. statistical degradation:** Interpreting an AGN-affected shear signal with dark-matter-only predictions produces a $\sim 40\%$ bias in $w_0$ for [Euclid](../entities/euclid.md)-like tomography and underestimates $S_8$ when restrictive feedback models cannot capture the true suppression.[^semboloni-2011][^bigwood-2024] Conversely, applying conservative angular scale cuts leaves a residual $\approx 0.3\sigma$ bias in the $(S_8, \Omega_{\mathrm{m}})$ posterior in **DECADE** (`entities/decade`, candidate) + [DES Year 3](../entities/des-y3.md) data and removes roughly one-third of the signal-to-noise in [DES Year 1](../entities/des-y1.md) and [DES Year 3](../entities/des-y3.md), while marginalizing flexible feedback models over cosmic shear alone absorbs small-scale information and inflates $S_8$ errors by up to a factor of $\sim 1.5\text{--}2$.[^bigwood-2024][^to-2024b][^anbajagane-2026]

## Evidence

- **Hydrodynamical simulation benchmarks ([OWLS](../entities/owls.md) and [FLAMINGO](../entities/flamingo.md)):** In [OWLS](../entities/owls.md), the `AGN` run—which matches observed X-ray and optical properties of galaxy groups—suppresses the $z = 0$ matter power spectrum by $\sim 10\%$ over $0.1\text{--}10\,h^{-1}\,\mathrm{Mpc}$, inducing a $\sim 40\%$ bias in $w_0$ when fit with a dark-matter-only model.[^semboloni-2011] In [FLAMINGO](../entities/flamingo.md), calibrating stellar and AGN feedback to the $z = 0$ galaxy stellar mass function and $z \approx 0.1\text{--}0.3$ cluster gas fractions yields up to $\approx 20\%$ suppression in both the [Halo Mass Function](../concepts/halo-mass-function.md) and the matter power spectrum relative to matched dark-matter-only runs, tightly correlated with cluster baryon fractions.[^schaye-2023]
- **Baryonification and X-ray calibration:** Using the baryonic correction (`BC`) model calibrated on stacked X-ray gas fractions across a $0\text{--}40\%$ [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) range constrains the gas ejection radius parameter to $\theta_{\mathrm{ej}} = 2\text{--}8$ and predicts $15\text{--}25\%$ maximum suppression in the matter power spectrum and $10\text{--}20\%$ suppression in $C(\ell)$ beyond $\ell \sim 200\text{--}1000$.[^schneider-2019]
- **Halo-model and emulator comparisons on Stage-III data:** An optimized two-parameter [Halo Model](../concepts/halo-model.md) ($A, \eta_0$) reproduces [OWLS](../entities/owls.md) feedback spectra to $5\%$ for $z \leq 1$ and $k \leq 10\,\mathrm{Mpc}^{-1}$, showing that baryonic feedback alone cannot account for the tension between [CFHTLenS](../entities/cfhtlens.md) and [Planck](../entities/planck.md).[^mead-2015] On [DES Year 3](../entities/des-y3.md) cosmic shear alone, `HMCode2020`, `SP(k)`, and `BCEmu` all fit the data well, but inferred $S_8$ varies by $\sim 0.5\text{--}2\sigma$ (and its uncertainty by a factor of $\sim 1.5$), with uninformative priors favoring stronger mean suppression than the tested hydrodynamical simulations.[^bigwood-2024] Across six baryonic-suppression models (`BCemu`, `Bacco`, `HMx`, and `BFG` variants) applied to 270 million galaxies over $13,\!000\,\mathrm{deg}^2$ in **DECADE** (`entities/decade`, candidate) + [DES Year 3](../entities/des-y3.md) ($S_8 = 0.805^{+0.019}_{-0.019}$), sufficiently wide priors yield consistent cosmology and suppression constraints, whereas including all scales provides negligible cosmological gain because small-scale power self-calibrates the baryon parameters.[^anbajagane-2026]
- **Multi-probe constraints with kSZ and tSZ clusters:** Jointly analyzing [DES Year 3](../entities/des-y3.md) cosmic shear with **ACT DR5** (`entities/act-dr5`, candidate) kSZ measurements stacked on **BOSS CMASS** (`entities/boss-cmass`, candidate) galaxies using `BCEmu7` shifts $S_8$ upward to $0.823^{+0.019}_{-0.020}$ and prefers stronger feedback—and lower gas/baryon fractions in $M_{500} \approx 10^{13}\,M_\odot$ groups—than most hydrodynamical simulations and X-ray-calibrated models.[^bigwood-2024] Separately, validating a dark-matter + baryon halo model on [Magneticum](../entities/magneticum.md) and [IllustrisTNG](../entities/illustristng.md) demonstrates that weak-lensing-calibrated tSZ cluster masses $\langle M | Y_{500c} \rangle$ ($5\%$ mass precision above $M_{500c} > 1.13 \times 10^{14}\,M_\odot$, matching [SPT-3G](../entities/spt-3g.md) + [DES Year 3](../entities/des-y3.md)) constrain matter clustering modulation at $1\,h^{-1}\,\mathrm{Mpc}$ to $\simeq 2\%$, keeping systematic $S_8$ bias $< 0.3\sigma$ and error inflation $< 0.08\sigma$ for [DES Year 3](../entities/des-y3.md) and [Rubin LSST](../entities/rubin-lsst.md) Year 1, while Stage-IV surveys (LSST-Y10 and [Roman](../entities/roman.md)) still experience $>0.5\sigma$ $S_8$ error inflation without tighter mass calibration or joint cluster–shear modeling.[^to-2024b]

## Tradeoffs / Physical Mechanism

- **Gas ejection vs. central stellar condensation:** AGN feedback heats and expels gas out to several virial radii ($r_{\mathrm{ej}} = \theta_{\mathrm{ej}} r_{200}$), lowering total matter density and power on group/cluster scales ($k \sim 0.1\text{--}10\,h\,\mathrm{Mpc}^{-1}$), while cooling and star formation concentrate baryons in halo centers; the net power suppression depends directly on retained halo gas and baryon fractions.[^semboloni-2011][^schneider-2019][^schaye-2023]
- **Scale cuts vs. self-calibration:** Dropping small angular scales (e.g., $< 40\text{ arcmin}$ for [Euclid](../entities/euclid.md)-like surveys or standard [DES Year 3](../entities/des-y3.md) cuts) discards roughly one-third of the cosmic shear signal-to-noise (inflating dark-energy uncertainties by a factor of three in [Euclid](../entities/euclid.md)-like forecasts) yet still leaves residual $(S_8, \Omega_{\mathrm{m}})$ bias ($\approx 0.3\sigma$ in **DECADE** (`entities/decade`, candidate) + [DES Year 3](../entities/des-y3.md)).[^semboloni-2011][^to-2024b][^anbajagane-2026] Retaining all scales with overly rigid priors biases $S_8$, whereas wide priors absorb small-scale cosmological information into baryon nuisance parameters.[^bigwood-2024][^anbajagane-2026]
- **X-ray vs. kSZ feedback calibration tensions:** Hydrodynamical sub-grid recipes disagree on suppression strength, and joint [DES Year 3](../entities/des-y3.md) + **ACT DR5** (`entities/act-dr5`, candidate) kSZ constraints prefer lower group gas fractions and stronger feedback than X-ray-calibrated models, leaving open whether this reflects X-ray [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md), selection effects, or unmodeled astrophysical systematics.[^schneider-2019][^bigwood-2024]

## Related

- [Baryonic Feedback](../concepts/baryonic-feedback.md) — source physical mechanism driven by AGN gas ejection and stellar feedback.
- [Cosmic Shear](../concepts/cosmic-shear.md) — weak-lensing observable biased on nonlinear scales by baryonic power suppression.
- [Halo Model](../concepts/halo-model.md) — primary analytical framework extended with gas/stellar profiles (`HMCode`, `BC`, DMB models) to mitigate feedback bias.
- [S8 Tension](../concepts/s8-tension.md) — cosmological tension whose amplitude in cosmic shear is coupled to assumptions about baryonic suppression strength.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — parameter $w_0$ subject to severe bias ($\sim 40\%$) in unmitigated tomographic cosmic shear.
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — X-ray mass calibration uncertainty entering empirical group/cluster gas-fraction priors.

## Source History

- [anbajagane-2026](../sources/anbajagane-2026.md) — tested six baryonic-suppression models across $13,\!000\,\mathrm{deg}^2$ (**DECADE** (`entities/decade`, candidate) + [DES Year 3](../entities/des-y3.md)), finding consistent posteriors under wide priors, $\approx 0.3\sigma$ residual bias from scale cuts, and negligible cosmological gain from all-scale self-calibration.
- [to-2024b](../sources/to-2024b.md) — demonstrated that weak-lensing-calibrated tSZ cluster masses $\langle M | Y_{500c} \rangle$ constrain $1\,h^{-1}\,\mathrm{Mpc}$ baryonic clustering modulation to $\simeq 2\%$ and keep $S_8$ bias $<0.3\sigma$ for [DES Year 3](../entities/des-y3.md) and [Rubin LSST](../entities/rubin-lsst.md) Y1.
- [bigwood-2024](../sources/bigwood-2024.md) — compared four mitigation methods on [DES Year 3](../entities/des-y3.md) shear and combined [DES Year 3](../entities/des-y3.md) with **ACT DR5** (`entities/act-dr5`, candidate) kSZ, raising $S_8$ to $0.823^{+0.019}_{-0.020}$ and finding stronger feedback than most simulations and X-ray-calibrated models.
- [schaye-2023](../sources/schaye-2023.md) — showed in [FLAMINGO](../entities/flamingo.md) that observable-calibrated AGN/stellar feedback suppresses the matter power spectrum and [Halo Mass Function](../concepts/halo-mass-function.md) by up to $\approx 20\%$ in proportion to cluster baryon fractions.
- [schneider-2019](../sources/schneider-2019.md) — updated the baryonic correction model with X-ray-constrained gas ejection ($\theta_{\mathrm{ej}} = 2\text{--}8$), predicting $15\text{--}25\%$ matter power suppression and $10\text{--}20\%$ shear $C(\ell)$ suppression.
- [mead-2015](../sources/mead-2015.md) — calibrated a two-parameter [Halo Model](../concepts/halo-model.md) against Coyote Universe and [OWLS](../entities/owls.md) ($5\%$ accuracy for $k \leq 10\,\mathrm{Mpc}^{-1}$), finding baryonic feedback cannot alone explain the [CFHTLenS](../entities/cfhtlens.md)–[Planck](../entities/planck.md) tension.
- [semboloni-2011](../sources/semboloni-2011.md) — quantified [OWLS](../entities/owls.md) AGN power suppression ($\sim 10\%$), $\sim 40\%$ $w_0$ bias, factor-of-three scale-cut error inflation, and halo-model mitigation for [Euclid](../entities/euclid.md)-like weak lensing tomography.

[^anbajagane-2026]: Dark Energy Camera All Data Everywhere cosmic shear project. V. Constraints on cosmology and astrophysics from 270 million galaxies across $13,000\text{ deg}^2$ of the sky. Anbajagane, D. 2026.
[^bigwood-2024]: Weak lensing combined with the kinetic Sunyaev-Zel'dovich effect: a study of baryonic feedback. Bigwood, L. 2024.
[^mead-2015]: An accurate halo model for fitting non-linear cosmological power spectra and baryonic feedback models. Mead, A. J. 2015.
[^schaye-2023]: The FLAMINGO project: cosmological hydrodynamical simulations for large-scale structure and galaxy cluster surveys. Schaye, Joop. 2023.
[^schneider-2019]: Quantifying baryon effects on the matter power spectrum and the weak lensing shear correlation. Schneider, Aurel. 2019.
[^semboloni-2011]: Quantifying the effect of baryon physics on weak lensing tomography. Semboloni, Elisabetta. 2011.
[^to-2024b]: Deciphering baryonic feedback with galaxy clusters. To, Chun-Hao. 2024.
