---
type: Source
title: "How well can we determine cluster mass profiles from weak lensing?"
description: "Quantifies how uncorrelated distant large-scale structure along the line of sight degrades NFW mass and concentration constraints from cluster weak lensing."
tags: ["weak-lensing", "cluster-mass-profiles", "large-scale-structure"]
aliases: ["2003MNRAS.339.1155H", "0208351"]
bibcode: "2003MNRAS.339.1155H"
arxiv: "0208351"
doi: ""
year: 2003
first_author: "Henk Hoekstra"
journal: "MNRAS"
data_tier: "full-md"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:56:47Z }
resource: "https://ui.adsabs.harvard.edu/abs/2003MNRAS.339.1155H"
sources:
  - id: "raw"
    resource: "../../raw/2003MNRAS.339.1155H"
    title: "How well can we determine cluster mass profiles from weak lensing?"
    author: "human:hoekstra"
    last_modified: "2003-01-01T00:00:00Z"
---

# Henk Hoekstra (2003): How well can we determine cluster mass profiles from weak lensing?

## Summary
Weak gravitational lensing offers a direct, dynamically unbiased probe of galaxy cluster mass distributions out to large radii, where it can in principle test predictions of dissipationless cold dark matter collapse such as the Navarro–Frenk–White (NFW) density profile.[^raw] However, because weak lensing is sensitive to all matter along the line of sight, uncorrelated distant large-scale structure (LSS) introduces an additional correlated noise component to the measured tangential shear profile.[^raw] Extending the analytic aperture-mass formalism of Hoekstra (2001), this paper models the annulus-averaged tangential shear $\langle \gamma_T \rangle(\theta_1, \theta_2)$ as a compensated aperture mass statistic $M_{\rm ap}$ and computes both the variance $\sigma_{\rm LSS}^2$ and the bin-to-bin cross-correlation coefficient $r(\theta; \theta - \vartheta)$ induced by the non-linear matter power spectrum.[^raw]

Using 1000 simulated tangential shear realisations that combine uncorrelated shape noise ($\sigma_\epsilon = 0.25$, $\bar{n} = 30\ \mathrm{arcmin}^{-2}$) with correlated LSS noise, the author fits two-parameter NFW profiles ($M_{200}$ and concentration $c$) at radii $\theta > 30''$ across clusters of different masses and redshifts.[^raw] While distant LSS does not bias the ensemble-average mass or concentration ($\langle M_{\rm LSS} \rangle = 0$), it alters the best-fit parameters of individual clusters and acts as a dominant source of uncertainty at large angular radii.[^raw] Consequently, true $1\sigma$ uncertainties on $M_{200}$ and $c$ are roughly twice as large as shape-noise-only estimates, with optimal constraints achieved at intermediate cluster redshifts ($z \sim 0.3$) and maximum fitted radii of $\theta_{\max} \approx 10$–$15\ \mathrm{arcmin}$.[^raw]

## Key Claims & Measurements
- **Error-budget inflation:** True $1\sigma$ uncertainties in NFW $M_{200}$ and concentration $c$ are $\sim 2$ times larger than expected when only intrinsic galaxy ellipticities (shape noise) are included, even for massive clusters ($M_{200} = 2 \times 10^{15}\,h^{-1}\,M_\odot$).[^raw]
- **Optimal radial fitting range:** For a cluster at $z = 0.3$, optimal constraints are obtained when the tangential shear profile is fitted out to $\theta_{\max} \approx 10$–$15\ \mathrm{arcmin}$; measurements at larger radii ($> 15\ \mathrm{arcmin}$) do not improve parameter accuracy because LSS noise is strongly correlated across large-scale bins.[^raw]
- **Optimal cluster redshift:** For $M_{200} = 10^{15}\,h^{-1}\,M_\odot$ and $\theta_{\max} = 15\ \mathrm{arcmin}$ (with $20 < R < 26$ sources), the optimal redshift is $z \sim 0.3$ for $M_{200}$ and $z = 0.1$–$0.3$ for $c$; LSS noise rises rapidly at low $z$, while uncertainty in $c$ grows large at high $z$.[^raw]
- **Individual-cluster realisation bias:** In an example realisation at $z = 0.3$ with input $M_{200} = 10^{15}\,h^{-1}\,M_\odot$ and $c = 4.6$, LSS alone (without shape noise) shifts the best-fit NFW parameters to $M_{200} = 8.7 \times 10^{14}\,M_\odot$, $c = 5.1$ when fitted out to $15\ \mathrm{arcmin}$, and $M_{200} = 7.4 \times 10^{14}\,M_\odot$, $c = 5.5$ when fitted out to $30\ \mathrm{arcmin}$, though the ensemble average over many clusters remains unbiased.[^raw]
- **Deeper observations tradeoff:** Going to fainter source magnitudes ($20 < R < 26$ vs. $20 < R < 24$) increases the cluster lensing signal and reduces shape noise, but also increases $\tilde{\sigma}_{\rm LSS}(\theta)$, yielding only a marginal net gain in accuracy.[^raw]
- **Comparison with substructure:** Distant LSS dominates over internal cluster substructure, which King, Schneider & Springel (2001) found increases parameter errors by only $\sim 3\%$ ($\sim 10\%$ when doubled).[^raw]

