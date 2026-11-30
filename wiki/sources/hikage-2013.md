---
type: Source
title: "Where are the Luminous Red Galaxies (LRGs)? Using correlation measurements and lensing to relate LRGs to dark matter halos"
description: "Combines SDSS DR7 LRG redshift-space power spectra, galaxy-galaxy weak lensing, and LRG-photometric galaxy projected cross-correlations to constrain LRG off-centering and residual Finger-of-God contamination."
tags: ["large-scale-structure", "galaxy-clustering", "weak-lensing", "redshift-space-distortions"]
aliases: ["2013MNRAS.435.2345H", "1211.1009"]
bibcode: "2013MNRAS.435.2345H"
arxiv: "1211.1009"
doi: ""
year: 2013
first_author: "Chiaki Hikage"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:56:05Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013MNRAS.435.2345H"
sources:
  - id: "raw"
    resource: "../../raw/2013MNRAS.435.2345H"
    title: "Where are the Luminous Red Galaxies (LRGs)? Using correlation measurements and lensing to relate LRGs to dark matter halos"
    author: "human:hikage"
    last_modified: "2013-01-01T00:00:00Z"
---

# Chiaki Hikage (2013): Where are the Luminous Red Galaxies (LRGs)? Using correlation measurements and lensing to relate LRGs to dark matter halos

## Summary
This paper implements the multi-probe method proposed by Hikage et al. (2012) to observationally constrain nonlinear redshift-space distortions—specifically the Finger-of-God (FoG) effect—caused by off-centered Luminous Red Galaxies (LRGs) in dark matter halos.[^raw] Using Sloan Digital Sky Survey (SDSS) Data Release 7 (DR7) spectroscopic LRG and photometric galaxy catalogs on a reconstructed halo field (identifying one halo center per friends-of-friends system), the authors measure three complementary observables: the angle-averaged redshift-space LRG power spectrum, galaxy-galaxy weak lensing ($\Delta\Sigma(R)$) from background galaxy shapes, and the projected cross-correlation of LRGs with photometric galaxies at similar redshifts.[^raw]

For multiple-LRG systems (4.5 per cent of all halos), the authors compare three halo-center proxies: the brightest LRG (BLRG), the faintest LRG (FLRG), and their unweighted arithmetic mean position (Mean).[^raw] Significant differences among these centers reveal consistent off-centering signatures across all three observables.[^raw] By fitting a halo model with a generalized NFW profile for satellite photometric galaxies, they find that $\sim 40$ per cent of BLRGs and $\sim 70$ per cent of FLRGs in multiple-LRG systems are off-centered satellite galaxies with a typical offset radius of $\sim 400~{\rm kpc}/h$ and velocity dispersion of $\sim 500~{\rm km/s}$ in host halos of mean mass $1.6 \times 10^{14}~M_\odot/h$.[^raw] If LRGs in single-LRG systems have similar offsets, residual FoG contamination in the LRG power spectrum can be significant at $k \gtrsim 0.1~h/{\rm Mpc}$, potentially biasing cosmological parameters such as the neutrino mass.[^raw]

