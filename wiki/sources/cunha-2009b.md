---
type: Source
title: "Constraining dark energy with clusters: Complementarity with other probes"
description: "Forecasts showing that cross-calibrated optical and Sunyaev-Zel'dovich galaxy cluster counts double the pre-JDEM Dark Energy Task Force figure of merit and growth-index precision even without external priors on mass-observable nuisance parameters."
tags: ["cluster-cosmology", "dark-energy", "fisher-forecast"]
aliases: ["2009PhRvD..80f3532C", "0904.1589"]
bibcode: "2009PhRvD..80f3532C"
arxiv: "0904.1589"
doi: "10.48550/arXiv.0904.1589"
year: 2009
first_author: "Cunha, Carlos"
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:59:27Z }
resource: "https://ui.adsabs.harvard.edu/abs/2009PhRvD..80f3532C"
sources:
  - id: "raw"
    resource: "../../raw/2009PhRvD..80f3532C"
    title: "Constraining dark energy with clusters: Complementarity with other probes"
    author: "human:cunha"
    last_modified: "2009-01-01T00:00:00Z"
---

# Cunha (2009): Constraining dark energy with clusters: Complementarity with other probes

## Summary

Cunha, Huterer, and Frieman (2009) quantify the complementarity of ongoing and near-future galaxy cluster surveys with the pre-JDEM (circa 2016) cosmological probes studied by the Figure of Merit Science Working Group (FoMSWG): baryon acoustic oscillations (BAO), type Ia supernovae (SNIa), weak gravitational lensing (WL), and Planck CMB priors.[^raw] Using a Fisher matrix formalism built on the Jenkins halo mass function and cluster number-count covariances (sample covariance plus shot noise), they model an overlapping $4000\;\mathrm{deg}^2$ optical (DES-like, $z < 1$) and Sunyaev-Zel'dovich (SPT-like, $z < 2$) cluster survey with 16 nuisance parameters characterizing the bias and lognormal scatter of the mass-observable relations.[^raw]

Even with completely flat (uninformative) external priors on all 16 cluster nuisance parameters, adding cross-calibrated optical and SZ cluster counts improves the pre-JDEM Dark Energy Task Force (DETF) figure of merit ($\mathrm{FoM}$) from $116$ to $206$—nearly a factor of two—and tightens the growth index figure of merit ($\gamma\mathrm{FoM} \equiv 1/\sigma(\gamma)$) from $4.8$ to $10$.[^raw] The authors also compute, for the first time, the dark energy equation-of-state principal components (PCs) for clusters alone and combined with other probes, finding that the first cluster PC peaks at $z \simeq 0.3$ and that clusters improve every eigencoefficient constraint $\sigma(\alpha_i)$ by roughly a factor of two.[^raw]

## Key Claims & Measurements

