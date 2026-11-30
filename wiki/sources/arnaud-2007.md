---
type: Source
title: "Calibration of the galaxy cluster M_500-Y_X relation with XMM-Newton"
description: "Calibrates the local M_500-Y_X scaling relation and its intrinsic scatter using XMM-Newton observations of 10 relaxed galaxy clusters, comparing against Chandra data and hydrodynamical simulations."
tags: ["cluster-cosmology", "xray-scaling-relations", "hydrostatic-mass"]
aliases: ["2007A&A...474L..37A", "0709.1561"]
bibcode: "2007A&A...474L..37A"
arxiv: "0709.1561"
doi: ""
year: 2007
first_author: "M. Arnaud"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:58:20Z }
resource: "https://ui.adsabs.harvard.edu/abs/2007A&A...474L..37A"
sources:
  - id: "raw"
    resource: "../../raw/2007A&A...474L..37A"
    title: "Calibration of the galaxy cluster M_500-Y_X relation with XMM-Newton"
    author: "human:arnaud"
    last_modified: "2007-01-01T00:00:00Z"
---

# M. Arnaud (2007): Calibration of the galaxy cluster M_500-Y_X relation with XMM-Newton

## Summary
Using precise [XMM-Newton](../entities/xmm-newton.md) observations of 10 nearby morphologically relaxed galaxy clusters ($z = 0.0382$--$0.1523$, $T_{\rm X} \in [2\text{--}9]\,{\rm keV}$), this paper calibrates the $M_{500}$--$Y_{\rm X}$ scaling relation, where $Y_{\rm X} = M_{\rm g,500} T_{\rm X}$ is the X-ray analogue of the integrated Sunyaev--Zel'dovich (SZ) Comptonisation parameter and a proxy for total gas thermal energy.[^raw] Total masses $M_{500}$ are derived from NFW profile fits under hydrostatic equilibrium, and gas masses $M_{\rm g,500}$ are obtained via non-parametric deprojection and PSF deconvolution of emissivity-corrected surface brightness profiles.[^raw]

The observed $M_{500}$--$Y_{\rm X}$ relation follows a tight power law with slope $\alpha = 0.548 \pm 0.027$, close to the standard self-similar expectation ($3/5$) and invariant across the sampled mass range ($Y_{\rm X} \sim 10^{13}$--$10^{15}\,{\rm M}_\odot\,{\rm keV}$).[^raw] However, its normalisation is $\sim 20\%$ lower than predicted by numerical simulations incorporating radiative cooling and galaxy feedback, though the discrepancy narrows to $\sim 8\%$ ($2.4\sigma$) when compared against simulated hydrostatic mass estimates $M_{500}^{\rm HE}$.[^raw] The authors attribute this offset to a combination of hydrostatic mass bias (from residual non-thermal pressure support) and a potential underestimate of the hot gas mass fraction $f_{\rm g,500}$ in simulations.[^raw]

Comparing the functional form and intrinsic scatter of $M_{500}$--$Y_{\rm X}$, $M_{500}$--$T_{\rm X}$, and $M_{500}$--$M_{\rm g,500}$ for relaxed clusters shows that $Y_{\rm X}$ exhibits the same intrinsic scatter as $T_{\rm X}$ ($\sigma_{\rm log,i} = 0.039$) and slightly less than $M_{\rm g,500}$ ($\sigma_{\rm log,i} = 0.044$).[^raw] Because $M_{\rm g,500}$--$Y_{\rm X}$ has no measurable intrinsic scatter, the scatter in $M_{500}$--$Y_{\rm X}$ is driven directly by scatter in $f_{\rm g,500}$--$Y_{\rm X}$; nevertheless, $Y_{\rm X}$ is superior as a mass proxy in having a stable, single-power-law slope close to self-similarity across all masses.[^raw]