## Key Claims & Measurements
- Multiple-LRG systems comprise 4.5 per cent of all halos in the SDSS DR7 LRG sample, and about 5 per cent of LRGs overall are satellite galaxies in halos hosting multiple LRGs.[^raw]
- In multiple-LRG systems (mean host halo mass $1.6 \times 10^{14}~M_\odot/h$), $\sim 40$ per cent of BLRGs and $\sim 70$ per cent of FLRGs are off-centered satellite galaxies.[^raw]
- Off-centered satellite LRGs in multiple-LRG systems have a typical off-centering radius of $\sim 400~{\rm kpc}/h$ ($0.4~{\rm Mpc}/h$) and a velocity dispersion of $\sim 500~{\rm km/s}$.[^raw]
- For single-LRG systems, the LRG-photometric galaxy cross-correlation yields $q_{\rm cen} = 0.76 \pm 0.06$ and $R_{\rm off} = (0.26 \pm 0.03)~{\rm Mpc}/h$ under an NFW profile assumption, degrading to $q_{\rm cen} = 0.79 \pm 0.08$ and $R_{\rm off} = 0.26 \pm 0.15~{\rm Mpc}/h$ when relaxing to a generalized NFW profile.[^raw]
- From LRG-galaxy weak lensing assuming an NFW profile, the off-centering parameters are $q_{\rm cen} = 0.76 \pm 0.18$ and $R_{\rm off} = 0.38 \pm 0.25~{\rm Mpc}/h$ for single-LRG systems, and $q_{\rm cen} = 0.63 \pm 0.21$ and $R_{\rm off} = 0.44 \pm 0.22~{\rm Mpc}/h$ for multiple-LRG systems.[^raw]
- Fitting a generalized NFW profile $n_g(r) \propto 1/[r^\alpha(1+r/r_s)^{\beta-\alpha}]$ to multiple-LRG photometric cross-correlations over $0.1 \le R \le 4~{\rm Mpc}/h$ gives $\alpha = 1.4 \pm 0.2$ and $\beta = 3.3 \pm 0.2$, consistent with a standard NFW profile ($\alpha = 1, \beta = 3$).[^raw]
- Splitting multiple-LRG systems by BLRG-FLRG magnitude difference $\Delta M$ (with $R_{\rm off} = 0.4~{\rm Mpc}/h$ fixed) yields $q_{\rm cen}^{\rm BLRG} \simeq 0.5$ in both halves, while $q_{\rm cen}^{\rm FLRG}$ is larger in the smaller-$\Delta M$ subsample.[^raw]
- Residual FoG contamination from off-centered LRGs can be significant at $k \gtrsim 0.1~h/{\rm Mpc}$ if single-LRG systems have comparable offsets, potentially biasing power-spectrum shape parameters such as neutrino mass.[^raw]

## Key Equations & Formalism
- Fourier transform of the normalized radial offset profile $p_{\rm off}(r)$ (modeled as a Gaussian $p_{\rm off}(r) \propto \exp[-r^2/(2R_{\rm off}^2)]$):
  $$\tilde{p}_{\rm off}(k; M) = 4\pi \int_0^{r_{\rm vir}} r^2\,\mathrm{d}r\, p_{\rm off}(r)\frac{\sin kr}{kr}$$
  where $r_{\rm vir}$ is the halo virial radius and $\tilde{p}_{\rm off}(k) = 1$ for central LRGs.[^raw]
- Redshift-space LRG power spectrum including off-centered galaxies with central fraction $q_{\rm cen}$:
  $$P_{s,{\rm LRG}}(k,\mu) = \left[\frac{1}{\bar{n}_{\rm LRG}}\int \mathrm{d}M\,\frac{\mathrm{d}n}{\mathrm{d}M} b(M) N_{\rm HOD}(M)\,\tilde{p}_{s,{\rm off}}(k,\mu; M)\right]^2 P_{s,{\rm m}}^{\rm NL}(k,\mu)$$
  with $\tilde{p}_{s,{\rm off}}(k,\mu) \to q_{\rm cen} + (1 - q_{\rm cen})\tilde{p}_{s,{\rm off}}(k,\mu)$, where $\mu \equiv k_\parallel/k$, $b(M)$ is linear halo bias, $N_{\rm HOD}(M)$ is the halo occupation distribution, and $P_{s,{\rm m}}^{\rm NL}$ is the nonlinear redshift-space matter power spectrum.[^raw]
- Angle-averaged redshift-space power spectrum:
  $$\bar{P}_{s,{\rm LRG}}(k) = \int_{-1}^{1} \frac{\mathrm{d}\mu}{2}\, P_{s,{\rm LRG}}(k,\mu)$$
  averaging $P_{s,{\rm LRG}}(k,\mu)$ over line-of-sight angles.[^raw]
- Galaxy-galaxy weak lensing excess surface mass density profile:
  $$\Delta\Sigma(R) \equiv \int \frac{k\,\mathrm{d}k}{2\pi}\, C_{\Sigma g}(k) J_2(kR)$$
  where $J_2(x)$ is the 2nd-order Bessel function, $R = \chi\theta$ is the comoving projected separation, and $C_{\Sigma g}(k) = C_{\Sigma g}^{1h}(k) + C_{\Sigma g}^{2h}(k)$.[^raw]
