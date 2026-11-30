---
type: Source
title: "Weak lensing mass modeling bias and the impact of miscentring"
description: "Develops a noise-independent framework using Millennium XXL dark matter-only simulations to quantify weak lensing NFW mass modeling bias and evaluates the impact of SZE, X-ray, and convergence-peak miscentring."
tags: ["weak-lensing", "mass-bias", "miscentering"]
aliases: ["2022MNRAS.509.1127S", "2105.08027"]
bibcode: "2022MNRAS.509.1127S"
arxiv: "2105.08027"
doi: "10.1093/mnras/stab3052"
year: 2022
first_author: "Sommer, Martin W."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:12:01Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022MNRAS.509.1127S"
sources:
  - id: "raw"
    resource: "../../raw/2022MNRAS.509.1127S"
    title: "Weak lensing mass modeling bias and the impact of miscentring"
    author: "human:sommer"
    last_modified: "2022-01-01T00:00:00Z"
---

# Sommer (2022): Weak lensing mass modeling bias and the impact of miscentring

## Summary

This paper develops a general, simulation-based framework for quantifying the weak lensing (WL) mass modeling bias arising when one-parameter Navarro–Frenk–White (NFW) profiles (fitting mass $M_{\Delta}$ while fixing the concentration–mass relation) are fitted to azimuthally averaged reduced shear profiles of galaxy clusters.[^raw] Using dark matter-only (DMO) halo cut-outs from the Millennium XXL (MXXL) simulation at $z = 0.25$ and a flat $\Lambda$CDM cosmology ($h = 0.73$, $\Omega_m = 0.25$, $\Omega_\Lambda = 0.75$), the author models the mass bias $b = M_{\mathrm{WL}} / M_{\mathrm{true}}$ as a log-normal distribution with mean $\mu$ and log-scatter $\sigma$ within a Bayesian framework that accounts for shape noise.[^raw]

A central finding is that when the underlying bias distribution is log-normal, its parameters $(\mu, \sigma)$ are independent of the absolute shape-noise level in the reduced shear.[^raw] Consequently, the bias distribution can be determined from noiseless (or very low-noise) simulations, reducing the statistical uncertainty to depend solely on the number of simulated halos $n$ and enabling direct modeling of mass and redshift trends without binning.[^raw] The paper also examines how the bias depends on the choice of concentration–mass relation, mass, redshift, and the inner and outer radial fitting range.[^raw]

Finally, the paper investigates cluster miscentring—defined as the projected offset from the most bound simulation particle—comparing SZE (Compton-$Y$, SPT-like) and X-ray offset distributions against centers defined by peaks in Wiener-filtered WL convergence signal-to-noise ratio (SNR) maps.[^raw] In the presence of significant miscentring, the bias distribution is no longer strictly log-normal and can produce negative mass estimates even without shape noise, leading the author to recommend decoupling the miscentring problem from the intrinsic mass-modeling bias.[^raw]

## Key Claims & Measurements