- **Pre-JDEM baseline (BAO+SNIa+WL+Planck):** $\sigma(w_0) = 0.10$, $\sigma(w_a) = 0.31$, $\sigma(w_p) = 0.028$ (at $z_p = 0.40$), $\mathrm{FoM} = 116$, and $\sigma(\gamma) = 0.21$ ($\gamma\mathrm{FoM} = 4.8$); BAO+Planck alone yields $\mathrm{FoM} = 61$, WL+Planck yields $\mathrm{FoM} = 9.8$, and SNIa+Planck yields $\mathrm{FoM} = 0.42$.[^raw]
- **Clusters (OPT+SZ) + Planck alone (flat nuisance priors):** $\sigma(w_0) = 0.10$, $\sigma(w_a) = 0.41$, $\sigma(w_p) = 0.036$ (at $z_p = 0.28$), $\mathrm{FoM} = 66$, and $\sigma(\gamma) = 0.17$ ($\gamma\mathrm{FoM} = 6.0$), comparable and complementary to BAO+Planck.[^raw]
- **Clusters + BAO+SNIa+WL+Planck (flat nuisance priors):** $\sigma(w_0) = 0.065$ and $\sigma(w_a) = 0.214$ ($\sim 50\%$ improvement each), $\sigma(w_p) = 0.022$ at $z_p = 0.41$ ($\sim 25\%$ improvement), $\mathrm{FoM} = 206$ (nearly $2\times$ baseline), and $\sigma(\gamma) = 0.099$ ($\gamma\mathrm{FoM} = 10$, $>2\times$ improvement).[^raw]
- **Impact of external priors on nuisance parameters:** Adding sharp external priors on mass-observable bias and scatter boosts the total $\mathrm{FoM}$ by more than $4\times$ (and $\sim 3\times$ for realistic finite priors) and increases $\gamma\mathrm{FoM}$ by up to $10\times$ relative to the pre-JDEM baseline.[^raw]
- **Dark energy principal components:** The best-determined cluster PC peaks at $z \sim 0.3$ under flat priors and shifts to higher $z$ when priors on nuisance parameters are added; adding clusters to BAO+SNIa+WL+Planck makes the fourth eigencoefficient $\sigma(\alpha_4)$ roughly as well constrained as the second eigencoefficient $\sigma(\alpha_2)$ in the baseline.[^raw]
- **Robustness to systematics:** Raising the optical threshold $\log(M_{\mathrm{th}}/h^{-1}M_\odot)$ from $13.5$ to $13.7$ or the SZ threshold from $14.2$ to $14.5$ degrades the FoMs by $10\text{–}20\%$ ($30\%$ if both are raised); adding a second Gaussian to model non-lognormal/projection scatter (27 extra parameters, 43 total) degrades FoMs by $15\text{–}20\%$, and adding 4 parameters for mass-dependent SZ scatter and bias degrades FoMs by $\lesssim 5\%$.[^raw]

## Key Equations & Formalism

- **SZ mass bias and variance evolution** (6 nuisance parameters: $\ln M_{\mathrm{bias},0}$, $a_1$, $\sigma_0^2$, $b_1, b_2, b_3$, with fiducial $\sigma_0 = 0.25$ and all others zero):
  $$\ln M_{\mathrm{bias}}(z) = \ln M_{\mathrm{bias},0} + a_1 \ln(1+z)$$
  $$\sigma_{\ln M}^2(z) = \sigma_0^2 + \sum_{i=1}^{3} b_i z^i$$
  where $M_{\mathrm{bias}}$ is the difference between true mass and SZ observable mass proxy $M_{\mathrm{obs}}$, and $\sigma_{\ln M}^2$ is the lognormal variance.[^raw]
- **Optical mass bias and variance evolution** (10 nuisance parameters: $\ln M_{\mathrm{bias},0}$, $a_1$, $a_2$, $\sigma_0^2$, $b_1, b_2, b_3$, $c_1, c_2, c_3$, with fiducial $\sigma_0 = 0.5$ and $M_{\mathrm{pivot}} = 10^{15}\,h^{-1}\,M_\odot$):
  $$\ln M_{\mathrm{bias}}(M_{\mathrm{obs}}, z) = \ln M_{\mathrm{bias},0} + a_1 \ln(1+z) + a_2 (\ln M_{\mathrm{obs}} - \ln M_{\mathrm{pivot}})$$
  $$\sigma_{\ln M}^2(M_{\mathrm{obs}}, z) = \sigma_0^2 + \sum_{i=1}^{3} b_i z^i + \sum_{i=1}^{3} c_i (\ln M_{\mathrm{obs}} - \ln M_{\mathrm{pivot}})^i$$
  allowing cubic evolution in both redshift and log-mass to capture optical selection complexity.[^raw]
