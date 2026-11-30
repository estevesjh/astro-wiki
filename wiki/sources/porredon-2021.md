---
type: Source
title: "Dark Energy Survey Year 3 results: Optimizing the lens sample in a combined galaxy clustering and galaxy-galaxy lensing analysis"
description: "Optimizes the DES Year 3 lens galaxy sample selection using a redshift-dependent i-band magnitude cut (i < 4 z_phot + 18, MagLim) to improve 2x2pt cosmological constraints over redMaGiC."
tags: ["cosmology", "galaxy-clustering", "galaxy-galaxy-lensing"]
aliases: ["2021PhRvD.103d3503P", "2011.03411"]
bibcode: "2021PhRvD.103d3503P"
arxiv: "2011.03411"
doi: "10.1103/PhysRevD.103.043503"
year: 2021
first_author: "Porredon, A."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:11:07Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021PhRvD.103d3503P"
sources:
  - id: "raw"
    resource: "../../raw/2021PhRvD.103d3503P"
    title: "Dark Energy Survey Year 3 results: Optimizing the lens sample in a combined galaxy clustering and galaxy-galaxy lensing analysis"
    author: "human:porredon"
    last_modified: "2021-01-01T00:00:00Z"
---

# Porredon (2021): Dark Energy Survey Year 3 results: Optimizing the lens sample in a combined galaxy clustering and galaxy-galaxy lensing analysis

## Summary
This paper investigates how to optimize the foreground lens galaxy sample for a joint galaxy clustering and galaxy-galaxy lensing ($2\times2$pt) cosmological analysis using [DES Year 3](../entities/des-y3.md) data properties and assuming the [DES Year 1](../entities/des-y1.md) [Metacalibration](../entities/metacalibration.md) source sample.[^raw] Because photometric $2\times2$pt analyses face a trade-off between maximizing galaxy number density (to suppress shot noise) and maintaining high photometric redshift accuracy, the authors systematically evaluate simple, reproducible $i$-band magnitude selections—both linear functions of photometric redshift $z_{\mathrm{phot}}$ and flat flux-limited cuts—while marginalizing over $\sim 20$ cosmological and systematic nuisance parameters matching the DES Y1 likelihood setup.[^raw]

Benchmarking against the fiducial [redMaGiC](../entities/redmagic.md) luminous red galaxy sample, the authors identify an optimal redshift-dependent selection, dubbed `MagLim`, defined by $i < 4\,z_{\mathrm{phot}} + 18$.[^raw] Although `MagLim` has $\sim 30\%$ wider redshift distributions than [redMaGiC](../entities/redmagic.md), its substantially higher number density brings the measurement close to the sample-variance-limited regime and yields tighter constraints on $\Omega_m$, $\sigma_8$, $S_8$, and the dark energy equation of state $w$ in both $w$CDM and $\Lambda$CDM.[^raw]

## Key Claims & Measurements
- The optimal lens selection, `MagLim` ($i < 4\,z_{\mathrm{phot}} + 18$), contains $\sim 3.5$ times more galaxies overall (2–3 times more per tomographic bin) than [redMaGiC](../entities/redmagic.md) while having $\sim 30\%$ wider redshift distributions.[^raw]
- In a simulated $w$CDM $2\times2$pt MCMC analysis (with equivalent nonlinear scale cuts and $\sim 20$ marginalized cosmological and nuisance parameters), `MagLim` increases the figure of merit for pair combinations of $\Omega_m$, $w$, and $\sigma_8$ by $40\%$ relative to [redMaGiC](../entities/redmagic.md), tightening constraints by $16\%$ on $\sigma_8$, $10\%$ on $\Omega_m$, and $12\text{--}13\%$ on $w$ and $S_8$.[^raw]
- In $\Lambda$CDM ($w = -1$), `MagLim` improves constraints relative to [redMaGiC](../entities/redmagic.md) by $27\%$ on $\Omega_m$, $19\%$ on $\sigma_8$, and $11\%$ on $S_8$.[^raw]
- For flat flux-limited cuts, the optimal selection is $i < 22.2$, which yields $\sim 7$ times more galaxies overall (an order of magnitude more per redshift bin) and $\sim 20\%$ wider redshift distributions than `MagLim`; it outperforms [redMaGiC](../entities/redmagic.md) but is slightly less constraining than `MagLim` in the fiducial binning, though dividing it into many tomographic bins improves constraints by $7\text{--}8\%$ over `MagLim` (with a further $5\text{--}10\%$ gain from clustering cross-correlations).[^raw]
- For `MagLim`, varying the number of tomographic bins changes constraints relative to the fiducial setup by $-13.3\%$ ($\Omega_m$), $-11.1\%$ ($\sigma_8$), and $-16.5\%$ ($w$) for 4 bins, and $+4.5\%$, $+7.9\%$, and $+4.0\%$ for 8 bins; adding galaxy clustering cross-correlations improves constraints by $+3.5\%$, $+2.3\%$, and $+3.8\%$.[^raw]
- Doubling the photo-$z$ shift prior widths for `MagLim` degrades constraints by $-6.3\%$ ($\Omega_m$), $-3.0\%$ ($\sigma_8$), and $-6.6\%$ ($w$), while fixing weak-lensing systematics improves them by $+9.8\%$, $+15.1\%$, and $+9.4\%$.[^raw]
- Setting the galaxy clustering shot noise to zero (infinite number density) improves `MagLim` constraints by $5.7\%$ ($\sim 6\%$) on $\Omega_m$, $11.8\%$ ($\sim 12\%$) on $\sigma_8$, and $2.8\%$ ($\sim 3\%$) on $w$, showing that `MagLim` is already close to the sample-variance limit.[^raw]
- Gaussian analytical covariances computed with [CosmoLike](../entities/cosmolike.md) and [CosmoSIS](../entities/cosmosis.md) produce identical relative constraint gains across tomographic binnings.[^raw]

