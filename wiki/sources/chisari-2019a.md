---
type: Source
title: "Modelling baryonic feedback for survey cosmology"
description: "A review of state-of-the-art numerical simulations, halo models, baryonification, PCA, and machine-learning methods for modelling baryonic feedback on the matter power spectrum in next-generation weak-lensing surveys."
tags: ["cosmology", "baryonic-feedback", "weak-lensing"]
aliases: ["2019OJAp....2E...4C", "1905.06082"]
bibcode: "2019OJAp....2E...4C"
arxiv: "1905.06082"
doi: "10.21105/astro.1905.06082"
year: 2019
first_author: "Chisari, Nora Elisa"
journal: "OJAp"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:07:39Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019OJAp....2E...4C"
sources:
  - id: "raw"
    resource: "../../raw/2019OJAp....2E...4C"
    title: "Modelling baryonic feedback for survey cosmology"
    author: "human:chisari"
    last_modified: "2019-01-01T00:00:00Z"
---

# Chisari (2019): Modelling baryonic feedback for survey cosmology

## Summary

Next-generation cosmological surveys—including **LSST**, *Euclid*, and *WFIRST*—will probe the matter distribution across $0 < z < 3$ using two-point correlations of galaxy shapes and positions to constrain dark energy, neutrino masses, and primordial non-Gaussianity.[^raw] Extracting this cosmological information requires pushing into non-linear physical scales under $10\,\mathrm{Mpc}$, where astrophysical processes such as star formation and Active Galactic Nuclei (AGN) feedback alter the amplitude and scale dependence of the matter power spectrum $P(k,z)$ well beyond the $\sim 1\%$ accuracy threshold needed by future experiments.[^raw]

Arising from a November 2018 workshop at the University of Oxford, this review summarizes the state of the art in modelling baryonic feedback for weak-lensing cosmology and outlines recommendations for the coming decade.[^raw] It evaluates two primary mitigation strategies used in current surveys—stringent scale cuts versus explicit modelling via `HMCode`, multiplicative hydrodynamical ratios, baryonification, or Principal Component Analysis (PCA)—and surveys cosmological hydrodynamical simulation suites alongside emerging deep-learning and baryonic-emulator approaches.[^raw]

The review concludes that while baryonic effects are currently sub-dominant at the $\sim 0.5\sigma$ level in cosmic shear analyses, future wide and deep surveys will require sub-per cent precision on baryonic feedback to avoid severe biases in $w_0$, $w_a$, and $\Sigma m_\nu$.[^raw] It recommends developing halo-model and baryonification frameworks in parallel, running dedicated lower-resolution simulation suites to span sub-grid parameter space, and incorporating external gas and stellar mass fraction priors down to $10^{13}\,M_\odot$ from X-ray and Sunyaev–Zel'dovich (SZ) observations such as eROSITA and the Simons Observatory while avoiding circularity.[^raw]

## Key Claims & Measurements

- **Required power spectrum accuracy:** Future experiments require the matter power spectrum $P(k)$ to be modelled to $\Delta P / P \sim 1\%$ precision out to $k_{\rm max} = 2\pi/\lambda_{\rm max} \simeq 10\,h\,\mathrm{Mpc}^{-1}$ or larger.[^raw]
- **Target cosmological precisions:** Next-generation surveys aim to measure the dark energy equation of state to $1\%$ precision, the sum of neutrino masses $\Sigma m_\nu$ to order $15\,\mathrm{meV}$, and primordial non-Gaussianity $f_{\rm NL}$ to order $\mathcal{O}(1)$.[^raw]
- **Parameter bias from ignoring baryons:** A Fisher forecast over $0 < z < 3$ assuming baryonic effects at the upper limit of the $1\sigma$ scatter across hydrodynamical simulations shows significant cosmological parameter biases in $w_0$, $w_a$, and $\Sigma m_\nu$ even at $k_{\rm max} = 0.3\,\mathrm{Mpc}^{-1}$.[^raw]
- **Impact on current KiDS + VIKING $S_8$ constraints:** Varying the baryonic feedback amplitude between no feedback and strong AGN feedback degrades the $S_8$ uncertainty by $12\%$ and shifts the posterior mean upward by $0.5\sigma$; adding uncertainty in halo "bloating" across the full range of multiple simulation suites increases the $S_8$ uncertainty by another $15\%$ with a $< 0.1\sigma$ shift in the posterior mean.[^raw]
- **Tentative preference for feedback in current data:** Combining KiDS $\times$ (2dFLenS + BOSS) cosmic shear, galaxy-galaxy lensing, and redshift-space galaxy clustering yields a preference away from "no feedback" at the $95\%$ confidence level, peaking at strong feedback (though not yet statistically significant), consistent with DLS + *Planck* results.[^raw]
- **Coupling with neutrinos and modified gravity:** Within the halo model framework, baryonic feedback can be treated independently of massive neutrinos and modified gravity, whereas massive neutrinos and modified gravity cannot be treated independently of each other (exhibiting $\sim 5\%$ biases for $k > 0.5\,h\,\mathrm{Mpc}^{-1}$).[^raw]
- **Current $N$-body emulator benchmark:** Existing $N$-body power spectrum emulators achieve $4\%$ accuracy for $k \le 5\,\mathrm{Mpc}^{-1}$ and $0 \le z \le 2$ using $36$ simulated outputs (in Lawrence et al. 2017), providing a template for future baryonic hydro-emulators if cosmology–baryon coupling is small.[^raw]
- **Observational prior mass scale:** Constraining gas and stellar mass fractions and profiles for baryonification and simulation calibration requires observations down to at least $10^{13}\,M_\odot$, whereas current X-ray and SZ gas-fraction estimates are generally limited to $\ge 10^{14}\,M_\odot$.[^raw]