- **Dark energy equation of state and principal component expansion**:
  $$1 + w(a) = \sum_{i=0}^{35} \alpha_i e_i(a)$$
  where $a$ is the scale factor, $e_i(a)$ are the 36 FoMSWG eigenvectors, and $\alpha_i$ are the corresponding eigencoefficients; for the DETF parameterization $w(z) = w_0 + w_a(1-a) = w_p + w_a(a_p - a)$, the figures of merit are $\mathrm{FoM} \equiv [\sigma(w_p)\,\sigma(w_a)]^{-1}$ and $\gamma\mathrm{FoM} \equiv \sigma(\gamma)^{-1}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\mathrm{obs}}$ | Observable cluster mass proxy (SZ or optical) | $h^{-1}\,M_\odot$ |
| $M_{\mathrm{th}}$ | Detection threshold in $M_{\mathrm{obs}}$ ($10^{13.5}$ OPT, $10^{14.2}$ SZ) | $h^{-1}\,M_\odot$ |
| $M_{\mathrm{pivot}}$ | Pivot mass for optical nuisance expansion ($10^{15}$) | $h^{-1}\,M_\odot$ |
| $M_{\mathrm{bias}}$ | Ratio/offset between true mass and $M_{\mathrm{obs}}$ | dimensionless |
| $\sigma_{\ln M}$ | Lognormal scatter in mass-observable relation | dimensionless |
| $\sigma_0$ | Fiducial mass-observable scatter ($0.25$ SZ, $0.5$ OPT) | dimensionless |
| $\sigma_z$ | Cluster photometric redshift scatter (fixed to $0.02$) | dimensionless |
| $\rho$ | Correlation coefficient between optical and SZ scatter | dimensionless |
| $w_0, w_a, w_p$ | Dark energy equation-of-state parameters and pivot value | dimensionless |
| $\gamma$ | Linear growth-rate index | dimensionless |
| $\mathrm{FoM}$ | DETF figure of merit $[\sigma(w_p)\,\sigma(w_a)]^{-1}$ | dimensionless |
| $\gamma\mathrm{FoM}$ | Growth-index figure of merit $\sigma(\gamma)^{-1}$ | dimensionless |
| $e_i(a), \alpha_i$ | Dark energy principal component eigenvectors and coefficients | dimensionless |

## Data, Mocks & Tools Used

- [Dark Energy Survey (DES)](../entities/des.md) — Baseline specifications for the $4000\;\mathrm{deg}^2$ optical cluster survey ($M_{\mathrm{th}} = 10^{13.5}\,h^{-1}\,M_\odot$, $z < 1$, $\sigma_z = 0.02$).[^raw]
- [South Pole Telescope (SPT)](../entities/spt-sz.md) — Baseline specifications for the overlapping $4000\;\mathrm{deg}^2$ SZ cluster survey ($M_{\mathrm{th}} = 10^{14.2}\,h^{-1}\,M_\odot$, complete to $z = 2$).[^raw]
- [Planck](../entities/planck.md) — CMB priors adopted from the FoMSWG pre-JDEM Fisher matrix.[^raw]
- **Figure of Merit Science Working Group (FoMSWG)** (`entities/fomswg`, candidate) — Source of the 45-parameter pre-JDEM BAO+SNIa+WL+Planck Fisher matrix and principal-component framework.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Forecast optical cluster survey and photo-$z$ follow-up for SPT.
- [South Pole Telescope (SPT)](../entities/spt-sz.md) — Forecast SZ cluster survey.
- [Planck](../entities/planck.md) — CMB prior combined with clusters and pre-JDEM probes.
- [Dark Energy Task Force (DETF)](../entities/detf.md) — Defines the $(w_0, w_a)$ figure of merit and free-redshift-evolution benchmark.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Cited for $\sigma_8$ constraints from optical richness.
- [MaxBCG](../entities/maxbcg.md) — Cited for optical richness-mass scatter calibration ($\sigma_{\ln M} \sim 0.45$).
- [eROSITA](../entities/erosita.md) — Noted as an upcoming X-ray survey capable of cross-calibration with optical surveys.
- **Joint Dark Energy Mission (JDEM)** (`entities/jdem`, candidate) — Target space mission defining the "pre-JDEM" (circa 2016) ground-based baseline.
- **Blanco Cosmology Survey (BCS)** (`entities/bcs`, candidate) — Mentioned for SPT optical photo-$z$ follow-up.
- [Magellan Telescope](../entities/magellan.md) — Mentioned for SPT optical photo-$z$ follow-up.

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cluster number counts and count covariances as probes of expansion and growth.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Parameterized via $(w_0, w_a)$, pivot $w_p$, and 36-bin principal components $e_i(a)$.
- [Mass-Richness / Mass-Observable Relation](../concepts/mass-richness-relation.md) — Lognormal bias and scatter parameterizations with 16 nuisance parameters.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Self- and cross-calibration between overlapping optical and SZ cluster surveys.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Jenkins mass function integrated over mass, volume, and observable proxy.
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Complementary pre-JDEM distance probe.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak lensing component of the pre-JDEM probe combination.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Lognormal photo-$z$ errors fixed to $\sigma_z = 0.02$.
- [Projection Effects](../concepts/projection-effects.md) — Motivated the double-Gaussian scatter robustness test.
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness as a mass proxy in SDSS/MaxBCG and DES.
- [Covariance Estimation & Fisher Forecasts](../concepts/covariance-estimation.md) — Sample covariance plus shot noise of cluster counts combined via $45\times 45$ Fisher matrices.