- **Noise independence of log-normal bias:** For one-parameter NFW reduced-shear fits with an underlying log-normal bias distribution, the mean $\mu = \exp(\overline{\ln b})$ and scatter $\sigma$ (standard deviation of $\ln b$) are independent of the absolute shape-noise level, allowing calibration from noiseless simulations.[^raw]
- **Sample-size scaling of bias precision:** For an ensemble of $n$ simulated halos, the statistical uncertainties on the bias estimators scale as $\delta_{\ln \mu} \approx \hat{\sigma}/\sqrt{n}$ and $\delta_\sigma \approx \hat{\sigma}/\sqrt{2n}$; with a typical scatter $\sigma \approx 0.25$ and $n = 100$ halos, $\delta_{\ln \mu} \approx 0.025$ ($\sim 2.5\%$ relative uncertainty in $\mu$), meaning $1\%$ accuracy requires hundreds of simulated halos.[^raw]
- **Survey systematic context:** While non-mass-bias WL systematics (shape measurement, lensing efficiency, member contamination) in [Euclid Mission](../entities/euclid.md) and [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) are projected at $\sim 1\%$, current direct constraints on mass-modeling bias uncertainty remain at $3\text{--}5\%$, and literature WL masses are typically underestimated by $0\text{--}10\%$ with bias decreasing toward higher masses.[^raw]
- **Failure of log-normality under miscentring:** Significant miscentring violates the log-normal bias assumption and can yield negative mass estimates even in the absence of shape noise, preventing straightforward noiseless modeling of the combined bias.[^raw]
- **Convergence-peak centering limits:** Centering on peaks in the reconstructed convergence SNR map (within a $2\,\mathrm{arcmin}$ search radius) yields a small negative bias at zero noise (cf. $\sim 5\%$ in earlier work) that rapidly turns into a positive bias of up to $50\%$ at realistic WL noise levels due to noise-peak alignment; the method is not viable below a peak $\mathrm{SNR} \approx 4$.[^raw]
- **Bootstrapping underestimates positional uncertainty:** The standard practice of bootstrapping the source galaxy sample severely underestimates the true positional uncertainty of WL convergence peaks at low SNR.[^raw]
- **Sensitivity to $c(M)$ and radial range:** Among tested concentration–mass relations, Diemer & Kravtsov (2015) with Diemer & Joyce (2019) parameters—as well as a constant $c = 4$—yields a relatively weak mass dependence of the mean bias; an intermediate inner fit radius $r_{\mathrm{min}} \approx 0.5\,\mathrm{Mpc}$ minimizes mass dependence, whereas smaller or larger $r_{\mathrm{min}}$ introduces dependencies of up to several percent.[^raw]

## Key Equations & Formalism

- **Critical surface mass density and lensing efficiency:**
  $$\Sigma_{\mathrm{crit}} = \frac{c^2}{4 \pi G} \frac{1}{D_{\mathrm{l}}\beta}, \qquad \beta = \frac{D_{\mathrm{ls}}}{D_{\mathrm{s}}} H(z_{\mathrm{s}} - z_{\mathrm{l}})$$
  where $D_{\mathrm{l}}$, $D_{\mathrm{s}}$, and $D_{\mathrm{ls}}$ are the angular diameter distances to the lens, to the source, and between lens and source, and $H(x)$ is the Heaviside step function.[^raw]
- **Reduced shear and observed ellipticity:**
  $$g(\boldsymbol{\theta}) = \frac{\gamma(\boldsymbol{\theta})}{1 - \kappa(\boldsymbol{\theta})}, \qquad \epsilon = \frac{\epsilon_{\mathrm{s}} + g}{1 + g^* \epsilon_{\mathrm{s}}}$$
  where $\gamma$ is the complex shear, $\kappa = \Sigma / \Sigma_{\mathrm{crit}}$ is the convergence, $\epsilon_{\mathrm{s}}$ is the intrinsic source ellipticity (with $\langle \epsilon_{\mathrm{s}} \rangle = 0$ so $\langle \epsilon \rangle = g$), and $g^*$ is the complex conjugate of $g$.[^raw]
- **Tangential shear profile:**
  $$\gamma_{\mathrm{t}}(r) = \bar{\kappa}(<r) - \kappa(r) = \frac{\overline{\Sigma}(<r) - \Sigma(r)}{\Sigma_{\mathrm{crit}}}$$
  relating the azimuthally averaged tangential shear at projected radius $r$ to the mean convergence $\bar{\kappa}(<r)$ and surface mass density $\overline{\Sigma}(<r)$ interior to $r$.[^raw]
