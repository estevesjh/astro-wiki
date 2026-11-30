---
type: Source
title: "KiDS+GAMA: cosmology constraints from a joint analysis of cosmic shear, galaxy-galaxy lensing, and angular clustering"
description: "Joint 3x2pt cosmological analysis combining KiDS-450 tomographic cosmic shear, KiDS-GAMA galaxy-galaxy lensing, and GAMA angular clustering via fast real-space-integrated band-power estimators, yielding S_8 = 0.800_{-0.027}^{+0.029}."
tags: ["cosmology", "cosmic-shear", "galaxy-galaxy-lensing"]
aliases: ["2018MNRAS.476.4662V", "1706.05004"]
bibcode: "2018MNRAS.476.4662V"
arxiv: "1706.05004"
doi: "10.1093/mnras/sty551"
year: 2018
first_author: "van Uitert, Edo"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:06:18Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.476.4662V"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.476.4662V"
    title: "KiDS+GAMA: cosmology constraints from a joint analysis of cosmic shear, galaxy-galaxy lensing, and angular clustering"
    author: "human:van-uitert"
    last_modified: "2018-01-01T00:00:00Z"
---

# van Uitert (2018): KiDS+GAMA: cosmology constraints from a joint analysis of cosmic shear, galaxy-galaxy lensing, and angular clustering

## Summary
This paper presents flat $\Lambda$CDM cosmological parameter constraints from a simultaneous joint analysis of three large-scale structure probes: tomographic cosmic shear from $\sim 450\;\mathrm{deg}^2$ of the Kilo Degree Survey (KiDS-450), galaxy-matter cross-correlation (galaxy-galaxy lensing) of two foreground galaxy samples from the Galaxies And Mass Assembly (GAMA) survey measured with KiDS-450 shapes, and the angular clustering auto-correlation of the same GAMA foreground galaxies in the three equatorial patches fully covered by KiDS.[^raw] Rather than combining probes at the likelihood level, the authors model all three power spectra within a single unified framework to self-calibrate systematic effects—such as galaxy bias, intrinsic alignments, baryonic feedback, and potential shifts in tomographic redshift distributions—and break parameter degeneracies.[^raw]

To compute band-power spectra rapidly and without sensitivity to survey masks, the authors extend the real-space integration formalism of Schneider et al. (2002) from cosmic shear ($P^{\rm E}$, $P^{\rm B}$) to the projected galaxy-matter power spectrum ($P^{\rm gm}$, $P^{\rm g\times}$) and angular galaxy power spectrum ($P^{\rm gg}$).[^raw] Using analytical correlation functions and $N$-body simulations tailored to KiDS, they validate both the band-power estimators over $150 < \ell < 2000$ and the full CosmoMC fitting pipeline with an analytical covariance matrix that includes super-sample covariance and partial sky overlap between KiDS-450 and GAMA.[^raw]