## Limitations & Caveats

- Theoretical uncertainties in the halo mass function, galaxy bias, and photometric redshift error distributions are neglected, assuming they are independently known to a few percent.[^raw]
- Cluster selection effects are assumed to be fully captured by the bias and lognormal scatter of the mass-observable relation (though a double-Gaussian extension is tested).[^raw]
- The correlation coefficient $\rho$ between optical and SZ scatter is fixed to zero (justified over $\rho \in [-1, 0.6]$ by Cunha 2008).[^raw]
- The $4000\;\mathrm{deg}^2$ overlap area and mass thresholds ($10^{13.5}\,h^{-1}\,M_\odot$ for OPT, $10^{14.2}\,h^{-1}\,M_\odot$ for SZ) assume perfect selection and complete coverage to $z = 1$ and $z = 2$, respectively.[^raw]
- Growth-index ($\gamma$) improvements rely on a single-parameter linear growth fitting function rather than full N-body simulations of modified gravity.[^raw]

## Key Figures

- `1.pdf` — First three dark energy principal components $e_i(z)$ for the OPT+SZ cluster survey with Planck priors, comparing flat nuisance priors (solid) vs. perfectly known nuisance parameters (dashed).[^raw]
- `2a.pdf` — First three principal components for the pre-JDEM SNIa+BAO+WL+Planck combination alone (solid) vs. with OPT+SZ clusters added under flat nuisance priors (dashed).[^raw]
- `2b.pdf` — Uncertainties $\sigma(\alpha_i)$ on the $w(a)$ eigencoefficients for pre-JDEM probes alone (circles) vs. with clusters added (squares), plus the fractional improvement ratio.[^raw]
- `3a.pdf` — Relative improvement in DETF $\mathrm{FoM}/\mathrm{FoM}_0$ ($\mathrm{FoM}_0 = 116$) as a function of effective prior on $\sigma_{\ln M}$ for OPT, SZ, and OPT+SZ cluster surveys.[^raw]
- `3b.pdf` — Relative improvement in growth-index figure of merit $\gamma\mathrm{FoM}/\gamma\mathrm{FoM}_0$ as a function of effective prior on $\sigma_{\ln M}$ for OPT, SZ, and OPT+SZ cluster surveys.[^raw]

[^raw]: Cunha, Carlos (2009). "Constraining dark energy with clusters: Complementarity with other probes." 2009PhRvD..80f3532C.
