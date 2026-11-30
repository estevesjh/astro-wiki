---
type: Source
title: "A two-component profile of baryonic feedback: hydrostatic and diffuse gas"
description: "Introduces HyDif, a three-parameter two-component gas density profile within the baryonification framework that decomposes halo hot gas into an inner hydrostatic core and a diffuse outer component to jointly model X-ray gas fractions and kSZ observations."
tags: ["cosmology", "baryonic-feedback", "gas-profiles"]
aliases: ["2026arXiv260921861S", "2609.21861"]
bibcode: "2026arXiv260921861S"
arxiv: "2609.21861"
doi: "10.48550/arXiv.2609.21861"
year: 2026
first_author: "Shavelle, Kaitlyn"
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:19:47Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026arXiv260921861S"
sources:
  - id: "raw"
    resource: "../../raw/2026arXiv260921861S"
    title: "A two-component profile of baryonic feedback: hydrostatic and diffuse gas"
    author: "human:shavelle"
    last_modified: "2026-01-01T00:00:00Z"
---

# Shavelle (2026): A two-component profile of baryonic feedback: hydrostatic and diffuse gas

## Summary
Baryonic feedback—driven primarily by active galactic nuclei (AGN)—redistributes gas within and beyond dark matter halos, suppressing the small-scale matter power spectrum and remaining a leading astrophysical uncertainty for precision cosmology.[^raw] To bridge complementary observational probes of halo gas in a physically interpretable way, this work introduces **HyDif**, a two-component hot-gas density profile implemented within the baryonification framework.[^raw] Rather than varying a single flexible effective gas profile, HyDif decomposes the hot gas budget into a dense, approximately hydrostatic inner component (probed by X-ray emission scaling as density squared) and an extended, diffuse outer component (probed by the kinetic Sunyaev–Zel'dovich [kSZ] effect scaling linearly with free-electron density).[^raw]

By fixing the internal shapes of both constituent profiles and varying only three physically motivated parameters—the transition mass $\log_{10} M_{\rm c}$, the transition slope $\mu$, and the diffuse ejection radius $\theta_{\rm d}$—the model conserves the total hot gas fraction while capturing diverse radial gas distributions.[^raw] As a proof of concept, HyDif reproduces $z=0$ group-scale gas density profiles across five cosmological hydrodynamical simulations (`FLAMINGO`, `BAHAMAS`, `SIMBA`, `FABLE`, and `XFABLE`) and jointly fits stacked Atacama Cosmology Telescope (ACT) 150 GHz kSZ measurements of BOSS CMASS galaxies alongside two X-ray gas-fraction datasets (HSC–XXL and eROSITA eRASS1).[^raw]

## Key Claims & Measurements
- **Three-parameter decomposition:** HyDif parameterizes the hot-gas profile with only three free parameters: $\log_{10} M_{\rm c}$ (uniform prior $U[11, 15]$, fiducial $13.32$), $\mu$ ($U[0.0, 2.0]$, fiducial $0.5$), and $\theta_{\rm d}$ ($U[2.0, 8.0]$, fiducial $3.5$).[^raw]
- **Fixed component shapes:** The inner hydrostatic component fixes $\beta_{\rm h} = 2.7$ (chosen instead of $3$ to avoid strong adiabatic contraction that would push the enclosed gas fraction above the cosmic baryon limit), $\gamma = 2.5$, $\delta_{\rm h} = 7$, and $\theta_{\rm h} = 3.5$ ($r_{\rm h} = \theta_{\rm h} R_{200}$), with core radius $r_{\rm c} = 0.1 R_{200}$; the diffuse outer component fixes $\gamma = 2.5$, $\delta_{\rm d} = 8$, $M_{\rm d} = 10^{15}\,M_\odot$, and $\mu_{\rm d} = 1$.[^raw]
- **Hydrodynamical simulation reproduction:** At $z = 0$ for group-mass halos in $13.25 < \log_{10}(M_{500}/M_\odot) < 13.35$, three-parameter HyDif fits broadly reproduce the hot-gas density profiles of `FLAMINGO`, `BAHAMAS`, `SIMBA`, `FABLE`, and `XFABLE`.[^raw]
- **Joint kSZ + X-ray fits:** Jointly fitting ACT 150 GHz kSZ measurements (1.3 arcmin FWHM beam) of BOSS CMASS galaxies ($z \simeq 0.55$, $\log_{10}[M_{200}/(h^{-1}\,M_\odot)] = 13.34 \pm 0.04$) with eROSITA eRASS1 gas fractions yields a good match to both observables, whereas the joint fit with HSC–XXL gas fractions matches the CMASS kSZ profile but marginally struggles to reproduce the lowest-mass X-ray bin.[^raw]

## Key Equations & Formalism
- **Hydrostatic component fraction:**
  $$f_{\rm comp} = \frac{(M_{200}/M_{\rm c})^{\mu}}{1 + (M_{200}/M_{\rm c})^{\mu}}$$
  where $M_{200}$ is the halo mass, $M_{\rm c}$ is the characteristic transition mass above which the hydrostatic component dominates, and $\mu$ controls the sharpness of the transition, yielding component gas mass fractions $f_{\rm h} = f_{\rm hga} f_{\rm comp}$ and $f_{\rm d} = f_{\rm hga} - f_{\rm h}$ that conserve the total hot gas fraction $f_{\rm hga}$.[^raw]
- **Two-component hot gas density profile:**
  $$\rho_{\rm hga}(r) = \rho_{\rm h}(r) + \rho_{\rm d}(r)$$
  where $\rho_{\rm h}(r) \propto (1 + r/r_{\rm c})^{-\beta_{\rm h}}[1 + (r/r_{\rm h})^\gamma]^{-(\delta_{\rm h}-\beta_{\rm h})/\gamma}$ is the inner hydrostatic profile and $\rho_{\rm d}(r) \propto (1 + r/r_{\rm c})^{-\beta_{\rm d}(M_{200})}[1 + (r/r_{\rm d})^\gamma]^{-(\delta_{\rm d}-\beta_{\rm d}(M_{200}))/\gamma}$ is the outer diffuse profile with $r_{\rm d} = \theta_{\rm d} R_{200}$.[^raw]
- **kSZ temperature fluctuation and CAP filtering:**
  $$\frac{\Delta T_{\rm kSZ}(\bm{\theta})}{T_{\rm CMB}} = -\sigma_{\rm T} \int \frac{d\chi}{1+z}\, n_{\rm e}(\bm{\theta}, z)\, e^{-\tau(z)} \frac{v_{{\rm e},r}(\bm{\theta}, z)}{c}$$
  $$T(\theta_{\rm ap}) = \int d^2\theta\, \Delta T_{\rm kSZ}(\theta)\, W_{\theta_{\rm ap}}(\theta)$$
  where $\sigma_{\rm T}$ is the Thomson cross-section, $n_{\rm e}$ is the free-electron number density (assuming full ionization and hydrogen mass fraction $0.76$), $v_{{\rm e},r}$ is the line-of-sight peculiar velocity, and $W_{\theta_{\rm ap}}$ is the compensated aperture photometry (CAP) filter equal to $+1$ for $\theta < \theta_{\rm ap}$, $-1$ for $\theta_{\rm ap} \le \theta \le \sqrt{2}\theta_{\rm ap}$, and $0$ otherwise.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200}$ | Halo mass within $R_{200}$ | $M_\odot$ or $h^{-1}\,M_\odot$ |