- 1-halo and 2-halo LRG-mass cross-power spectra under Limber's approximation:
  $$C_{\Sigma g}^{1h}(k) \equiv \int \mathrm{d}\chi\, f_{\rm LRG}(\chi) \int \mathrm{d}M\, \frac{\mathrm{d}n}{\mathrm{d}M} N_{\rm HOD}^{\rm LRG}(M; z) \left[M \tilde{u}_{\rm NFW}(k; M, z)\tilde{p}_{\rm off}(k; M) + m_{\rm sh, LRG}\right]$$
  $$C_{\Sigma g}^{2h}(k) \equiv \int \mathrm{d}\chi\, f_{\rm LRG}(\chi) \left[\int \mathrm{d}M\, \frac{\mathrm{d}n}{\mathrm{d}M} b(M; z) N_{\rm HOD}^{\rm LRG}(M; z)\right] \bar{\rho}_{\rm m0} P_m^L(k; z)$$
  where $\tilde{u}_{\rm NFW}$ is the Fourier-transformed NFW profile, $m_{\rm sh, LRG}$ is the satellite subhalo point-mass term, $\bar{\rho}_{\rm m0}$ is the mean matter density today, and $P_m^L(k; z)$ is the linear matter power spectrum.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $p_{\rm off}(r)$ | Radial offset distribution of LRGs within host halos | $\mathrm{Mpc}^{-3}\,h^3$ ($4\pi\int_0^{r_{\rm vir}} r^2 p_{\rm off}(r)\,\mathrm{d}r = 1$) |