- **Statistical uncertainty on log-normal bias parameters:**
  $$\delta_{\ln \mu} = \frac{\sigma}{\sqrt{n}} \approx \frac{\hat{\sigma}}{\sqrt{n}}, \qquad \delta_{\sigma} \approx \sigma \sqrt{\frac{1}{2(n-1)}} \approx \frac{\hat{\sigma}}{\sqrt{2n}}$$
  giving the precision on the mean $\mu$ and log-scatter $\sigma$ of the bias $b = M_{\mathrm{WL}} / M_{\mathrm{true}}$ estimated from $n$ simulated halos.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\Delta}$ | Spherical overdensity mass within $r_{\Delta,c}$ (typically $\Delta \in \{200, 500\}$) | $M_\odot$ or $h^{-1}M_\odot$, critical density |
| $b$ | Weak lensing mass bias ratio $M_{\mathrm{WL}} / M_{\mathrm{true}}$ | dimensionless |
| $\mu$ | Mean (expectation value) of the log-normal bias distribution | dimensionless |
| $\sigma$ | Standard deviation of $\ln b$ in the log-normal bias distribution | dimensionless |
| $\kappa(\boldsymbol{\theta})$ | Weak lensing convergence $\Sigma(\boldsymbol{\theta}) / \Sigma_{\mathrm{crit}}$ | dimensionless |
| $\Sigma_{\mathrm{crit}}$ | Critical surface mass density for lensing | $M_\odot\,\mathrm{Mpc}^{-2}$ |
| $\gamma_{\mathrm{t}}(r)$ | Tangential shear at projected radius $r$ | dimensionless |
| $g(\boldsymbol{\theta})$ | Complex reduced shear $\gamma / (1 - \kappa)$ | dimensionless |
| $\epsilon, \epsilon_{\mathrm{s}}$ | Observed and intrinsic complex source galaxy ellipticities | dimensionless |
| $\beta$ | Lensing efficiency $D_{\mathrm{ls}} / D_{\mathrm{s}} \, H(z_{\mathrm{s}} - z_{\mathrm{l}})$ | dimensionless |
| $c$ | Halo concentration parameter (also speed of light in $\Sigma_{\mathrm{crit}}$) | dimensionless |
| $r_{\mathrm{min}}$ | Inner projected radial cut of the reduced-shear fit | $\mathrm{Mpc}$ |

## Data, Mocks & Tools Used

- [Millennium / Millennium-XXL simulations](../entities/millennium.md) — Primary DMO $N$-body simulation suite providing massive halo cut-outs (e.g., at $z = 0.25$) for mock reduced-shear profile generation and Wiener-filtered convergence reconstructions.[^raw]
- [OWLS / cosmo-OWLS](../entities/owls.md) — Referenced from prior literature (Le Brun et al. 2014; Lee et al. 2018) for comparing baryonic vs. DMO weak lensing mass biases.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Reference for Compton-$Y$ SZE cluster center proxies and miscentring distributions.[^raw]

## Entities Mentioned

- [Millennium / Millennium-XXL simulations](../entities/millennium.md) — DMO simulation used for mock WL halo cut-outs and bias calibration.[^raw]
- [Euclid Mission](../entities/euclid.md) — Upcoming Stage-IV survey requiring $\sim 1\%$ mass calibration accuracy.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming Stage-IV survey requiring $\sim 1\%$ mass calibration accuracy.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZE survey context for Compton-$Y$ miscentring distributions.[^raw]
- [OWLS / cosmo-OWLS](../entities/owls.md) — Hydrodynamical simulation suite cited for DMO vs. baryonic mass bias comparisons.[^raw]

## Concepts Covered

