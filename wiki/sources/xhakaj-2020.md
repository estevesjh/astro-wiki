---
type: Source
title: "How accurately can we detect the splashback radius of dark matter haloes and its correlation with accretion rate?"
description: "Quantifies the accuracy and precision of measuring the dark matter halo splashback radius and its accretion-rate correlation using 3D density, subhalo, and weak lensing profiles in N-body simulations."
tags: ["cluster-cosmology", "splashback-radius", "weak-lensing"]
aliases: ["2020MNRAS.499.3534X", "1911.09295"]
bibcode: "2020MNRAS.499.3534X"
arxiv: "1911.09295"
doi: "10.48550/arXiv.1911.09295"
year: 2020
first_author: "Xhakaj, Enia"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:09:01Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020MNRAS.499.3534X"
sources:
  - id: "raw"
    resource: "../../raw/2020MNRAS.499.3534X"
    title: "How accurately can we detect the splashback radius of dark matter haloes and its correlation with accretion rate?"
    author: "human:xhakaj"
    last_modified: "2020-01-01T00:00:00Z"
---

# Xhakaj (2020): How accurately can we detect the splashback radius of dark matter haloes and its correlation with accretion rate?

## Summary

This paper investigates how accurately and precisely the [Splashback Radius](../concepts/splashback-radius.md) ($R_{\rm sp}$) of cluster-scale dark matter haloes can be recovered from 3D matter density ($\rho^{\rm 3D}$), 3D subhalo ($\rho^{\rm 3D}_{\rm sub}$), and projected weak lensing ($\Delta\Sigma$) profiles.[^raw] Using roughly 25,000 host haloes at $z = 0.36$ with $10^{13.8} < M_{\rm 200m} < 10^{14.1}~\mathrm{M}_\odot/h$ from the **MultiDark Planck 2 (MDPL2)** (`entities/mdpl2`, candidate) simulation—binned by mass accretion rate $\Gamma_{\rm dyn}$—the authors compare steepest-slope estimates from the parametric Diemer & Kravtsov (DK14) profile and non-parametric Savitzky-Golay (SG) filtering against direct particle-trajectory apocenter measurements from [SPARTA](../entities/sparta.md) in the **L500-Planck** (`entities/l500-planck`, candidate) simulation.[^raw]

The authors argue that in a $\Lambda\mathrm{CDM}$ universe there is no physically motivated splashback-free null model, so observational studies should focus on measurement accuracy and precision rather than model-selection detection tests.[^raw] They find that the steepest slope of $\rho^{\rm 3D}$ does not correspond to a single fixed percentile of particle apocenters: it shifts from $R^{75}_{\rm SPARTA}$ at high accretion rates ($\Gamma_{\rm dyn} > 2.5$) to $R^{87}_{\rm SPARTA}$ at low accretion rates ($\Gamma_{\rm dyn} < 2.5$) due to the emergence of a second caustic, whereas DESI Y1-like subhalo profiles consistently trace $R^{63}_{\rm SPARTA}$ across all accretion bins.[^raw] While [DES Year 1](../entities/des-y1.md) weak lensing uncertainties are too large to constrain the $R_{\rm sp}$–$\Gamma_{\rm dyn}$ correlation, forecasts for [Hyper Suprime-Cam (HSC)](../entities/hsc.md), [WFIRST](../entities/wfirst.md), [Euclid Mission](../entities/euclid.md), and [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) indicate $>5\sigma$ sensitivity assuming an ideal, zero-scatter accretion-rate tracer.[^raw]

## Key Claims & Measurements