## Key Claims & Measurements
- **Best-fit $M_{500}$--$Y_{\rm X}$ relation:** $h(z)^{2/5} M_{500} = 10^{14.556 \pm 0.015} \left(Y_{\rm X} / [2\times 10^{14}\,{\rm M}_\odot\,{\rm keV}]\right)^{0.548 \pm 0.027}\,h_{70}^{-1}\,{\rm M}_\odot$, corresponding to $M_{500} = (3.60 \pm 0.13)\times 10^{14}\,{\rm M}_\odot$ at the pivot.[^raw]
- **Self-similar slope comparison:** The $M_{500}$--$Y_{\rm X}$ slope $\alpha = 0.548 \pm 0.027$ is $1.9\sigma$ shallower than the standard self-similar value ($\alpha = 3/5$) and remains stable within $0.7\sigma$ when cool clusters are excluded.[^raw]
- **Comparison with simulations:** The observed normalisation is $\sim 20\%$ below the true-mass prediction of cooling-plus-feedback simulations ($\alpha = 0.568 \pm 0.006$), and $\sim 8\%$ ($2.4\sigma$) below the simulated hydrostatic mass relation $M_{500}^{\rm HE}$--$Y_{\rm X}$ ($\alpha = 0.596 \pm 0.010$) at $Y_{\rm X} = 2\times 10^{14}\,{\rm M}_\odot\,{\rm keV}$.[^raw]
- **Aperture effect:** Measuring $T_{\rm X}$ within $[0.15\text{--}0.75]\,R_{500}$ rather than $[0.15\text{--}1]\,R_{500}$ contributes $\lesssim 4\%$ to the normalisation offset relative to simulations.[^raw]
- **Comparison with Chandra:** Consistent with [Chandra](../entities/chandra.md) results, which yield $\alpha = 0.526 \pm 0.038$ and $M_{500} = 3.82\times 10^{14}\,h_{70}^{-1}\,{\rm M}_\odot$ at the pivot ($1.6\sigma$ higher), and within $<5\%$ across the full mass range when the lowest-mass Chandra cluster is excluded ($\alpha = 0.564$).[^raw]
- **Comparative scaling relations and scatter:**
  - $h(z) M_{500}$--$T_{\rm X}$ (pivot $5\,{\rm keV}$): $\log_{10} C = 14.580 \pm 0.016$, $\alpha = 1.71 \pm 0.09$, raw scatter $\sigma_{\rm log,r} = 0.064$, intrinsic scatter $\sigma_{\rm log,i} = 0.039$.[^raw]
  - $M_{500}$--$M_{\rm g,500}$ (pivot $4\times 10^{13}\,{\rm M}_\odot$): $\log_{10} C = 14.542 \pm 0.015$, $\alpha = 0.803 \pm 0.040$, $\sigma_{\rm log,r} = 0.065$, $\sigma_{\rm log,i} = 0.044$.[^raw]
  - $h(z)^{2/5} M_{\rm g,500}$--$Y_{\rm X}$: $\log_{10} C = 13.619 \pm 0.008$, $\alpha = 0.678 \pm 0.014$, $\sigma_{\rm log,r} = 0.017$ (no measurable intrinsic scatter).[^raw]
  - $f_{\rm g,500}$--$Y_{\rm X}$: $\log_{10} C = -0.939 \pm 0.016$, $\alpha = 0.133 \pm 0.028$, $\sigma_{\rm log,r} = 0.067$, $\sigma_{\rm log,i} = 0.044$.[^raw]
- **Gas mass fraction trend:** $f_{\rm g,500}$ is roughly constant for $M_{500} \gtrsim 2\text{--}3\times 10^{14}\,{\rm M}_\odot$ and declines progressively at lower masses.[^raw]

## Key Equations & Formalism
- **Definition of the $Y_{\rm X}$ mass proxy:**
  $$Y_{\rm X} = M_{\rm g,500} T_{\rm X}$$
  where $M_{\rm g,500}$ is the gas mass within $R_{500}$ and $T_{\rm X}$ is the spectroscopic temperature integrated over $[0.15\text{--}0.75]\,R_{500}$.[^raw]
- **General power-law scaling relation:**
  $$h(z)^n B = C \left(\frac{A}{A_0}\right)^\alpha$$
  where $(B, A)$ is the observable pair, $h(z)$ is the Hubble parameter normalised to its present value, $n$ is fixed to the self-similar redshift scaling, $A_0$ is the pivot, $C$ is the normalisation, and $\alpha$ is the power-law slope.[^raw]
- **Calibrated $M_{500}$--$Y_{\rm X}$ relation:**
  $$h(z)^{2/5} M_{500} = 10^{14.556 \pm 0.015} \left[\frac{Y_{\rm X}}{2\times 10^{14}\,{\rm M}_\odot\,{\rm keV}}\right]^{0.548 \pm 0.027}\,h_{70}^{-1}\,{\rm M}_\odot$$
  fitted via `FITEXY` linear regression in the $\log\text{--}\log$ plane accounting for measurement errors on both variables.[^raw]
- **Connection between $M$--$T_{\rm X}$, $M$--$Y_{\rm X}$, and gas mass fraction:**
  $$\frac{M}{T^{3/2}} \propto \left(\frac{M}{Y_{\rm X}^{3/5}}\right)^{5/2} f_{\rm g}^{3/2}$$
  showing how a declining $f_{\rm g}$ at low mass produces a steepening of the $M_{500}$--$T_{\rm X}$ relation even when $M_{500}$--$Y_{\rm X}$ retains a quasi-standard slope.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500}$ | Total mass within $R_{500}$ | ${\rm M}_\odot$ ($h_{70}^{-1}\,{\rm M}_\odot$, $\Lambda$CDM $H_0=70$) |