## Key Claims & Measurements
- **Fiducial combined $S_8$ constraint:** Combining all three probes ($P^{\rm E} + P^{\rm gm} + P^{\rm gg}$) yields $S_8 \equiv \sigma_8 \sqrt{\Omega_{\rm m}/0.3} = 0.800_{-0.027}^{+0.029}$, consistent with both Planck and the fiducial KiDS-450 cosmic shear correlation function analysis (which was in $2.3\sigma$ tension with Planck).[^raw]
- **Precision gain from probe combination:** Adding $P^{\rm gm}$ and $P^{\rm gg}$ reduces the uncertainty on $S_8$ by $26\%$ compared to using the cosmic shear power spectra $P^{\rm E}$ alone, primarily by constraining nuisance parameters up to a factor of two better.[^raw]
- **Intrinsic alignment amplitude:** The fiducial joint fit measures $A_{\rm IA} = 1.27 \pm 0.39$.[^raw] When allowing free shifts in the four tomographic source redshift bins, $A_{\rm IA}$ shifts downward to $0.89_{-0.58}^{+0.48}$ (combined) and $1.01_{-0.90}^{+1.18}$ ($P^{\rm E}$ alone), demonstrating that $A_{\rm IA}$ partly absorbs residual redshift distribution biases when shifts are fixed to zero.[^raw]
- **Tomographic redshift shift marginalisation:** Marginalising over wide priors on the mean of the four tomographic redshift distributions yields $S_8 = 0.808_{-0.035}^{+0.036}$ (combined, a $28\%$–$29\%$ increase in error) and $S_8 = 0.765 \pm 0.045$ ($P^{\rm E}$ alone).[^raw] The joint fit prefers a small negative shift in the third tomographic bin ($a3_z = -0.057_{-0.042}^{+0.012}$), while the other bins are consistent with zero ($a1_z = -0.033_{-0.050}^{+0.030}$, $a2_z = -0.022_{-0.027}^{+0.030}$, $a4_z = 0.032_{-0.019}^{+0.068}$).[^raw]
- **Unbiased multipole range and Limber validity:** The real-space-integrated band-power estimators are practically unbiased over $150 < \ell < 2000$ (with a sub-dominant integral bias correction applied to the lowest $\ell$ bin).[^raw] For angular clustering, the zeroth-order Limber approximation is accurate to $<1\%$ for $\ell > 5\chi(z_0)/\sigma_\chi$, corresponding to $\ell \gtrsim 15$ (low-$z$ sample) and $\ell \gtrsim 25$ (high-$z$ sample), well below $\ell_{\rm min} = 150$.[^raw]
- **Iterative covariance update:** Updating the analytical covariance matrix with the best-fit parameters from a first run shifts the effective galaxy bias posteriors by $\sim 1\sigma$, while changing the mean $S_8$ posterior by less than $0.5\sigma$.[^raw]
- **B-mode systematic check:** Low-level B-modes are detected in the cosmic shear signal; under the strong assumption that the unknown residual systematic generates equal E- and B-mode power, $S_8$ would shift by $0.5\sigma$ away from Planck.[^raw]

## Key Equations & Formalism
- **Weak lensing convergence power spectrum** (under the hybrid Limber and flat-sky approximations):
  $$P_{\kappa}(\ell)=\left(\frac{3H_0^2 \Omega_{\rm m}}{2c^2} \right)^2 \int_0^{\chi_{\rm H}} {\rm d}\chi \; \frac{g^2(\chi)}{a^2(\chi)} P_\delta \left(\frac{\ell+1/2}{f_K(\chi)},\chi \right)$$
  where $H_0$ is the Hubble constant, $\Omega_{\rm m}$ is the present-day matter density parameter, $c$ is the speed of light, $\chi$ is the comoving distance, $a(\chi)$ is the scale factor, $f_K(\chi)$ is the comoving angular diameter distance, $g(\chi)$ is the lensing efficiency kernel, and $P_\delta$ is the 3D matter power spectrum.[^raw]
- **Cosmic shear E-mode band-power estimator** (integrated from shear correlation functions $\xi_\pm(\theta)$ over $[\theta_{\rm min}, \theta_{\rm max}]$ with $K_+ = 0.5$):
  $$P^{\rm E}_{{\rm band},i} = \frac{2\pi}{\Delta_i} \int_{\theta_{\rm min}}^{\theta_{\rm max}} \frac{{\rm d}\theta}{\theta} \left\{ K_+ \xi_+(\theta) \left[ g_+(\ell_{i{\rm u}}\theta)- g_+(\ell_{i{\rm l}}\theta)\right] + (1-K_+) \xi_-(\theta) \left[ g_-(\ell_{i{\rm u}}\theta)- g_-(\ell_{i{\rm l}}\theta)\right] \right\}$$
  where $\Delta_i = \ln(\ell_{i{\rm u}}/\ell_{i{\rm l}})$, $g_+(x) = xJ_1(x)$, and $g_-(x) = (x - 8/x)J_1(x) - 8J_2(x)$.[^raw]