- **Sample selection in MDPL2:** Selecting [ROCKSTAR](../entities/rockstar.md) host haloes at $z = 0.36$ in $10^{13.8} < M_{\rm 200m} < 10^{14.1}~\mathrm{M}_\odot/h$ (matching [DES Year 1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) clusters with $20 < \lambda < 100$ over $z \in [0.2, 0.55]$) and removing the 2% with negative accretion rates yields $\sim 25,000$ haloes, split into five equal-count bins ($\sim 5,000$ haloes each) with $\Gamma_{\rm dyn}$ edges $[0, 1.1, 1.8, 2.5, 3.4, 13.1]$.[^raw]
- **3D density steepest slope vs. particle dynamics:** The steepest slope of $\rho^{\rm 3D}$ matches $R^{75}_{\rm SPARTA}$ for $\Gamma_{\rm dyn} > 2.5$ and $R^{87}_{\rm SPARTA}$ for $\Gamma_{\rm dyn} < 2.5$.[^raw]
- **Second caustic bias in DK14:** DK14 fits reproduce $\rho^{\rm 3D}$ to better than 5% accuracy in general, but fail to model a second caustic at $\Gamma_{\rm dyn} < 1.1$, producing a bimodal $R_{\rm sp}$ posterior with peaks near $0.7~\mathrm{Mpc}/h$ and $1.7~\mathrm{Mpc}/h$.[^raw]
- **Subhalo profiles and DESI Y1 detectability:** Selecting subhaloes with $10^{12} < M_{\rm peak} < 10^{12.06}~\mathrm{M}_\odot/h$ over a [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) Y1 comoving volume of $0.6~(\mathrm{Gpc}/h)^3$ ($\bar{n} = 10^{-3}~\mathrm{Mpc}/h$) yields $R_{\rm sp}$ estimates from $\rho^{\rm 3D}_{\rm sub}$ that consistently match $R^{63}_{\rm SPARTA}$ and lie below $\rho^{\rm 3D}$ estimates across all accretion bins, consistent with dynamical friction drag on subhaloes exceeding 1% of the host mass.[^raw]
- **Weak lensing projection dilution:** Projection along the line of sight in $\Delta\Sigma(R)$ washes out the splashback feature relative to $\rho^{\rm 3D}$, making [DES Year 1](../entities/des-y1.md) lensing errors too large to detect the $R_{\rm sp}$–$\Gamma_{\rm dyn}$ trend (while also protecting DES Y1 $R_{\rm sp}$ constraints from $\Gamma_{\rm dyn}$ selection effects).[^raw]
- **Future weak lensing forecasts:** Assuming Gaussian covariance and a zero-scatter tracer of mass and $\Gamma_{\rm dyn}$, linear fits to $R_{\rm sp}$ vs. $\Gamma_{\rm dyn}$ yield slopes of $-0.10 \pm 0.02$ ([Hyper Suprime-Cam (HSC)](../entities/hsc.md)), $-0.11 \pm 0.02$ ([WFIRST](../entities/wfirst.md)), $-0.09 \pm 0.01$ ([Euclid Mission](../entities/euclid.md)), and $-0.09 \pm 0.01$ ([Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md)), all exceeding $5\sigma$ significance.[^raw]

## Key Equations & Formalism

- **Dynamical halo mass accretion rate** over one dynamical time:
  $$\Gamma_\mathrm{dyn} = \frac{\Delta \log M_{\rm 200b}}{\Delta \log a}$$
  where $M_{\rm 200b}$ is the halo mass within an overdensity of $200\overline{\rho}$ and $a$ is the scale factor.[^raw]
- **DK14 3D density profile** combining a truncated Einasto collapsed term and a power-law infall term:
  $$\rho(r) = \rho_s \exp\left(-\frac{2}{\alpha}\left[\left(\frac{r}{r_s}\right)^\alpha - 1\right]\right)\left[1 + \left(\frac{r}{r_t}\right)^\beta\right]^{-\gamma/\beta} + \rho_0 \left(\frac{r}{r_0}\right)^{-s_e}$$
  where $\rho_s$, $r_s$, and $\alpha$ are the Einasto scale density, scale radius, and inner slope parameter, $r_t$, $\beta$, and $\gamma$ govern the truncation sharpness and asymptotic slope, and $\rho_0$, $r_0$, $s_e$ describe the infalling profile.[^raw]
- **Stacked 3D density from the halo-matter/subhalo two-point cross-correlation:**
  $$\langle \rho(r) \rangle = \bar{\rho}_\text{m} \left(\xi(r)_\mathrm{12} + 1\right)$$
  where $\bar{\rho}_\text{m}$ is the mean matter density and $\xi(r)_\mathrm{12}$ is the two-point cross-correlation function.[^raw]
- **Projected surface mass density and excess surface mass density:**
  $$\Sigma(R) = \int^{h_\mathrm{max}}_{-h_\mathrm{max}} \rho\left(\sqrt{R^2 + h^2}\right)\,dh, \qquad \Delta\Sigma(R) = \frac{1}{\pi R^2} \int^R_0 2\pi r \Sigma(r)\,dr - \Sigma(R)$$
  where $h_{\rm max} = 10^8~\mathrm{kpc}/h$ is the line-of-sight integration limit.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $R_{\rm sp}$ | Splashback radius of a dark matter halo | $\mathrm{Mpc}/h$ (comoving) |