## Key Equations & Formalism
- `MagLim` lens sample selection criterion:
  $$i < 4\,z_{\mathrm{phot}} + 18$$
  where $i$ is the $i$-band apparent magnitude and $z_{\mathrm{phot}}$ is the photometric redshift estimate.[^raw]
- Optimal flat flux-limited lens sample selection criterion:
  $$i < 22.2$$
  where $i$ is the $i$-band limiting magnitude.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $i$ | Apparent magnitude in the $i$ band | mag |
| $z_{\mathrm{phot}}$ | Photometric redshift estimate | dimensionless |
| $\Omega_m$ | Cosmic matter density parameter | dimensionless |
| $\sigma_8$ | Amplitude of matter fluctuations on $8\,h^{-1}\,\mathrm{Mpc}$ scales | dimensionless |
| $S_8$ | Weak-lensing amplitude parameter | dimensionless |
| $w$ | Dark energy equation-of-state parameter | dimensionless ($w = -1$ in $\Lambda$CDM) |
| $\sigma(\Omega_m)$ | Marginalized standard deviation on $\Omega_m$ | dimensionless |
| $\sigma(\sigma_8)$ | Marginalized standard deviation on $\sigma_8$ | dimensionless |
| $\sigma(w)$ | Marginalized standard deviation on $w$ | dimensionless |

## Data, Mocks & Tools Used
- [DES Year 3](../entities/des-y3.md) — lens galaxy sample properties used to define and optimize `MagLim` and flux-limited selections.[^raw]
- [DES Year 1](../entities/des-y1.md) — [Metacalibration](../entities/metacalibration.md) source galaxy sample and fiducial likelihood/nuisance-parameter setup.[^raw]
- [redMaGiC](../entities/redmagic.md) — benchmark luminous red galaxy lens sample.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — Gaussian analytical covariance computation (used interchangeably with [CosmoLike](../entities/cosmolike.md)).[^raw]
- [CosmoLike](../entities/cosmolike.md) — Gaussian analytical covariance computation.[^raw]
- **CosmicFish** (`entities/cosmicfish`, candidate) — Fisher matrix contour plotting.[^raw]
- [ChainConsumer](../entities/chainconsumer.md) — MCMC contour plotting.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — imaging survey context and collaboration.
- [DES Year 1](../entities/des-y1.md) — baseline likelihood setup and source sample.
- [DES Year 3](../entities/des-y3.md) — target dataset for lens sample optimization.
- [redMaGiC](../entities/redmagic.md) — red-sequence LRG selection algorithm and benchmark sample.
- [Metacalibration](../entities/metacalibration.md) — DES Y1 weak-lensing shear catalog for background sources.
- [CosmoSIS](../entities/cosmosis.md) — cosmological inference and covariance framework.
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — comparative imaging LSS survey.
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — comparative imaging LSS survey.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — next-generation imaging survey.
- [Euclid Mission](../entities/euclid.md) — next-generation space imaging survey.
- [Nancy Grace Roman Space Telescope (Roman)](../entities/roman.md) — next-generation space imaging survey.
- [GAMA](../entities/gama.md) — spectroscopic lens sample used in KiDS $3\times2$pt analyses.
- [BOSS / eBOSS](../entities/boss.md) — spectroscopic lens sample used in KiDS $3\times2$pt analyses.
- [2dFLenS](../entities/2dflens.md) — spectroscopic lens survey used with KiDS.
- [CosmoLike](../entities/cosmolike.md) — covariance and forecasting code.
- **CosmicFish** (`entities/cosmicfish`, candidate) — Fisher forecasting/plotting package.
- [ChainConsumer](../entities/chainconsumer.md) — MCMC plotting package.