| $R_{\rm off}$ | Characteristic Gaussian off-centering radius | $\mathrm{kpc}/h$ or $\mathrm{Mpc}/h$ |
| $q_{\rm cen}$ | Fraction of central LRGs in the sample | dimensionless ($0 \le q_{\rm cen} \le 1$) |
| $P_{s,{\rm LRG}}(k,\mu)$ | Redshift-space LRG power spectrum | $(\mathrm{Mpc}/h)^3$ |
| $\mu$ | Cosine of angle between $\mathbf{k}$ and line of sight ($k_\parallel/k$) | dimensionless |
| $\Delta\Sigma(R)$ | Projected excess surface mass density around LRGs | $M_\odot\,h\,\mathrm{Mpc}^{-2}$ (comoving) |
| $R$ | Comoving projected separation ($R = \chi\theta$) | $\mathrm{Mpc}/h$ |
| $m_{\rm sh, LRG}$ | Typical subhalo mass hosting a satellite LRG | $M_\odot/h$ |
| $N_{\rm HOD}(M)$ | Halo occupation distribution for LRGs ($N_{\rm HOD} \le 1$) | dimensionless |
| $\bar{\rho}_{\rm m0}$ | Mean cosmic matter density today | $M_\odot\,h^2\,\mathrm{Mpc}^{-3}$ |
| $\alpha, \beta$ | Inner and outer slopes of generalized NFW profile | dimensionless ($\alpha=1, \beta=3$ for NFW) |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR7 spectroscopic LRG catalog and photometric galaxy catalog used for power spectrum, weak lensing, and projected cross-correlation measurements.[^raw]
- [WMAP](../entities/wmap.md) — fiducial $\Lambda$CDM cosmological parameters ($\Omega_{\rm b}h^2 = 0.0226$, $\Omega_{\rm cdm}h^2 = 0.1109$, $\Omega_\Lambda = 0.734$, $\tau = 0.088$, $n_s = 0.963$, $\sigma_8 = 0.817$).[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — primary DR7 LRG and photometric galaxy datasets
- [WMAP](../entities/wmap.md) — fiducial $\Lambda$CDM cosmology
- [BOSS / eBOSS](../entities/boss.md) — upcoming/contemporary spectroscopic survey for HSC lensing synergy
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — upcoming imaging survey for BOSS and PFS synergies (SuMIRe)
- [Euclid Mission](../entities/euclid.md) — upcoming space-based survey
- [WFIRST](../entities/wfirst.md) — upcoming space-based survey
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — upcoming imaging survey for spectroscopic synergy
- [Dark Energy Task Force (DETF)](../entities/detf.md) — cited in cosmological motivation
- [WiggleZ](../entities/wigglez.md) — spectroscopic survey mentioned in introduction
- **VIPERS** (`entities/vipers`, candidate) — spectroscopic survey mentioned in introduction
- **FMOS** (`entities/fmos`, candidate) — spectroscopic survey mentioned in introduction
- **HETDEX** (`entities/hetdex`, candidate) — spectroscopic survey mentioned in introduction
- **BigBOSS** (`entities/bigboss`, candidate) — spectroscopic survey mentioned in introduction
- [Subaru Prime Focus Spectrograph (PFS)](../entities/pfs.md) — spectroscopic survey in the SuMIRe project

## Concepts Covered
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Finger-of-God (FoG) contamination from internal motion of off-centered LRGs
- [Miscentering](../concepts/miscentering.md) — LRG radial offset distribution $p_{\rm off}(r)$, scale $R_{\rm off}$, and central fraction $q_{\rm cen}$
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — stacked excess surface mass density $\Delta\Sigma(R)$ and small-scale dilution
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — cross-correlation of LRGs with background galaxy shapes
- [Halo Model](../concepts/halo-model.md) — 1-halo and 2-halo formalism for lensing and clustering with off-centering
- [NFW Profile](../concepts/nfw-profile.md) — halo mass and satellite galaxy radial profiles, including generalized NFW tests
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — $N_{\rm HOD}(M)$ relating LRGs to host halos
- [Halo Mass Function](../concepts/halo-mass-function.md) — $\mathrm{d}n/\mathrm{d}M$ in halo model integrals
- [Galaxy Bias](../concepts/galaxy-bias.md) — linear halo bias $b(M)$ in the power spectrum and 2-halo lensing term
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — geometrical distance probe discussed in introduction
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — photo-$z$ selection and amplitude dilution in LRG-photometric galaxy cross-correlations
- [Dark Energy](../concepts/dark-energy.md) — dark energy and gravity constraints motivating survey combinations

## Limitations & Caveats
- Models off-centered LRGs with a simplified Gaussian radial profile $p_{\rm off}(r) \propto \exp[-r^2/(2R_{\rm off}^2)]$, though the characteristic offset width is more important than the exact profile shape.[^raw]
- Uses linear halo bias $b(M)$ in the redshift-space power spectrum model, relying on fractional differences between halo-center proxies where bias and matter power spectrum factors cancel.[^raw]
- Approximates the satellite LRG subhalo lensing contribution as a single point mass $m_{\rm sh, LRG}/(\pi R^2)$.[^raw]
- Photometric redshift errors dilute the amplitude of LRG-photometric galaxy cross-correlations, requiring off-centering inference from the correlation shape rather than amplitude.[^raw]
- Single-LRG systems lack multiple center proxies, leaving a degeneracy between off-centering parameters and the halo profile when relaxing the NFW assumption (widening $R_{\rm off}$ uncertainty from $\pm 0.03$ to $\pm 0.15~{\rm Mpc}/h$).[^raw]
- LRG-galaxy weak lensing has lower signal-to-noise than the LRG-photometric galaxy cross-correlation, resulting in broader uncertainties on $q_{\rm cen}$ and $R_{\rm off}$.[^raw]

## Key Figures
- `f2.eps`, `f3a.eps`, `f3b.eps`, `f4a.eps`, `f4b.eps`, `f5.eps`, `f6.eps`, `f7.eps`, `f8.eps`, `f9a.eps`, `f9b.eps`, `f10a.eps`, `f10b.eps`, `f10c.eps`, `f11.eps` — main-text figures from the raw source (captions not included in the provided text excerpt).[^raw]

[^raw]: Chiaki Hikage (2013). "Where are the Luminous Red Galaxies (LRGs)? Using correlation measurements and lensing to relate LRGs to dark matter halos." 2013MNRAS.435.2345H.