| $R^{\rm n}_{\rm SPARTA}$ | $n^{\rm th}$ percentile ($n \in \{50, 63, 75, 87\}$) of particle apocentric radii from SPARTA | $\mathrm{Mpc}/h$ |
| $R_{\rm DK14}$ | Radius of steepest logarithmic slope from the parametric DK14 profile fit | $\mathrm{Mpc}/h$ |
| $R_{\rm SG}$ | Radius of steepest logarithmic slope from a 4th-order Savitzky-Golay filter | $\mathrm{Mpc}/h$ |
| $\Gamma_{\rm dyn}$ | Halo mass accretion rate over one dynamical time, $\Delta \log M_{\rm 200b} / \Delta \log a$ | dimensionless |
| $M_{\rm 200m}$ | Halo mass enclosed within $200\overline{\rho}$ (bound particles in ROCKSTAR) | $\mathrm{M}_\odot/h$ |
| $M_{\rm peak}$ | Peak historical subhalo mass | $\mathrm{M}_\odot/h$ |
| $\rho^{\rm 3D}$ | Stacked 3D dark matter density profile around host haloes | $\mathrm{M}_\odot\,h^2\,\mathrm{Mpc}^{-3}$ |
| $\rho^{\rm 3D}_{\rm sub}$ | Stacked 3D subhalo density profile around host haloes | $\mathrm{Mpc}^{-3}\,h^3$ (number density) |
| $\Sigma(R)$ | Projected surface mass density along the line of sight | $\mathrm{M}_\odot\,h\,\mathrm{pc}^{-2}$ |
| $\Delta\Sigma(R)$ | Weak lensing excess surface mass density profile | $\mathrm{M}_\odot\,h\,\mathrm{pc}^{-2}$ |
| $r_t$ | Truncation radius in the DK14 transition factor $f_{\rm trans}(r)$ | $\mathrm{Mpc}/h$ |

## Data, Mocks & Tools Used

- **MultiDark Planck 2 (MDPL2)** (`entities/mdpl2`, candidate) — primary dark-matter-only $N$-body simulation ($\Omega_M = 0.307$, $\Omega_b = 0.0482$, $\sigma_8 = 0.829$, $h = 0.678$, $n_s = 0.9611$) used for host halo, subhalo, and particle profiles at $z = 0.36$.[^raw]
- **L500-Planck** (`entities/l500-planck`, candidate) — $500~\mathrm{Mpc}$ box simulation matched in $M_{\rm 200m}$ and $\Gamma_{\rm dyn}$ at $z = 0.36$ to supply particle-trajectory $R_{\rm SPARTA}$ percentiles.[^raw]
- [ROCKSTAR](../entities/rockstar.md) — halo catalog and merger trees used for host selection and $\Gamma_{\rm dyn}$ computation.[^raw]
- [SPARTA](../entities/sparta.md) — particle-trajectory tracking algorithm providing $R^{50}_{\rm SPARTA}$, $R^{63}_{\rm SPARTA}$, $R^{75}_{\rm SPARTA}$, and $R^{87}_{\rm SPARTA}$.[^raw]
- **Halotools** (`entities/halotools`, candidate) — `tpcf` and `DeltaSigma` routines used to compute stacked $\rho^{\rm 3D}$, $\rho^{\rm 3D}_{\rm sub}$, and $\Delta\Sigma(R)$.[^raw]
- [COLOSSUS](../entities/colossus.md) — Python toolkit used to evaluate and fit the DK14 model to 3D and projected profiles.[^raw]
- [DES Year 1](../entities/des-y1.md) — observational weak lensing error bars from Chang et al. (2018) used to test current survey constraining power.[^raw]

## Entities Mentioned

- **MultiDark Planck 2 (MDPL2)** (`entities/mdpl2`, candidate) — primary cosmological $N$-body simulation.
- **L500-Planck** (`entities/l500-planck`, candidate) — reference simulation with precomputed SPARTA apocenter catalogs.
- [ROCKSTAR](../entities/rockstar.md) — halo finder and merger-tree catalog.
- [SPARTA](../entities/sparta.md) — particle-orbit splashback measurement algorithm.
- **Halotools** (`entities/halotools`, candidate) — software package for correlation functions and lensing profiles.
- [COLOSSUS](../entities/colossus.md) — cosmology and halo-profile modeling toolkit.
- [Planck Collaboration / CMB](../entities/planck.md) — source of the cosmological parameters adopted in MDPL2.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 survey used in prior splashback detections.
- [redMaPPer](../entities/redmapper.md) — optical cluster finder defining the reference cluster richness/mass range ($20 < \lambda < 100$).
- [DES Year 1](../entities/des-y1.md) — source of reference weak lensing error bars around `redMaPPer` clusters.
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Y1 Bright Galaxy Sample (BGS) target volume and number density for subhalo forecasts.
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — current weak lensing survey included in $R_{\rm sp}$–$\Gamma_{\rm dyn}$ forecasts.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — future weak lensing survey included in forecasts.
- [Euclid Mission](../entities/euclid.md) — future weak lensing survey included in forecasts.
- [WFIRST](../entities/wfirst.md) — future weak lensing survey included in forecasts.

