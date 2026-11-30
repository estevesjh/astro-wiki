---
type: Source
title: "The Atacama Cosmology Telescope: DR6 Gravitational Lensing Map and Cosmological Parameters"
description: "Presents the ACT DR6 9400 deg^2 CMB gravitational lensing mass map, public likelihoods, and cosmological parameter constraints on structure growth, H0, neutrino masses, and spatial curvature."
tags: ["cmb-lensing", "cosmology", "act-dr6"]
aliases: ["2024ApJ...962..113M", "2304.05203"]
bibcode: "2024ApJ...962..113M"
arxiv: "2304.05203"
doi: "10.48550/arXiv.2304.05203"
year: 2024
first_author: "Madhavacheril, Mathew S."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:20:49Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024ApJ...962..113M"
sources:
  - id: "raw"
    resource: "../../raw/2024ApJ...962..113M"
    title: "The Atacama Cosmology Telescope: DR6 Gravitational Lensing Map and Cosmological Parameters"
    author: "human:madhavacheril"
    last_modified: "2024-01-01T00:00:00Z"
---

# Madhavacheril (2024): The Atacama Cosmology Telescope: DR6 Gravitational Lensing Map and Cosmological Parameters

## Summary
Using Atacama Cosmology Telescope (ACT) cosmic microwave background (CMB) observations collected from 2017 to 2021, this work delivers a wide-area gravitational lensing mass map covering $9400\,\mathrm{deg}^2$ and derives cosmological parameter constraints from its lensing power spectrum in combination with external datasets.[^raw] The publicly released likelihoods probe primarily linear scales of the total matter density field over the redshift range $z = 0.5$–$5$, enabling tests of late-time structure growth independent of galaxy weak lensing.[^raw]

In combination with baryon acoustic oscillation (BAO) data, the ACT DR6 lensing power spectrum yields a matter fluctuation amplitude $\sigma_8$ consistent with $\Lambda\mathrm{CDM}$ expectations from *Planck* primary CMB anisotropies, as well as a Hubble constant $H_0$ consistent with *Planck* $\Lambda\mathrm{CDM}$ and in tension with Cepheid-calibrated supernovae.[^raw] The paper also releases simulated lensing reconstructions, input convergence maps, Websky extragalactic foreground simulations, null maps (such as 90 GHz minus 150 GHz differences), an SZ cluster mask, and polarization-only, temperature-only, and CIB-deprojected map variants to support community cross-correlation analyses.[^raw]

## Key Claims & Measurements
- The ACT DR6 CMB lensing mass map covers $9400\,\mathrm{deg}^2$ using ACT data collected from 2017 to 2021.[^raw]
- Combined with BAO data, the lensing power spectrum yields $\sigma_8$ consistent with the $\Lambda\mathrm{CDM}$ expectation from *Planck* CMB anisotropy measurements.[^raw]
- A consistent re-analysis of galaxy weak lensing (cosmic shear) data with identical prior choices finds DES, HSC, and KiDS to be lower than *Planck* CMB anisotropies at $2$–$2.6\sigma$ and lower than ACT+*Planck* lensing at $1.7$–$2.1\sigma$.[^raw]
- The CMB lensing-inferred Hubble constant $H_0$ is consistent with *Planck* $\Lambda\mathrm{CDM}$ and inconsistent with Cepheid-calibrated supernovae, a result that persists even in a variant that does not derive information from the sound horizon.[^raw]
- Joint ACT+*Planck* lensing provides an upper limit on the sum of neutrino masses $\sum m_\nu$ (at 95% and 99% confidence levels) relying mostly on linear scales.[^raw]
- Using CMB data alone informed by ACT lensing, the universe is consistent with spatial flatness and requires a dark energy component.[^raw]
- Two likelihood multipole-range variants are released: a pre-unblinding `baseline` range ($40 < L < 763$) and a post-unblinding `extended` range ($40 < L < 1300$), probing linear scales primarily over $z = 0.5$–$5$.[^raw]

## Key Equations & Formalism
- No explicit display equations appear in the provided excerpt of the paper; the formalism centers on the CMB lensing power spectrum over multipoles $40 < L < 763$ (baseline) and $40 < L < 1300$ (extended) reconstructed with a standard quadratic estimator, together with likelihood inference for $\Lambda\mathrm{CDM}$ and extensions including $\sigma_8$, $H_0$, $\Omega_m$, and $\sum m_\nu$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $L$ | Lensing reconstruction multipole | dimensionless |
| $\sigma_8$ | Amplitude of matter fluctuations (and redshift-dependent $\sigma_8(z)$) | dimensionless |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $\sum m_\nu$ | Sum of neutrino masses | $\mathrm{eV}$ |
| $\Omega_m$ | Matter density parameter | dimensionless |
| $z$ | Redshift | dimensionless |
| $f_{\rm NL}$ | Local primordial non-Gaussianity parameter | dimensionless |