- **Projected galaxy-matter power spectrum and band-power estimator** (assuming linear deterministic galaxy bias $b$):
  $$P^{\rm gm}(\ell)= b \left(\frac{3H_0^2 \Omega_{\rm m}}{2c^2} \right) \int_0^{\chi_{\rm H}} {\rm d}\chi \; \frac{p_{\rm F}(\chi)g(\chi) }{a(\chi)f_K(\chi)} P_\delta \left( \frac{\ell+1/2}{f_K(\chi)};\chi\right)$$
  $$P^{\rm gm}_{{\rm band},i} = \frac{2\pi}{\Delta_i}\int_{\theta_{\rm min}}^{\theta_{\rm max}} \frac{{\rm d}\theta}{\theta} \gamma_{\rm t}(\theta)\left[ h(\ell_{i{\rm u}}\theta) - h(\ell_{i{\rm l}}\theta) \right]$$
  where $p_{\rm F}(\chi)$ is the foreground redshift distribution, $\gamma_{\rm t}(\theta)$ is the tangential shear, and $h(x) = -xJ_1(x) - 2J_0(x)$.[^raw]
- **Angular galaxy clustering power spectrum and band-power estimator**:
  $$P^{\rm gg}(\ell)= b^2 \int_0^{\chi_{\rm H}} {\rm d}\chi \; \frac{p^2_{\rm F}(\chi)}{f^2_K(\chi)}P_\delta \left( \frac{\ell+1/2}{f_K(\chi)};\chi\right)$$
  $$P^{\rm gg}_{{\rm band},i} = \frac{2\pi}{\Delta_i}\int_{\theta_{\rm min}}^{\theta_{\rm max}} \frac{{\rm d}\theta}{\theta} w(\theta)\left[ f(\ell_{i{\rm u}}\theta) - f(\ell_{i{\rm l}}\theta) \right]$$
  where $w(\theta)$ is the Landy-Szalay angular correlation function and $f(x) = xJ_1(x)$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Lensing amplitude parameter $\sigma_8\sqrt{\Omega_{\rm m}/0.3}$ | dimensionless |
| $P_\kappa(\ell)$ | Weak lensing convergence power spectrum | dimensionless |
| $P^{\rm E}_{{\rm band},i}$, $P^{\rm B}_{{\rm band},i}$ | Cosmic shear E- and B-mode band powers in bin $i$ | dimensionless |
| $P^{\rm gm}_{{\rm band},i}$, $P^{\rm g\times}_{{\rm band},i}$ | Galaxy-matter tangential and cross band powers | dimensionless |
| $P^{\rm gg}_{{\rm band},i}$ | Angular galaxy clustering band power | dimensionless |
| $\xi_+(\theta)$, $\xi_-(\theta)$ | Two-point shear correlation functions | dimensionless |
| $\gamma_{\rm t}(\theta)$, $\gamma_\times(\theta)$ | Tangential and cross galaxy-galaxy lensing shear | dimensionless |
| $w(\theta)$ | Angular galaxy two-point correlation function | dimensionless |
| $b$ | Effective linear, deterministic galaxy bias of foreground lenses | dimensionless |
| $A_{\rm IA}$ | Intrinsic alignment amplitude parameter | dimensionless |
| $a1_z$–$a4_z$ ($\Delta z$) | Additive shifts to the four tomographic source redshift distributions | dimensionless |
| $\ell$, $\Delta_i$ | Angular multipole and logarithmic bin width $\ln(\ell_{i{\rm u}}/\ell_{i{\rm l}})$ | dimensionless |

## Data, Mocks & Tools Used
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) (KiDS-450) — $\sim 450\;\mathrm{deg}^2$ weak lensing shape catalogues for cosmic shear and background sources in galaxy-galaxy lensing.[^raw]
- [GAMA](../entities/gama.md) — Foreground spectroscopic galaxy samples in three equatorial patches for galaxy-galaxy lensing and angular clustering.[^raw]
- [lensfit](../entities/lensfit.md) — Weak lensing shape measurement method providing galaxy ellipticities and inverse-variance weights $w$.[^raw]
- **CosmoMC** (`entities/cosmomc`, candidate) — Extended MCMC cosmological parameter estimation pipeline modelling cosmic shear, galaxy-galaxy lensing, and angular clustering simultaneously.[^raw]
- KiDS-tailored $N$-body simulations — Used to validate the band-power estimators, analytical covariance matrix, and full cosmological fitting pipeline.[^raw]