## Concepts Covered

- [Splashback Radius](../concepts/splashback-radius.md) — comparison of particle-dynamics apocenters ($R_{\rm SPARTA}$) against steepest-slope estimators ($R_{\rm DK14}$, $R_{\rm SG}$).
- [Weak Lensing Excess Surface Mass Density ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) — projected lensing profiles and survey forecast constraints on $R_{\rm sp}(\Gamma_{\rm dyn})$.
- [Halo Assembly Bias](../concepts/assembly-bias.md) — motivation for physically motivated halo boundaries beyond fixed overdensity $\Delta$.
- [Navarro-Frenk-White (NFW) Density Profile](../concepts/nfw-profile.md) — 1-halo baseline used as a splashback-free null model in prior studies.
- [Halo Model](../concepts/halo-model.md) — 1-halo/2-halo transition vs. the physical splashback caustic.
- [Line-of-Sight Projection Effects](../concepts/projection-effects.md) — smoothing of the splashback feature when projecting $\rho^{\rm 3D}$ into $\Delta\Sigma(R)$.
- [Cluster Miscentering](../concepts/miscentering.md) — observational systematic modeled in prior Bayesian DK14 fits, neglected in this idealized study.
- [Cluster Optical Richness ($\lambda$)](../concepts/cluster-richness.md) — `redMaPPer` richness range ($20 < \lambda < 100$) used to anchor the simulated halo mass bin.
- [Bayesian Inference](../concepts/bayesian-inference.md) — posterior sampling of DK14 parameters and steepest-slope distributions.
- [Covariance Estimation](../concepts/covariance-estimation.md) — jackknife simulation covariance and Gaussian survey forecasts.

## Limitations & Caveats

- **Dark-matter-only idealized setup:** The analysis uses dark-matter-only simulations without baryonic physics, assumes clusters are perfectly identified, and omits cluster-finder selection biases and [Cluster Miscentering](../concepts/miscentering.md).[^raw]
- **Idealized accretion-rate tracer:** Weak lensing forecasts for HSC, WFIRST, Euclid, and LSST assume a perfect, zero-scatter observational tracer of halo mass and $\Gamma_{\rm dyn}$, and neglect survey masks and selection effects.[^raw]
- **Gaussian covariance approximation:** Forecast lensing error bars include only Gaussian covariance terms and omit non-Gaussian covariance, slightly overestimating the predicted signal-to-noise.[^raw]
- **2% negative-accretion exclusion:** Haloes with negative $\Gamma_{\rm dyn}$ (mergers or fly-bys, 2% of the sample) are excluded from the analysis.[^raw]

## Key Figures

- `mass_distribution.pdf` — Mass accretion rate and halo mass distributions across the five $\Gamma_{\rm dyn}$ bins, showing matched mean halo masses.[^raw]
- `plot1_3d_with_slope.pdf` — Stacked 3D density profiles ($\rho^{\rm 3D}$) with jackknife errors and Savitzky-Golay logarithmic slopes, illustrating the second caustic at low $\Gamma_{\rm dyn}$.[^raw]
- `rho_best_fit_models.pdf` — Best-fit DK14 models, fractional residuals (typically $< 5\%$), and comparison of DK14 vs. SG logarithmic slopes across $\Gamma_{\rm dyn}$ bins.[^raw]
- `plot_2_ds_jn_des.pdf` — Stacked weak lensing $\Delta\Sigma$ profiles in $\Gamma_{\rm dyn}$ bins comparing MDPL2 jackknife errors with DES Y1 error bars.[^raw]
- `rsp_ds.pdf` — DK14 steepest-slope posteriors for $\Delta\Sigma$ using MDPL2 sample variance vs. DES Y1 error bars.[^raw]
- `rsp_posteriors.pdf` — DK14 steepest-slope posteriors for $\rho^{\rm 3D}$, highlighting the bimodal distribution in the lowest accretion bin ($\Gamma_{\rm dyn} < 1.1$).[^raw]
- `comparing_rsps_dprof_cc.pdf` — Comparison of $R_{\rm sp}$ from particle dynamics ($R_{\rm SPARTA}$ percentiles) against steepest-slope estimates from 3D density and 3D subhalo profiles.[^raw]
- `comparing_future_surveys.pdf` — Forecast $R_{\rm sp}$–$\Gamma_{\rm dyn}$ constraints for HSC, WFIRST, Euclid, and LSST weak lensing error bars.[^raw]

[^raw]: Xhakaj, Enia (2020). "How accurately can we detect the splashback radius of dark matter haloes and its correlation with accretion rate?." 2020MNRAS.499.3534X.