- [Weak Lensing Shear & Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Core formalism ($\Sigma_{\mathrm{crit}}$, $\kappa$, $\gamma_{\mathrm{t}}$, $g$) and parametric NFW mass fitting.[^raw]
- [Miscentering](../concepts/miscentering.md) — Projected offset from the most bound particle for SZE, X-ray, and convergence-peak centers, and its breakdown of log-normality.[^raw]
- [Navarro–Frenk–White (NFW) density profile](../concepts/nfw-profile.md) — One-parameter radial mass profile used to fit reduced shear profiles.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for percent-level WL mass calibration in cluster abundance constraints.[^raw]
- [Mass-Observable Scaling Relations](../concepts/mass-richness-relation.md) — Impact of WL mass bias uncertainties on calibrating mass–observable relations.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Correlated and uncorrelated LSS along the line of sight (integrated over $\sim 200\,h^{-1}\,\mathrm{Mpc}$).[^raw]
- [Halo Model](../concepts/halo-model.md) — Outer radial fit limits chosen to keep the two-halo term negligible.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Role of AGN feedback and overcooling in DMO vs. hydrodynamical mass bias and concentration differences.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Bayesian framework for inferring $(\mu, \sigma)$ in the presence of shape noise.[^raw]

## Limitations & Caveats

- **Dark matter-only (DMO) simulations:** Baryonic physics (which increases halo sphericity and concentration and is required to self-consistently derive Compton-$Y$ and X-ray center proxies) is deferred to future work.[^raw]
- **One-parameter NFW assumption:** Concentration is fixed via an assumed $c(M)$ relation rather than fitted simultaneously, making the recovered bias sensitive to the chosen $c(M)$ prescription.[^raw]
- **Two-halo term excluded:** The outer fitting radius is restricted so that neighboring-halo (two-halo) contributions remain negligible.[^raw]
- **Breakdowns under miscentring:** Because miscentring violates log-normality and can produce negative mass estimates, the noise-independent log-normal framework cannot directly absorb strong miscentring distributions.[^raw]
- **Noise sensitivity of convergence centers:** Convergence-peak centering is strongly sensitive to the shear noise level and requires careful matching of noise and mass properties between observations and simulations, failing below peak $\mathrm{SNR} \approx 4$.[^raw]

## Key Figures

- `biashisto.SZ.200.pdf` — Weak lensing mass bias distribution for $M_{200}$ under SZE miscentring.[^raw]
- `biashisto.SZ.500.pdf` — Weak lensing mass bias distribution for $M_{500}$ under SZE miscentring.[^raw]
- `biashisto.X.200.pdf` — Weak lensing mass bias distribution for $M_{200}$ under X-ray miscentring.[^raw]
- `biashisto.X.500.pdf` — Weak lensing mass bias distribution for $M_{500}$ under X-ray miscentring.[^raw]
- `bk11_vs_mxxl_m200_bias.pdf` — Comparison of $M_{200}$ mass bias between Becker & Kravtsov (2011) and MXXL simulations.[^raw]
- `bk11_vs_mxxl_m500_bias.pdf` — Comparison of $M_{500}$ mass bias between Becker & Kravtsov (2011) and MXXL simulations.[^raw]
- `cmrelations.200.pdf` — Impact of concentration–mass relation choice on $M_{200}$ mass bias.[^raw]
- `cmrelations.500.pdf` — Impact of concentration–mass relation choice on $M_{500}$ mass bias.[^raw]
- `innerradius.200.pdf` — Dependence of $M_{200}$ mass bias on the inner fit radius $r_{\mathrm{min}}$.[^raw]
- `innerradius.500.pdf` — Dependence of $M_{500}$ mass bias on the inner fit radius $r_{\mathrm{min}}$.[^raw]
- `isitlognormal.200.pdf` — Test of the log-normality assumption for the $M_{200}$ bias distribution.[^raw]
- `isitlognormal.500.pdf` — Test of the log-normality assumption for the $M_{500}$ bias distribution.[^raw]
- `miscentr.relative.murel.200.pdf` — Relative change in mean $M_{200}$ bias $\mu$ due to miscentring.[^raw]
- `miscentr.relative.murel.500.pdf` — Relative change in mean $M_{500}$ bias $\mu$ due to miscentring.[^raw]
- `miscentr.relative.sigmarel.200.pdf` — Relative change in $M_{200}$ bias scatter $\sigma$ due to miscentring.[^raw]

[^raw]: Sommer, Martin W. (2022). "Weak lensing mass modeling bias and the impact of miscentring." 2022MNRAS.509.1127S.