## Data, Mocks & Tools Used
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — primary 2017–2021 CMB observations (including 90 GHz and 150 GHz maps) used to construct the DR6 $9400\,\mathrm{deg}^2$ lensing mass map.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — primary CMB anisotropy and lensing datasets combined and compared with ACT DR6 lensing.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md), [Hyper Suprime-Cam (HSC)](../entities/hsc.md), and [Kilo-Degree Survey (KiDS)](../entities/kids.md) — galaxy cosmic shear datasets re-analyzed under identical priors for $S_8/\sigma_8$ comparison.[^raw]
- **Websky** (`entities/websky`, candidate) — extragalactic foreground simulations used in lensing reconstruction suites for testing residual foreground bias and mask–large-scale-structure correlations.[^raw]
- [Cobaya](../entities/cobaya.md), [CosmoSIS](../entities/cosmosis.md), [CAMB](../entities/camb.md), and [GetDist](../entities/getdist.md) — Bayesian inference, Boltzmann theory spectrum computation, and posterior analysis software.[^raw]
- [HEALPix](../entities/healpix.md), [Astropy](../entities/astropy.md), and **NaMaster** (`entities/namaster`, candidate) — spherical harmonic pixelization, astronomy utilities, and MASTER-algorithm power spectrum estimation.[^raw]

## Entities Mentioned
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — CMB experiment providing the DR6 lensing map and cosmological constraints.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB reference dataset for joint lensing constraints and $\Lambda\mathrm{CDM}$ comparisons.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — galaxy weak lensing survey included in the consistent cosmic shear re-analysis.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — galaxy weak lensing survey (Y3) included in the consistent cosmic shear re-analysis.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — galaxy weak lensing survey included in the consistent cosmic shear re-analysis.[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — upcoming BAO dataset noted for breaking the $\sum m_\nu$–$\Omega_m$ degeneracy.[^raw]
- [Simons Observatory](../entities/simons-observatory.md) — next-generation CMB observatory under construction at the ACT site.[^raw]
- [CAMB](../entities/camb.md), [Cobaya](../entities/cobaya.md), [CosmoSIS](../entities/cosmosis.md), [GetDist](../entities/getdist.md), [HEALPix](../entities/healpix.md), [Astropy](../entities/astropy.md) — analysis and cosmological inference packages.[^raw]

## Concepts Covered
- [CMB Lensing](../concepts/cmb-lensing.md) — wide-area gravitational lensing mass map reconstruction and lensing power spectrum cosmology.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — comparison of ACT+*Planck* CMB lensing $\sigma_8$ against *Planck* anisotropies and DES/HSC/KiDS cosmic shear.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — consistent prior re-analysis of DES, HSC, and KiDS galaxy weak lensing datasets.[^raw]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — combined with ACT DR6 lensing for $\sigma_8$, $H_0$, and $\sum m_\nu$ constraints.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — evidence for a dark energy component and spatial flatness from CMB data alone informed by ACT lensing.[^raw]
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — recommended framework for populating Websky halo catalogs to test galaxy–CMB lensing foreground biases.[^raw]
- [Sunyaev-Zeldovich Effect](../concepts/sunyaev-zeldovich-effect.md) — SZ cluster masking for quadratic estimator bias mitigation and future tSZ/kSZ cross-correlations.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) and [Covariance Estimation](../concepts/covariance-estimation.md) — released bandpowers, covariance matrix, binning matrix, and `Cobaya` likelihood package.[^raw]

## Limitations & Caveats
- The standard quadratic estimator is biased low at the locations of massive galaxy clusters due to higher-order effects, requiring an SZ cluster mask when stacking.[^raw]
- Users performing cross-correlations on sky areas significantly smaller than the ACT mass map are advised to test for a possible multiplicative transfer function using the provided simulations.[^raw]
- Roughly 50% of ACT data collected (mostly during daytime) was not used in this analysis.[^raw]
- The `extended` multipole range ($40 < L < 1300$) was set after unblinding, whereas the `baseline` range ($40 < L < 763$) was defined pre-unblinding.[^raw]
- Galactic masking for compact objects limits the current sky coverage ($9400\,\mathrm{deg}^2$).[^raw]

## Key Figures
- `contours.png` — cosmological parameter contour plot.[^raw]
- `fig_4d_a.png` — parameter constraint figure (`fig_4d_a`).[^raw]
- `fig_4d_b.png` — parameter constraint figure (`fig_4d_b`).[^raw]
- `fig_H0.pdf` — Hubble constant ($H_0$) constraints figure.[^raw]
- `fig_all.pdf` — combined cosmological parameter constraints figure.[^raw]
- `fig_bao_H0.pdf` — BAO and $H_0$ constraint comparison figure.[^raw]
- `fig_mnu_lens.pdf` — neutrino mass ($\sum m_\nu$) constraints from lensing.[^raw]
- `fig_omk_oml.pdf` — spatial curvature ($\Omega_k$–$\Omega_\Lambda$) constraint figure.[^raw]
- `fig_s8_om_a.pdf` — $S_8/\sigma_8$–$\Omega_m$ constraint figure (panel/variant a).[^raw]
- `fig_s8_om_b.pdf` — $S_8/\sigma_8$–$\Omega_m$ constraint figure (panel/variant b).[^raw]
- `fig_s8_om_c.pdf` — $S_8/\sigma_8$–$\Omega_m$ constraint figure (panel/variant c).[^raw]
- `fig_s8_paper_a.pdf` — $S_8/\sigma_8$ paper comparison figure (variant a).[^raw]
- `fig_s8_paper_c.pdf` — $S_8/\sigma_8$ paper comparison figure (variant c).[^raw]
- `fig_s8_paper_comp.pdf` — $S_8/\sigma_8$ comparison across probes.[^raw]
- `fig_s8_paper_data.pdf` — $S_8/\sigma_8$ data comparison figure.[^raw]

[^raw]: Madhavacheril, Mathew S. (2024). "The Atacama Cosmology Telescope: DR6 Gravitational Lensing Map and Cosmological Parameters." 2024ApJ...962..113M.