| $M_{500}$ | Halo mass within $R_{500}$ | $M_\odot$ |
| $f_{\rm comp}$ | Fraction of hot gas in the hydrostatic component | dimensionless |
| $f_{\rm h},\,f_{\rm d}$ | Hydrostatic and diffuse gas mass fractions relative to total halo mass | dimensionless |
| $f_{\rm hga}$ | Total hot gas mass fraction ($f_{\rm bar} - f_{\rm star}$) | dimensionless |
| $M_{\rm c}$ | Characteristic transition mass between diffuse and hydrostatic regimes | $M_\odot$ |
| $\mu$ | Power-law slope of the $f_{\rm comp}$ mass transition | dimensionless |
| $\theta_{\rm d}$ | Diffuse gas ejection radius in units of $R_{200}$ ($r_{\rm d} = \theta_{\rm d} R_{200}$) | dimensionless |
| $\rho_{\rm h}(r),\,\rho_{\rm d}(r)$ | Hydrostatic and diffuse gas density profiles | mass density |
| $\beta_{\rm h},\,\delta_{\rm h},\,\gamma$ | Inner slope, outer slope, and transition sharpness of $\rho_{\rm h}(r)$ | dimensionless |
| $n_{\rm e}(\bm{\theta}, z)$ | Free-electron number density | $\text{length}^{-3}$ |
| $T(\theta_{\rm ap})$ | CAP-filtered kSZ temperature fluctuation within aperture $\theta_{\rm ap}$ | $\mu\text{K}$ or $\text{K}$ |

## Data, Mocks & Tools Used
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — 150 GHz CMB temperature maps (1.3 arcmin FWHM) stacked for kSZ measurements.[^raw]
- [BOSS](../entities/boss.md) — CMASS galaxy sample ($z \simeq 0.55$) providing halo positions and reconstructed peculiar velocities for kSZ stacking.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Weak-lensing mass calibration for the HSC–XXL X-ray group sample.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — XXL X-ray survey of $>300$ galaxy groups ($0 < z < 1$, $M_{500} \sim 10^{13}$–$10^{15}\,M_\odot$).[^raw]
- [eROSITA](../entities/erosita.md) — eRASS1 X-ray gas mass fraction measurements in four GGL-calibrated mass/redshift bins.[^raw]
- [FLAMINGO](../entities/flamingo.md) and [BAHAMAS](../entities/bahamas.md) — Cosmological hydrodynamical simulations (alongside `SIMBA`, `FABLE`, and `XFABLE`) used to test HyDif gas density profile fits at $z=0$.[^raw]
- [emcee](../entities/emcee.md) — Affine-invariant MCMC sampler used for joint Bayesian fitting of X-ray gas fractions and kSZ profiles.[^raw]