## Key Equations & Formalism
- **Observed tangential shear decomposition:**
  $$\langle \gamma_T \rangle_{\rm obs} = \langle \gamma_T \rangle_{\rm cluster} + \langle \gamma_T \rangle_{\rm LSS}$$
  where $\langle M_{\rm LSS} \rangle = 0$ for uncorrelated distant LSS.[^raw]
- **Total measurement variance per radial bin:**
  $$\sigma_{\rm obs}^2 = \sigma_{\rm gal}^2 + \sigma_{\rm LSS}^2, \qquad \sigma_{\rm gal}^2 = \frac{\sigma_\epsilon^2}{\pi(\theta_2^2 - \theta_1^2)\bar{n}}$$
  where $\sigma_\epsilon = 0.25$ is the intrinsic ellipticity dispersion and $\bar{n} = 30\ \mathrm{arcmin}^{-2}$ is the adopted effective background galaxy number density.[^raw]
- **LSS variance in an annulus:**
  $$\sigma_{\rm LSS}^2(\theta_1, \theta_2) = 2\pi \int_0^\infty dl\, l\, P_\kappa(l)\, g^2(l, \theta_1, \theta_2)$$
  with effective convergence power spectrum
  $$P_\kappa(l) = \frac{9 H_0^4 \Omega_m^2}{4 c^4} \int_0^{w_H} dw \left(\frac{\bar{W}(w)}{a(w)}\right)^2 P_\delta\left(\frac{l}{f_K(w)}; w\right)$$
  where $w$ is the radial coordinate, $a(w)$ is the scale factor, $f_K(w)$ is the comoving angular diameter distance, $\bar{W}(w)$ is the source-averaged $D_{ls}/D_s$ ratio, $P_\delta$ is the non-linear matter power spectrum, and $g(l, \theta_1, \theta_2)$ is the Hankel transform of the aperture filter $U(\phi)$ (approximated by $J_2(l\theta)/(2\pi)$ for thin annuli $\delta\theta = 0'.5$).[^raw]
- **NFW density profile:**
  $$\rho(r) = \frac{\delta_c \rho_c}{(r/r_s)(1 + r/r_s)^2}, \qquad \delta_c = \frac{200}{3}\frac{c^3}{\ln(1+c) - c/(1+c)}, \qquad M_{200} = \frac{800\pi}{3}\rho_c r_{200}^3$$
  where $\rho_c$ is the critical density at the cluster redshift, $r_s = r_{200}/c$ is the scale radius, and $c$ is the concentration parameter.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\gamma_T$ | Tangential gravitational lensing shear | dimensionless |
| $g_T$ | Observed tangential distortion, $\gamma_T / (1 - \kappa)$ | dimensionless |
| $\kappa$ | Lensing convergence | dimensionless |
| $M_{\rm ap}(\theta)$ | Aperture mass statistic within angular radius $\theta$ | dimensionless |
| $\sigma_{\rm LSS}$ | RMS uncertainty in $\langle \gamma_T \rangle$ from distant LSS | dimensionless |
| $\sigma_{\rm gal}$ | RMS uncertainty in $\langle \gamma_T \rangle$ from intrinsic galaxy shapes | dimensionless |
| $\sigma_\epsilon$ | Dispersion in intrinsic source ellipticities | dimensionless (adopted $0.25$) |
| $\bar{n}$ | Effective surface number density of source galaxies | $\mathrm{arcmin}^{-2}$ (adopted $30\ \mathrm{arcmin}^{-2}$) |
| $P_\kappa(l)$ | Effective projected convergence power spectrum | dimensionless |
| $\Sigma_c$ | Critical surface mass density | physical surface density |
| $M_{200}$ | Halo mass enclosed within $r_{200}$ (mean density $200\rho_c$) | $h^{-1}\,M_\odot$ |
| $c$ | NFW concentration parameter ($r_{200}/r_s$) | dimensionless |
| $r_s$ | NFW scale radius | $h^{-1}\,\mathrm{Mpc}$ |

## Data, Mocks & Tools Used
- [Hubble Space Telescope](../entities/hst.md) — Hubble Deep Fields photometric redshift distributions (via Hoekstra 2001) used to model source redshift distributions for $20 < R < 26$ and $20 < R < 24$, and deep imaging motivation for $\sigma_\epsilon = 0.25$.[^raw]
- **CHARDEN** (`entities/charden`, candidate) — Routine by Julio Navarro used to compute $\delta_c$ and $c$ from $M_{200}$.[^raw]
- **Simulated tangential shear profiles** — 1000 Monte Carlo realisations per configuration combining an analytic NFW tangential shear profile, uncorrelated Gaussian shape noise, and correlated LSS noise generated by convolving unit Gaussian white noise with a smoothing kernel $K(\theta - \vartheta)$.[^raw]

## Entities Mentioned
- [Hubble Space Telescope](../entities/hst.md) — Source of Hubble Deep Fields photometric redshift distributions and deep space-based ellipticity dispersion benchmarks.[^raw]
- **CHARDEN** (`entities/charden`, candidate) — Software routine for NFW $c(M_{200})$ and $\delta_c$ evaluation.[^raw]
- **IMACS** (`entities/imacs`, candidate) — Multi-object spectrograph noted for follow-up dynamical studies of intermediate-redshift clusters.[^raw]

## Concepts Covered
- [Navarro-Frenk-White (NFW) Density Profile](../concepts/nfw-profile.md) — Primary two-parameter ($M_{200}$, $c$) halo profile tested against simulated weak-lensing tangential shear profiles.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Uncorrelated distant large-scale structure along the line of sight acting as a major correlated noise source in cluster lensing.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Treated here via the annulus-averaged tangential shear $\langle \gamma_T \rangle(\theta_1, \theta_2)$ and compensated aperture mass statistic.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Analytic calculation of the LSS cross-correlation coefficient $r(\theta; \theta - \vartheta)$ across radial bins.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF anisotropy, seeing, circularization, and camera shear corrections required at large radii where the cluster shear is low.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Source redshift distribution $p_w(w)$ calibrated from Hubble Deep Fields photometric redshifts.[^raw]

## Limitations & Caveats
- The skewness of the aperture mass $M_{\rm ap}$ distribution caused by non-linear gravitational evolution is neglected; LSS noise is assumed to be Gaussian.[^raw]
- Calculations adopt the weak-lensing approximation $\gamma_T \approx g_T = \gamma_T / (1 - \kappa)$ ($\kappa \ll 1$).[^raw]
- Local large-scale structure (e.g., filaments connected to the cluster) and cluster core substructure are not included in the simulated profiles; fits are restricted to $\theta > 30''$ to mitigate core substructure and cluster-member contamination.[^raw]
- The provided text terminates at the opening line of Section 5 (Conclusions), so any concluding remarks beyond the start of Section 5 are not captured.[^raw]

## Key Figures
- `fig_01.jpg` — The squared filter function $g^2(l, \theta_1, \theta_2)$ versus $l$ for $\theta_1 = 15'$ and $\theta_2 = 15'.5$, illustrating its slow $\propto 1/l$ decline.[^raw]
- `fig_02.jpg` — Dispersion $\tilde{\sigma}_{\rm LSS}(\theta)$ in the averaged tangential shear from distant LSS for $20 < R < 26$ (solid) and $20 < R < 24$ (dashed) sources.[^raw]
- `fig_03.jpg` — LSS cross-correlation coefficient $r$ as a function of angular separation for $\theta = 15'$ (solid), $\theta = 10'$ (dotted), and $\theta = 5'$ (dashed), showing strong bin-to-bin correlations at large radii.[^raw]
- `fig_04.jpg` — Comparison of the tangential shear profile for an NFW cluster ($M_{200} = 10^{15}\,h^{-1}\,M_\odot$, $z = 0.3$, solid) and a matched SIS model (dashed) for $20 < R < 26$ sources.[^raw]
- `fig_05.jpg` — Single simulated realisation of the tangential shear profile (panel a) and its residual from the input NFW model (panel b) for a $z = 0.3$, $M_{200} = 10^{15}\,h^{-1}\,M_\odot$ cluster.[^raw]
- `fig_06.jpg` — $1\sigma$ uncertainties on $M_{200}$ (upper panels) and $c$ (lower panels) versus maximum fitted radius $\theta_{\max}$ at $z = 0.3$ for $M_{200} = 0.5, 1, 2 \times 10^{15}\,h^{-1}\,M_\odot$, separating shape noise, LSS noise, and total error.[^raw]
- `fig_07.jpg` — $1\sigma$ uncertainties on $M_{200}$ (panel a) and $c$ (panel b) as a function of cluster redshift ($0.05 \le z \le 0.7$) for $M_{200} = 10^{15}\,h^{-1}\,M_\odot$ and $\theta_{\max} = 15'$.[^raw]

[^raw]: Henk Hoekstra (2003). "How well can we determine cluster mass profiles from weak lensing?." 2003MNRAS.339.1155H.