## Entities Mentioned
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Primary weak lensing survey (KiDS-450).[^raw]
- [GAMA](../entities/gama.md) — Foreground spectroscopic galaxy survey.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Primary CMB cosmology reference for $S_8$ comparison.[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — Prior cosmic shear survey showing mild tension with Planck.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Contemporary weak lensing survey compared in discussion.[^raw]
- **Deep Lens Survey (DLS)** (`entities/dls`, candidate) — Weak lensing survey compared in introduction.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — Foreground spectroscopic survey used in the parallel KiDS-450 + 2dFLenS + BOSS analysis.[^raw]
- [2dFLenS](../entities/2dflens.md) — Spectroscopic survey used in parallel KiDS-450 joint analysis and redshift cross-correlation checks.[^raw]
- [Euclid Mission](../entities/euclid.md) — Upcoming Stage-IV imaging/spectroscopic survey.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming Stage-IV imaging survey.[^raw]
- [WFIRST](../entities/wfirst.md) — Upcoming Stage-IV space-based survey.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Input imaging catalogue for GAMA.[^raw]
- [WISE](../entities/wise.md) — Complementary multiwavelength imaging over GAMA fields.[^raw]

## Concepts Covered
- [Cosmic Shear](../concepts/cosmic-shear.md) — Tomographic shear power spectra $P^{\rm E}$ and $P^{\rm B}$ integrated from $\xi_\pm(\theta)$.[^raw]
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — Galaxy-matter cross-power spectrum $P^{\rm gm}$ integrated from $\gamma_{\rm t}(\theta)$.[^raw]
- **Angular Galaxy Clustering** (`concepts/angular-galaxy-clustering`, candidate) — Angular auto-power spectrum $P^{\rm gg}$ integrated from $w(\theta)$.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Modelled via $A_{\rm IA}$, shown to partially absorb residual tomographic redshift biases when redshift shifts are fixed.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Included in the baseline nonlinear matter power spectrum model.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Four tomographic source bins tested for mean redshift shifts ($a1_z$–$a4_z$).[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Combined KiDS+GAMA $S_8 = 0.800_{-0.027}^{+0.029}$ sits between fiducial KiDS-450 and Planck, consistent with both.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Analytical covariance matrix including cross-probe terms, partial sky overlap, super-sample covariance, and iterative best-fit updates.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Discussed as a complementary probe in parallel KiDS+BOSS+2dFLenS work and future extensions.[^raw]

## Limitations & Caveats
- **Limited angular range and IBC:** The real-space band-power estimators are formally unbiased only for $\theta \in [0, \infty)$; restricting to $[\theta_{\rm min}, \theta_{\rm max}]$ introduces a small cosmology-dependent integral bias correction (IBC) in the lowest $\ell$ bin, though smaller than statistical errors.[^raw]
- **Linear deterministic galaxy bias:** The model assumes a scale-independent, deterministic effective galaxy bias ($r=1$) for the GAMA foreground samples.[^raw]
- **Limber and flat-sky approximations:** Applied to all three power spectra; while validated for $150 < \ell < 2000$ in this analysis, Limber accuracy degrades at lower $\ell$ for narrow foreground redshift kernels.[^raw]
- **Residual B-modes:** Low-level B-modes are detected in KiDS-450 cosmic shear; if the unknown underlying systematic produces equal E- and B-mode power, correcting it could shift $S_8$ by $\sim 0.5\sigma$ away from Planck.[^raw]
- **Degeneracy between $A_{\rm IA}$ and redshift shifts:** Fixing tomographic redshift shifts to zero causes $A_{\rm IA}$ to act partly as an effective nuisance parameter absorbing potential redshift calibration biases.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: van Uitert, Edo (2018). "KiDS+GAMA: cosmology constraints from a joint analysis of cosmic shear, galaxy-galaxy lensing, and angular clustering." 2018MNRAS.476.4662V.
