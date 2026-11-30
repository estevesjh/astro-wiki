---
type: Source
title: "The Atacama Cosmology Telescope: Sunyaev-Zel'dovich selected galaxy clusters at 148 GHz from three seasons of data"
description: "Catalog of 68 SZ-selected galaxy clusters at 148 GHz from the 504 sq deg ACT Equatorial survey, introducing a Profile Based Amplitude Analysis to jointly constrain SZ scaling relations and cosmological parameters with dynamical masses."
tags: ["cluster-cosmology", "sunyaev-zeldovich", "mass-calibration"]
aliases: ["2013JCAP...07..008H", "1301.0816"]
bibcode: "2013JCAP...07..008H"
arxiv: "1301.0816"
doi: "10.48550/arXiv.1301.0816"
year: 2013
first_author: "Hasselfield, Matthew"
journal: "JCAP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:01:12Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013JCAP...07..008H"
sources:
  - id: "raw"
    resource: "../../raw/2013JCAP...07..008H"
    title: "The Atacama Cosmology Telescope: Sunyaev-Zel'dovich selected galaxy clusters at 148 GHz from three seasons of data"
    author: "human:hasselfield"
    last_modified: "2013-01-01T00:00:00Z"
---

# Hasselfield (2013): The Atacama Cosmology Telescope: Sunyaev-Zel'dovich selected galaxy clusters at 148 GHz from three seasons of data

## Summary

This paper presents a catalog of 68 galaxy clusters—19 of which are new discoveries—detected via the thermal Sunyaev-Zel'dovich (SZ) effect at 148 GHz in 504 deg$^2$ of the Atacama Cosmology Telescope (ACT) Equatorial survey from the 2009 and 2010 observing seasons, bringing the total ACT optically confirmed SZ cluster sample to 91.[^raw] A 270 deg$^2$ subregion overlaps deep SDSS Stripe 82 imaging ($r \approx 23.5$ mag), enabling optical confirmation and photometric/spectroscopic redshift follow-up across $0.1 \lesssim z \lesssim 1.4$.[^raw]

To relate the filtered SZ signal to cluster mass and cosmology, the authors introduce a "Profile Based Amplitude Analysis" using a single matched filter at a fixed angular scale of $\theta_{500} = 5\farcm{9}$, anchored to a one-parameter Universal Pressure Profile (UPP) and three alternative cluster gas physics models (including an adiabatic model and a non-thermal pressure model, B12).[^raw] Combining a high signal-to-noise subsample of 15 Equatorial clusters with 7 ACT Southern clusters that have galaxy-velocity-dispersion dynamical mass measurements, and marginalizing over a 15% dynamical mass bias, the authors jointly constrain the SZ–mass scaling relation and $\Lambda$CDM, $w$CDM, and massive-neutrino cosmologies alongside WMAP7, BAO, $H_0$, and Type Ia supernovae.[^raw]

## Key Claims & Measurements

- **Equatorial SZ cluster catalog:** 68 optically confirmed SZ-selected clusters over 504 deg$^2$ ($\text{R.A. } 20^{\rm h}16^{\rm m}00^{\rm s}$ to $03^{\rm h}52^{\rm m}24^{\rm s}$, $\text{Dec. } -2\degree07\arcmin$ to $+2\degree18\arcmin$), including 19 new discoveries, spanning $0.1 \lesssim z \lesssim 1.4$.[^raw]
- **Stripe 82 completeness:** Within the 270 deg$^2$ SDSS Stripe 82 overlap (48 clusters), the catalog is estimated to be 90% complete for $M_{500c} > 4.5 \times 10^{14}~\mathrm{M}_\odot$ over $0.15 < z < 0.8$ under the baseline UPP scaling, or $\approx 9 \times 10^{14}~h_{70}^{-1}\mathrm{M}_\odot$ using the dynamical-mass-calibrated MCMC scaling relation.[^raw]
- **Map and beam properties:** 148 GHz maps ($0.5\arcmin$ pixels, unbiased at $\ell > 300$) have a $1.4\arcmin$ FWHM beam with solid angle $224 \pm 2$~nsr (including $\approx 6\arcsec$ RMS pointing jitter), $\approx 2\%$ absolute temperature calibration uncertainty against WMAP 95 GHz ($300 < \ell < 1100$), and $< 2\%$ 2009–2010 inter-calibration error.[^raw]
- **Gas physics dependence at fixed scaling:** For SZ-only cluster counts combined with WMAP7 under fixed scaling relations, the baseline UPP model yields $\sigma_8 = 0.786 \pm 0.013$ and $\Omega_m = 0.250 \pm 0.012$, whereas the B12 non-thermal pressure model yields $\sigma_8 = 0.824 \pm 0.014$ and $\Omega_m = 0.285 \pm 0.014$.[^raw]
- **Self-consistent dynamical-mass cosmology ($\Lambda$CDM):** Combining 15 high-S/N Equatorial clusters, 7 Southern clusters with dynamical masses, and WMAP7 (marginalizing over a 15% dynamical mass bias) yields $\sigma_8 = 0.829 \pm 0.024$ and $\Omega_m = 0.292 \pm 0.025$ (68% CL).[^raw]
- **Cluster-only + $H_0$ + BBN constraint:** Without CMB data, the dynamical-mass cluster sample with $H_0$ and BBN gives $\sigma_8(\Omega_m/0.25)^{0.47} = 0.87 \pm 0.04$.[^raw]
- **Neutrino mass upper limit:** Adding the cluster sample to WMAP7 + BAO + $H_0$ constrains the sum of neutrino masses to $\sum_\nu m_\nu < 0.29$~eV (95% CL).[^raw]
- **SZ scaling relation constraints:** At $M_{\rm pivot} = 7 \times 10^{14}~h_{70}^{-1}\mathrm{M}_\odot$, the mass slope deviation $B = 0.36 \pm 0.36$ and intrinsic scatter $\sigma_{\rm int} = 0.42 \pm 0.19$ are consistent with self-similar expectations and B12, dropping to $B = 0.06 \pm 0.27$ and $\sigma_{\rm int} = 0.33 \pm 0.17$ when excluding ACT-CL J0102$-$4915.[^raw]