## Entities Mentioned
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — CMB experiment supplying the 150 GHz kSZ stack.[^raw]
- [BOSS](../entities/boss.md) — Spectroscopic galaxy survey (CMASS sample) for kSZ stacking.[^raw]
- [SDSS](../entities/sdss.md) — Referenced via LOWZ/ACT kSZ comparisons.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Weak-lensing survey calibrating XXL cluster masses.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory for the XXL sample.[^raw]
- [eROSITA](../entities/erosita.md) — X-ray all-sky survey (eRASS1) providing gas fraction bins.[^raw]
- [Simons Observatory](../entities/simons-observatory.md) — Future CMB experiment noted for improved kSZ constraints.[^raw]
- [FLAMINGO](../entities/flamingo.md) — Hydrodynamical simulation benchmark.[^raw]
- [BAHAMAS](../entities/bahamas.md) — Hydrodynamical simulation benchmark.[^raw]
- [emcee](../entities/emcee.md) — Bayesian MCMC sampler.[^raw]

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Core physical process modelled by the two-component hydrostatic/diffuse gas profile.[^raw]
- [Halo Model](../concepts/halo-model.md) — Baryonification decomposition into hot gas, central galaxy, collisionless matter, and two-halo terms.[^raw]
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Baseline dark matter density profile modified by baryonification.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Jointly constraining inner and outer halo gas using X-ray gas fractions and kSZ observations.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Inner gas assumed near hydrostatic equilibrium within $R_{500}$, while outer gas deviates from virial equilibrium.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Galaxy-galaxy lensing mass calibration of the CMASS and eROSITA samples.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Precision weak-lensing context motivating small-scale baryonic feedback modelling.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Joint posterior estimation of $(\log_{10} M_{\rm c}, \mu, \theta_{\rm d})$.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Innermost radial bins dominate the CMASS kSZ likelihood due to measurement covariance.[^raw]

## Limitations & Caveats
- **Proof-of-concept scope:** The paper presents only the gas density profile and does not yet implement full baryonification predictions for the matter power spectrum or weak-lensing observables.[^raw]
- **Fixed non-gas components:** The stellar, central galaxy, and dark matter components are inherited from standard baryonification and held fixed, even though they couple to the hot-gas fraction through the global baryon budget.[^raw]
- **Limited simulation mass/redshift coverage:** Comparison against hydrodynamical simulations is restricted to $z = 0$ and a single narrow mass bin ($13.25 < \log_{10}(M_{500}/M_\odot) < 13.35$).[^raw]
- **Single-mass kSZ evaluation and outer-radius systematics:** The CMASS kSZ prediction is evaluated at a single average halo mass ($\log_{10}[M_{200}/(h^{-1}\,M_\odot)] = 13.34 \pm 0.04$), and large-radius kSZ bins are more sensitive to modelling systematics.[^raw]
- **Unresolved X-ray–kSZ tension:** The paper notes the systematic offset between eROSITA and pre-eROSITA (e.g., HSC–XXL) gas fractions and leaves a full investigation of X-ray/kSZ consistency to future work.[^raw]

## Key Figures
- `diagram.pdf` — Schematic motivating the two-component gas profile and showing complementarity between X-ray, kSZ, and weak lensing probes.[^raw]
- `density_fig_fcomp.pdf` — Gas density profiles at $M_{200} = 2.19 \times 10^{13}\,M_\odot$ comparing HyDif across $f_{\rm comp}$ values against the single-component BC7 model.[^raw]
- `bcx_fig2_allparams.pdf` — Sensitivity of $f_{\rm gas}$ and kSZ observables to variations in $\log_{10} M_{\rm c}$, $\mu$, and $\theta_{\rm d}$.[^raw]
- `sim_comparison_fig2_all.pdf` — Best-fit HyDif hot-gas density profiles compared against `FLAMINGO`, `BAHAMAS`, `SIMBA`, `FABLE`, and `XFABLE` at $z=0$.[^raw]
- `akino_erosita_compare_fgas.pdf` — Joint-fit posterior $f_{\rm gas}$ predictions compared against HSC–XXL and eROSITA eRASS1 measurements.[^raw]
- `akino_erosita_compare_ksz.pdf` — Joint-fit posterior kSZ profiles compared against ACT 150 GHz CMASS data.[^raw]
- `akino_erosita_bcX_joint_contours.pdf` — Appendix posterior contours for $(\log_{10} M_{\rm c}, \mu, \theta_{\rm d})$ from the joint HSC–XXL+CMASS and eROSITA+CMASS fits.[^raw]

[^raw]: Shavelle, Kaitlyn (2026). "A two-component profile of baryonic feedback: hydrostatic and diffuse gas." 2026arXiv260921861S.