| $R_{500}$ | Cluster radius enclosing mean density $500\,\rho_{\rm c}(z)$ | ${\rm Mpc}$ |
| $M_{\rm g,500}$ | Gas mass within $R_{500}$ | ${\rm M}_\odot$ |
| $T_{\rm X}$ | Spectroscopic X-ray temperature | ${\rm keV}$ (within $[0.15\text{--}0.75]\,R_{500}$) |
| $Y_{\rm X}$ | Product $M_{\rm g,500} T_{\rm X}$ | ${\rm M}_\odot\,{\rm keV}$ |
| $f_{\rm g,500}$ | Gas mass fraction $M_{\rm g,500} / M_{500}$ within $R_{500}$ | dimensionless |
| $M_{500}^{\rm HE}$ | Hydrostatic equilibrium mass estimate from mock X-ray data | ${\rm M}_\odot$ |
| $h(z)$ | Normalized Hubble parameter $H(z)/H_0$ | dimensionless |
| $\alpha$ | Power-law slope of scaling relation | dimensionless |
| $C$ | Power-law normalisation at pivot $A_0$ | same units as $h(z)^n B$ |
| $\sigma_{\rm log,r}$ | Raw logarithmic scatter around best-fit relation | dex ($\log_{10}$) |
| $\sigma_{\rm log,i}$ | Intrinsic logarithmic scatter around best-fit relation | dex ($\log_{10}$) |
| $\delta_{\rm obs}$ | Density contrast of outermost observed mass profile bin | dimensionless |

## Data, Mocks & Tools Used
- [XMM-Newton](../entities/xmm-newton.md) — X-ray imaging and spectroscopy of 10 nearby relaxed galaxy clusters.[^raw]
- [Chandra](../entities/chandra.md) — Literature $M_{500}$--$Y_{\rm X}$ scaling relations used for cross-instrument comparison.[^raw]
- **FITEXY** (`entities/fitexy`, candidate) — Numerical Recipes $\log\text{--}\log$ linear regression routine incorporating measurement errors on both axes.[^raw]

## Entities Mentioned
- [XMM-Newton](../entities/xmm-newton.md) — Primary X-ray observatory providing cluster mass, gas mass, and temperature measurements.
- [Chandra](../entities/chandra.md) — Comparison X-ray observatory for local $M_{500}$--$Y_{\rm X}$ calibration.
- [Planck](../entities/planck.md) — Forthcoming SZ survey noted for future $M$--$Y_{\rm SZ}$ calibration.
- [REXCESS](../entities/rexcess.md) — Representative XMM-Newton Cluster Structure Survey noted for future unbiased local studies.

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for low-scatter mass proxies to constrain cosmological parameters from cluster surveys.
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Underestimate of true cluster mass by hydrostatic equilibrium assumptions due to non-thermal pressure support.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Impact of radiative cooling and galaxy feedback on $f_{\rm g,500}$ and scaling relation normalisations in simulations.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Connection between X-ray $Y_{\rm X}$, SZ $Y_{\rm SZ}$, and future lensing mass calibration.
- [NFW Profile](../concepts/nfw-profile.md) — Parametric mass model used to fit observed mass profiles and extrapolate to $R_{500}$.

## Limitations & Caveats
- The sample is restricted to 10 morphologically relaxed nearby clusters, so insensitivity of the $M_{500}$--$Y_{\rm X}$ scatter to cluster dynamical state cannot be tested directly with these data.[^raw]
- Total masses $M_{500}$ rely on extrapolating NFW fits from $\delta_{\rm obs} = 600\text{--}700$ (and $\delta_{\rm obs} \sim 1400$ for the two lowest-mass clusters, A1983 and MKW9) out to $\delta = 500$, though excluding A1983 and MKW9 shifts the $M_{500}$--$Y_{\rm X}$ slope by only $+0.4\sigma$ and normalisation by $-0.2\sigma$.[^raw]
- Gas masses for A1983 and MKW9 require $\log\text{--}\log$ extrapolation ($31\%$ and $67\%$ larger than at $\delta_{\rm obs}$, respectively).[^raw]
- The `FITEXY` regression formally assumes intrinsic scatter is negligible compared to statistical errors, whereas both are comparable here (verified to be robust against an alternative regression variant).[^raw]

## Key Figures
- `Fig_MYXcomp.eps` — Observed XMM-Newton $M_{500}$--$Y_{\rm X}$ relation with $1\sigma$ uncertainty band compared against Chandra fits and cooling+feedback simulation predictions (true and hydrostatic masses).[^raw]
- `Fig_MT.eps` — $h(z) M_{500}$--$T_{\rm X}$ scaling relation with best-fit power law, hot-cluster subsample fit, and self-similar slope.[^raw]
- `Fig_MMg.eps` — $M_{500}$--$M_{\rm g,500}$ scaling relation compared against the self-similar expectation.[^raw]
- `Fig_MYX.eps` — $h(z)^{2/5} M_{500}$--$Y_{\rm X}$ scaling relation and self-similar slope normalised to the three most massive clusters.[^raw]
- `Fig_MgYX.eps` — $h(z)^{2/5} M_{\rm g,500}$--$Y_{\rm X}$ correlation showing minimal scatter around the power-law fit.[^raw]
- `Fig_fgMb.eps` — Gas mass fraction $f_{\rm g,500}$ as a function of $M_{500}$ compared with true-mass and hydrostatic-mass simulation curves.[^raw]
- `Fig_fgYX.eps` — Gas mass fraction $f_{\rm g,500}$ as a function of $Y_{\rm X}$ illustrating the origin of scatter in $M_{500}$--$Y_{\rm X}$.[^raw]

[^raw]: M. Arnaud (2007). "Calibration of the galaxy cluster M_500-Y_X relation with XMM-Newton." 2007A&A...474L..37A.