## Key Equations & Formalism

- **Three-dimensional matter power spectrum definition:**
  $$\langle \delta^*_{\rm M}(\mathbf{k}') \delta_{\rm M}(\mathbf{k}) \rangle = (2\pi)^3 P(k) \delta_D^{(3)}(\mathbf{k}' - \mathbf{k})$$
  where $\delta_{\rm M}(t, \mathbf{x})$ is the inhomogeneous matter density contrast, $\langle \cdots \rangle$ denotes an ensemble average, and $\delta_D^{(3)}$ is the three-dimensional Dirac delta function.[^raw]
- **Maximum wavenumber and minimum wavelength relation:**
  $$k_{\rm max} = \frac{2\pi}{\lambda_{\rm max}}$$
  relating the maximum wavenumber $k_{\rm max}$ to the smallest physical wavelength $\lambda_{\rm max}$ included in an analysis.[^raw]
- **Multiplicative hydrodynamical power-spectrum modification:**
  $$A \times \frac{P_{\mathrm{hydro}}(k)}{P_{\mathrm{DM}}(k)}$$
  where $P_{\mathrm{hydro}}(k)$ is the matter power spectrum from a hydrodynamical simulation, $P_{\mathrm{DM}}(k)$ is the corresponding gravity-only power spectrum from the same initial conditions, and $A$ is a free feedback amplitude parameter.[^raw]
- **Weak-lensing amplitude parameter $S_8$:**
  $$S_8 = \sigma_8 \sqrt{\frac{\Omega_{\rm m}}{0.3}}$$
  where $\sigma_8$ is the amplitude of linear matter fluctuations and $\Omega_{\rm m}$ is the matter density parameter.[^raw]
- **Time-varying dark energy equation of state:**
  $$w = w_0 + w_a(1 - a)$$
  where $a$ is the cosmic scale factor and $w_0, w_a$ are the dark energy equation-of-state parameters.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $P(k, z)$ | Three-dimensional matter power spectrum | $\mathrm{Mpc}^3$ or $(h^{-1}\,\mathrm{Mpc})^3$ |
| $\delta_{\rm M}(t, \mathbf{x})$ | Inhomogeneous matter density contrast | dimensionless |
| $k_{\rm max}$ | Maximum wavenumber probed in an analysis | $h\,\mathrm{Mpc}^{-1}$ or $\mathrm{Mpc}^{-1}$ |
| $\lambda_{\rm max}$ | Minimum physical wavelength probed | $\mathrm{Mpc}$ |
| $S_8$ | Weak-lensing clustering amplitude $\sigma_8 \sqrt{\Omega_{\rm m}/0.3}$ | dimensionless |
| $\sigma_8$ | Linear matter fluctuation amplitude in $8\,h^{-1}\,\mathrm{Mpc}$ spheres | dimensionless |
| $\Omega_{\rm m}$ | Present-day cosmic matter density parameter | dimensionless |
| $w_0, w_a$ | Dark energy equation-of-state parameters | dimensionless |
| $\Sigma m_\nu$ | Sum of neutrino masses | $\mathrm{meV}$ |
| $f_{\rm NL}$ | Primordial non-Gaussianity parameter | dimensionless |
| $P_{\mathrm{hydro}}(k) / P_{\mathrm{DM}}(k)$ | Ratio of hydrodynamical to dark-matter-only power spectra | dimensionless |
| $A$ | Free amplitude scaling the baryonic power-spectrum ratio | dimensionless |

## Data, Mocks & Tools Used

- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — cosmic shear and combined-probe (with VIKING, 2dFLenS, and [BOSS / eBOSS](../entities/boss.md)) constraints on $S_8$ and feedback amplitude.[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — weak-lensing analyses marginalizing over `HMCode` baryonic feedback parameters.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — weak-lensing survey using `HMCode` baryonic feedback marginalization.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB priors combined with Deep Lens Survey (DLS) galaxy clustering and galaxy-galaxy lensing.[^raw]
- [OWLS](../entities/owls.md) — hydrodynamical simulation suite used to calibrate `HMCode` baryonic feedback parameters.[^raw]
- [BAHAMAS simulations](../entities/bahamas.md) — hydrodynamical simulations calibrated to observed gas and stellar fractions.[^raw]
- [Illustris](../entities/illustris.md) and [EAGLE simulations](../entities/eagle.md) — hydrodynamical simulations used in PCA baryonic basis extensions.[^raw]

## Entities Mentioned

- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — upcoming Stage-IV optical weak-lensing and clustering survey.[^raw]
- [Euclid Mission](../entities/euclid.md) — upcoming space-based optical/IR weak-lensing and clustering survey.[^raw]
- [WFIRST](../entities/wfirst.md) — upcoming space-based IR weak-lensing survey.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — Stage-III weak-lensing survey.[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — optical weak-lensing survey.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — deep optical weak-lensing survey.[^raw]
- [BOSS / eBOSS](../entities/boss.md) — spectroscopic galaxy clustering survey combined with KiDS and 2dFLenS.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB survey used in joint constraints and scale-cut analyses.[^raw]
- [SRG/eROSITA](../entities/erosita.md) — future X-ray survey expected to constrain group/cluster gas fractions and cross-correlations.[^raw]
- [Simons Observatory](../entities/simons-observatory.md) — future CMB/SZ experiment expected to constrain baryons via SZ observations and cross-correlations.[^raw]
- [OWLS](../entities/owls.md) — hydrodynamical simulation suite.[^raw]
- [BAHAMAS simulations](../entities/bahamas.md) — hydrodynamical simulation suite.[^raw]
- [Illustris](../entities/illustris.md) — hydrodynamical simulation suite.[^raw]
- [EAGLE simulations](../entities/eagle.md) — hydrodynamical simulation suite.[^raw]

## Concepts Covered

- [Baryonic Feedback](../concepts/baryonic-feedback.md) — central topic: AGN and stellar feedback effects on $P(k,z)$ and mitigation strategies.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — primary weak-lensing observable impacted by non-linear baryonic suppression.[^raw]
- [Halo Model](../concepts/halo-model.md) — framework (`HMCode` and three-component baryonic halo models) for modelling baryonic effects on $P(k)$.[^raw]
- [S_8 Tension](../concepts/s8-tension.md) — degeneracy between $S_8 = \sigma_8\sqrt{\Omega_{\rm m}/0.3}$ and baryonic feedback amplitude.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — $w_0, w_a$ parameter biases and Fisher information gains as a function of $k_{\rm max}$.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — systematic uncertainty in X-ray/SZ mass-observable relations used to calibrate baryonification.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — general mass-observable relation challenge for group/cluster gas-fraction priors.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — spectroscopic clustering combined with cosmic shear and galaxy-galaxy lensing in KiDS $\times$ (2dFLenS + BOSS).[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Fisher forecasts for parameter biases/uncertainties and multi-probe covariance requirements.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC marginalization over baryonic feedback nuisance parameters and priors.[^raw]

## Limitations & Caveats

- **Redshift evolution uncertainty:** There is currently little consensus among hydrodynamical simulations on the redshift evolution of baryonic feedback, limiting attempts to break degeneracies with structure growth using $z$-dependence.[^raw]
- **Halo-model assumptions:** Current halo-model parameterizations assume haloes are linearly biased with respect to the matter field and require modifications at higher precision to capture gas cooling and star formation at halo centres.[^raw]
- **Baryonification and cosmology dependence:** The fitting function in Schneider & Teyssier (2015) has not been thoroughly tested for next-generation surveys, and the potential dependence of baryonic parameters on cosmology (including massive neutrinos) must be verified before building hydro-emulators.[^raw]
- **PCA training-set representativeness:** PCA mitigation is sensitive to outliers and requires a coherent, representative simulation suite that models all relevant physics (e.g., excluding runs without AGN feedback) and may require iterative re-derivation of principal components as cosmology varies.[^raw]
- **Circularity risk in combined probes:** Observational priors used to calibrate baryonic emulators or baryonification models must not be reused in the same cosmological joint-probe analysis, or circularity will bias constraints.[^raw]
- **Deep-learning training data:** Generative machine-learning mappings from $N$-body to hydrodynamical distributions are opaque and limited by the availability of training simulations.[^raw]

## Key Figures

- `param_bias.pdf` — Expected bias in $w_0$, $w_a$, and $\Sigma m_\nu$ relative to statistical uncertainty as a function of $k_{\rm max}$ ($0 < z < 3$) when ignoring baryonic feedback.[^raw]
- `param_sigma.pdf` — Expected fractional gain in constraining power on $w_0$, $w_a$, and $\Sigma m_\nu$ as a function of $k_{\rm max}$, normalized to $k_{\rm max} = 0.1\,h\,\mathrm{Mpc}^{-1}$.[^raw]
- `BCMvsSIMS.pdf` — Figure present in the raw directory comparing the baryon correction model against hydrodynamical simulations (details in truncated section).[^raw]
- `PSz0_comp_sims.pdf` — Figure present in the raw directory comparing $z=0$ matter power spectra across simulations (details in truncated section).[^raw]

[^raw]: Chisari, Nora Elisa (2019). "Modelling baryonic feedback for survey cosmology." 2019OJAp....2E...4C.