## Concepts Covered
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — trade-off between photo-$z$ accuracy, redshift distribution width, and shift-prior sensitivity.
- [Cosmic Shear](../concepts/cosmic-shear.md) — discussed in context of $3\times2$pt vs. $2\times2$pt constraining power.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — $w$CDM constraints on $w$ compared to $\Lambda$CDM.
- [S8 Tension](../concepts/s8-tension.md) — constraints on $\Omega_m$, $\sigma_8$, and $S_8$.
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — context for photometric LRG selections.
- [Covariance Estimation](../concepts/covariance-estimation.md) — analytical Gaussian covariance comparison and zero-shot-noise limit tests.
- [Bayesian Inference](../concepts/bayesian-inference.md) — simulated MCMC likelihoods and Fisher forecasts over $\sim 20$ parameters.
- [CMB Lensing](../concepts/cmb-lensing.md) — noted higher signal-to-noise ratio for `MagLim` $\times$ CMB lensing cross-correlations.

## Limitations & Caveats
- Cosmic shear is omitted from the $2\times2$pt forecast; relative improvements from `MagLim` in a full $3\times2$pt analysis will likely be smaller.[^raw]
- In an actual data analysis, assumptions regarding the exact characterization of lens redshift distributions and their uncertainties must be re-evaluated.[^raw]
- While the $i < 22.2$ flux-limited sample with many tomographic bins and clustering cross-correlations can outperform `MagLim`, it likely requires additional nuisance parameters and a more complex analysis.[^raw]
- Effects such as DES Y3 source samples, non-Limber modeling, point-mass marginalization, and non-Gaussian covariances were verified in separate checks rather than included in the baseline DES Y1-like forecast model.[^raw]

## Key Figures
- `cosmolike_cosmosis_fisher_comp.pdf` — comparison of $\Omega_m$, $w$, and $\sigma_8$ standard deviations relative to [redMaGiC](../entities/redmagic.md) across tomographic binnings using [CosmoLike](../entities/cosmolike.md) and [CosmoSIS](../entities/cosmosis.md) covariances.[^raw]
- `area_mag_limit.pdf` — figure present in raw directory (caption/details truncated in provided text).[^raw]
- `fisher_a4_b18_same_ngalxbias_comp.pdf` — figure present in raw directory (caption/details truncated in provided text).[^raw]
- `fisher_bins_comp_cross_uni_prior3p0.pdf` — figure present in raw directory (caption/details truncated in provided text).[^raw]
- `fisher_fluxlim_comp_x2pz_uni_prior_3p0.pdf` — figure present in raw directory (caption/details truncated in provided text).[^raw]
- `fisher_fluxlim_i22p2_comp_cross_nbins_x2pz_uni_prior_3p0.pdf` — figure present in raw directory (caption/details truncated in provided text).[^raw]
- `i_cut_define_a4_b18.pdf` — figure present in raw directory (caption/details truncated in provided text).[^raw]
- `mag_lim_fisher_comp_fom_uniprior3p0.pdf` — figure present in raw directory (caption/details truncated in provided text).[^raw]
- `mcmc_fisher_error_new_ratio_uniprior3_v3.pdf` — figure present in raw directory (caption/details truncated in provided text).[^raw]
- `nz_maglim_optim_comp_v3.pdf` — figure present in raw directory (caption/details truncated in provided text).[^raw]
- `nz_optimal_lenses.pdf` — figure present in raw directory (caption/details truncated in provided text).[^raw]
- `nz_sigz_global_comp_log_v2.pdf` — figure present in raw directory (caption/details truncated in provided text).[^raw]
- `nz_sources_Y1.pdf` — figure present in raw directory (caption/details truncated in provided text).[^raw]
- `omegams8_lcdm_highres.pdf` — figure present in raw directory (caption/details truncated in provided text).[^raw]
- `omegams8w_highres.pdf` — figure present in raw directory (caption/details truncated in provided text).[^raw]

[^raw]: Porredon, A. (2021). "Dark Energy Survey Year 3 results: Optimizing the lens sample in a combined galaxy clustering and galaxy-galaxy lensing analysis." 2021PhRvD.103d3503P.