## Key Equations & Formalism

- **Generalized NFW (GNFW) dimensionless pressure profile:**
  $$p(x) = P_0~(c_{500}x)^{-\gamma}\left( 1+(c_{500}x)^\alpha \right)^{(\gamma-\beta)/ \alpha}$$
  where $x = r/R_{500}$ and $[P_0, c_{500}, \gamma, \alpha, \beta] = [8.403~h_{70}^{-3/2}, 1.177, 0.3081, 1.0510, 5.4905]$ in the Arnaud et al. (2010) UPP calibration.[^raw]
- **Mass-dependent UPP pressure profile and self-similar normalization:**
  $$P(r) = P_{500}\, m^{\alpha_p(x)}\, p(x), \qquad P_{500} = \left[1.65 \times 10^{-3} h_{70}^2~\mathrm{keV~cm}^{-3}\right] m^{2/3} E^{8/3}(z)$$
  where $m \equiv M_{500c}/(3 \times 10^{14}~h_{70}^{-1}\mathrm{M}_\odot)$ and $\alpha_p(x) = 0.22/(1 + 8x^3)$ encodes departures from self-similarity.[^raw]
- **Line-of-sight Compton-$y$ profile and power-law approximation:**
  $$y(\theta) = \frac{\sigma_T}{m_{\rm e}c^2}\int ds~ P\left(\sqrt{s^2 + (R_{500}\theta/\theta_{500})^2}\right) \approx 10^{A_0} E(z)^2 m^{1+B_0} \tau\left(m^{C_0}\theta/\theta_{500}\right)$$
  where $\theta_{500} = R_{500}/D_{\rm A}(z)$, $\tau(x)$ is the dimensionless projected profile with $\tau(0) = 1$, $10^{A_0} = 4.950 \times 10^{-5} h_{70}^{1/2}$, $B_0 = 0.08$, and $C_0 = -0.025$ for $1 < m < 10$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500c}$ | Cluster mass within $R_{500}$ | $\mathrm{M}_\odot$ or $h_{70}^{-1}\mathrm{M}_\odot$ (500$\times$ critical density) |
| $R_{500}$ | Characteristic cluster radius enclosing $500\rho_c(z)$ | Mpc |
| $\theta_{500}$ | Angular radius $R_{500}/D_{\rm A}(z)$ (filter fixed at $5\farcm{9}$) | arcmin |
| $m$ | Dimensionless mass parameter $M_{500c}/(3\times 10^{14}~h_{70}^{-1}\mathrm{M}_\odot)$ | dimensionless |
| $M_{\rm pivot}$ | Pivot mass for SZ scaling relation ($7\times 10^{14}~h_{70}^{-1}\mathrm{M}_\odot$) | $h_{70}^{-1}\mathrm{M}_\odot$ |
| $y(\theta)$ | Projected Compton-$y$ parameter | dimensionless |
| $Y_{500}$ | Integrated Compton parameter within $R_{500}$ | arcmin$^2$ or Mpc$^2$ |
| $P(r)$ | Intracluster electron pressure profile | $\mathrm{keV~cm}^{-3}$ |
| $E(z)$ | Dimensionless Hubble parameter $H(z)/H_0$ | dimensionless |
| $B, C$ | Deviations from self-similar mass and redshift scaling | dimensionless |
| $\sigma_{\rm int}$ | Intrinsic fractional scatter in SZ–mass scaling relation | dimensionless |
| $\sigma_8$ | RMS linear matter fluctuation amplitude at $8~h^{-1}\mathrm{Mpc}$ | dimensionless |
| $\Omega_m$ | Present-day total matter density parameter | dimensionless |
| $\sum_\nu m_\nu$ | Sum of neutrino masses | eV |

## Data, Mocks & Tools Used

- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — 148 GHz Equatorial maps (2009–2010 seasons) and Southern cluster sample.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Stripe 82 deep optical imaging ($r \approx 23.5$ mag) and spectroscopy for cluster confirmation and redshifts.[^raw]
- [WMAP](../entities/wmap.md) — 95 GHz 7-year maps for absolute temperature calibration and CMB likelihoods in cosmological chains.[^raw]
- [ROSAT](../entities/rosat.md) — ROSAT All-Sky Survey X-ray fluxes confirming high cluster masses.[^raw]
- [MCXC](../entities/mcxc.md) — Meta-Catalog of X-ray Detected Clusters used for comparison with UPP mass normalizations.[^raw]
- **Gemini South** (`entities/gemini-south`, candidate) — Spectroscopic redshift follow-up of ACT Equatorial clusters.[^raw]
- **Apache Point Observatory** (`entities/apo`, candidate) — Targeted optical and IR follow-up imaging for cluster confirmation.[^raw]

## Entities Mentioned

- [ACT](../entities/act.md) — Primary 148 GHz SZ survey and cluster catalog source.
- [SDSS](../entities/sdss.md) — Stripe 82 optical confirmation and galaxy stacking overlap.
- [WMAP](../entities/wmap.md) — Absolute map calibration and primary CMB cosmological dataset.
- [SPT-SZ](../entities/spt-sz.md) — Compared against for SZ–mass calibration ($Y_{\rm X}$ vs. dynamical masses) and $(\sigma_8, \Omega_m)$ constraints.
- [Planck](../entities/planck.md) — Referenced for early SZ cluster catalogs, hydrostatic vs. weak-lensing mass comparisons, and SDSS galaxy SZ stacking.
- [ROSAT](../entities/rosat.md) — RASS X-ray flux confirmation of Equatorial clusters.
- [MCXC](../entities/mcxc.md) — X-ray mass normalization benchmark for the UPP model.

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Constraining $\sigma_8$, $\Omega_m$, $w$, and $\sum m_\nu$ from SZ cluster counts.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Combining SZ signals with dynamical velocity-dispersion masses, X-ray $Y_{\rm X}$, and weak lensing.
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Discussion of X-ray hydrostatic mass bias in the Arnaud et al. (2010) UPP and non-thermal pressure models.
- [S8 Tension](../concepts/s8-tension.md) — Comparison of $\sigma_8(\Omega_m/0.27)^{0.4}$ and $\sigma_8$–$\Omega_m$ contours against WMAP7, X-ray, and SPT-SZ results.
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Combined with WMAP7, $H_0$, and ACT clusters to constrain $\sum_\nu m_\nu$.
- [Dark Energy Equation of State](../concepts/dark-energy.md) — $w$CDM parameter constraints combining WMAP7, Type Ia SNe, and ACT clusters.
- **Thermal Sunyaev-Zel'dovich Effect** (`concepts/thermal-sz`, candidate) — Inverse Compton scattering of CMB photons by hot intracluster gas.

## Limitations & Caveats

- SZ-only cosmological constraints are limited by systematic uncertainty in the SZ–mass scaling relation rather than sample size or SZ measurement noise.[^raw]
- Hydrostatic mass estimates used in the baseline UPP (Arnaud et al. 2010) may underestimate true halo masses due to non-thermal pressure, and the UPP normalization is inconsistent with the dynamical-mass MCMC fit.[^raw]
- Dynamical mass calibration relies on only 7 Southern clusters and requires marginalizing over an assumed 15% systematic bias between velocity-dispersion masses and true halo masses; equatorial dynamical mass follow-up was still ongoing.[^raw]
- Because the cosmological subsample spans a restricted mass range, the scaling-relation parameters $A_m$, $B$, and $\sigma_{\rm int}$ exhibit strong covariance, and $B$ and $\sigma_{\rm int}$ are sensitive to the inclusion of the extreme cluster ACT-CL J0102$-$4915.[^raw]
- Map regions beyond $|\text{Dec.}| > 1\degree40\arcmin$ are not well cross-linked due to the simultaneous 148/218 GHz array scan geometry.[^raw]

## Key Figures

- `figure19.eps` — Marginalized 2D confidence contours in $w$CDM comparing WMAP7+SNe, WMAP7+$\text{ACT}_{\rm cl}$(dyn), and WMAP7+$\text{ACT}_{\rm cl}$(dyn)+SNe.[^raw]
- `figure20.eps` — 2D confidence regions for the SZ–mass scaling relation parameters from WMAP7+$\text{ACT}_{\rm cl}$(dyn) (with and without ACT-CL J0102$-$4915) and $\text{ACT}_{\rm cl}$(dyn)+BBN+$H_0$.[^raw]
- Additional figures present in the raw directory without captions in the provided text excerpt: `figure1.eps`, `figure2.eps`, `figure3.eps`, `figure10.eps`, `figure11.eps`, `figure12.eps`, `figure13.eps`, `figure14.eps`, `figure15.eps`, `figure16.eps`, `figure17.eps`, `figure18.eps`, `figure21.eps`.

[^raw]: Hasselfield, Matthew (2013). "The Atacama Cosmology Telescope: Sunyaev-Zel'dovich selected galaxy clusters at 148 GHz from three seasons of data." 2013JCAP...07..008H.
