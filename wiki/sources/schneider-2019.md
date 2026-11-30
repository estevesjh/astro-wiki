---
type: Source
title: "Quantifying baryon effects on the matter power spectrum and the weak lensing shear correlation"
description: "Updates the baryonic correction (BC) model to displace N-body simulation particles using X-ray-calibrated gas, stellar, and collisionless matter profiles, predicting 10–25% baryonic suppression in the matter power spectrum and weak-lensing shear observables."
tags: ["weak-lensing", "baryonic-effects", "halo-model", "author-selection"]
author_selection: true
aliases: ["2019JCAP...03..020S", "1810.08629"]
bibcode: "2019JCAP...03..020S"
arxiv: "1810.08629"
doi: "10.48550/arXiv.1810.08629"
year: 2019
first_author: "Schneider, Aurel"
journal: "JCAP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:17:22Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019JCAP...03..020S"
sources:
  - id: "raw"
    resource: "../../raw/2019JCAP...03..020S"
    title: "Quantifying baryon effects on the matter power spectrum and the weak lensing shear correlation"
    author: "human:schneider"
    last_modified: "2019-01-01T00:00:00Z"
---

# Schneider (2019): Quantifying baryon effects on the matter power spectrum and the weak lensing shear correlation

## Summary
Upcoming galaxy and weak lensing surveys such as DES, LSST, and Euclid require theoretical matter clustering predictions accurate to better than a few percent, yet active galactic nuclei (AGN) feedback ejects gas from galaxy groups and clusters and alters the matter power spectrum at cosmological scales.[^raw] Because full hydrodynamical simulations rely on sub-grid AGN feedback recipes that yield mutually inconsistent clustering predictions, this paper presents an updated version of the baryonic correction (BC) model originally introduced by Schneider & Teyssier (2015, ST15).[^raw] The BC model displaces particles in gravity-only $N$-body simulation outputs radially so that dark-matter-only halo profiles are transformed into realistic dark-matter-baryon profiles composed of gas, central galaxy stars, collisionless matter (dark matter plus satellites and intra-cluster stars), and a 2-halo term.[^raw]

Compared to ST15, the updated model adopts a new empirical parametrisation for the gas density profile featuring a central core, a mass-dependent power-law slope $\beta(M_{200})$, and a steep outer truncation at the gas ejection radius $r_{\rm ej} = \theta_{\rm ej} r_{200}$.[^raw] Once calibrated against the gas fraction of a given hydrodynamical simulation, the BC model reproduces the simulation's baryonic power suppression to within a few percent, and its gas profile matches stacked X-ray density profiles of galaxy groups and clusters.[^raw] Using X-ray gas fractions across a conservative $0\text{--}40\%$ hydrostatic mass bias range, the paper predicts the resulting baryonic suppression for the 3D matter power spectrum, the weak-lensing angular shear power spectrum $C(\ell)$, and the real-space cosmic shear correlations $\xi_+(\theta)$ and $\xi_-(\theta)$.[^raw]

## Key Claims & Measurements
- **Gas ejection radius constraint:** X-ray observations of stacked galaxy groups and clusters constrain the maximum gas ejection radius parameter to $\theta_{\rm ej} = 2\text{--}8$ (with benchmark values $\theta_{\rm ej} = 2,\,4,\,8$ representing minimum, best-guess, and maximum ejection).[^raw]
- **Matter power spectrum suppression:** At $z = 0$, baryons produce a $>1\%$ effect on the matter power spectrum above $k = 0.2\text{--}1.0\,h\,\mathrm{Mpc}^{-1}$, reaching a maximum suppression of $15\text{--}25\%$ around $k \sim 10\,h\,\mathrm{Mpc}^{-1}$; the suppression weakens at higher redshifts, dropping below $20\%$ at $z \gtrsim 1$.[^raw]
- **Weak-lensing angular shear power spectrum $C(\ell)$:** Using a Stage-II/IV-like galaxy redshift distribution ($z_0 = 0.24$), the BC model predicts a $10\text{--}20\%$ suppression beyond $\ell \sim 200\text{--}1000$ (with benchmark models A, B, and C spanning a maximum suppression of $15\text{--}25\%$ and a $>1\%$ effect above $\ell \sim 100\text{--}600$).[^raw]
- **Cosmic shear correlations $\xi_\pm(\theta)$:** Baryonic suppression affects $\xi_+$ and $\xi_-$ at the $10\text{--}25\%$ level below $5$ and $50$ arcminutes, respectively; specifically, $\xi_+$ suppression stays below $5\text{--}15\%$ at $0.8 \lesssim \theta \lesssim 5$ arcminutes, while $\xi_-$ suppression appears below $\theta \sim 50$ arcminutes and reaches $15\text{--}25\%$ around $\theta \sim 2$ arcminutes.[^raw]
- **Comparison to CFHTLenS:** At small angular scales, the maximum allowed baryonic suppression is comparable in amplitude to the observational error bars of CFHTLenS.[^raw]
- **Dominant systematic uncertainty:** The poorly known hydrostatic mass bias of X-ray cluster mass estimates (varied conservatively between $0\%$ and $40\%$) dominates the uncertainty in the predicted baryonic suppression.[^raw]

## Key Equations & Formalism
- **Dark-matter-baryon profile and radial particle displacement:**
  $$\rho_{\rm dmb}(r) = \rho_{\rm gas}(r) + \rho_{\rm cga}(r) + \rho_{\rm clm}(r) + \rho_{\rm 2h}(r), \qquad d(r_{\rm dmo}|M, c) \equiv r_{\rm dmb}(M) - r_{\rm dmo}(M)$$
  where $M_{\rm dmo}(r)$ and $M_{\rm dmb}(r)$ are inverted to obtain the radial shell displacement $d$ applied to $N$-body particles around each halo of mass $M$ and concentration $c$.[^raw]
- **Gas density profile and mass-dependent slope:**
  $$\rho_{\rm gas}(r) = \frac{\rho_{\rm gas,0}}{(1+u)^\beta (1+v^2)^{(7-\beta)/2}}, \qquad \beta(M_{200}) = 3 - \left(\frac{M_c}{M_{200}}\right)^\mu$$
  where $u \equiv r/r_{\rm co}$ with $r_{\rm co} = \theta_{\rm co} r_{200}$ ($\theta_{\rm co} = 0.1$ fixed), $v \equiv r/r_{\rm ej}$ with $r_{\rm ej} = \theta_{\rm ej} r_{200}$, and $M_c, \mu$ are free parameters governing how the gas slope flattens toward galaxy-group masses.[^raw]
- **Central galaxy and total stellar fractions:**
  $$\rho_{\rm cga}(r) = \frac{f_{\rm cga} M_{\rm tot}}{4\pi^{3/2} R_h} \frac{1}{r^2} \exp\left[-\left(\frac{r}{2R_h}\right)^2\right], \qquad f_{\rm star/cga}(M_{200}) = A \left(\frac{M_1}{M_{200}}\right)^{\eta_{\rm star/cga}}$$
  where $R_h = 0.015\,r_{200}$, $A = 0.09$, $M_1 = 2.5 \times 10^{11}\,M_\odot/h$, and $\eta_{\rm star} < \eta_{\rm cga}$.[^raw]
- **Adiabatic relaxation of collisionless matter:**
  $$\frac{r_f}{r_i} - 1 = a \left[ \left(\frac{M_i}{M_f}\right)^n - 1 \right]$$
  where $M_i = M_{\rm nfw}(r_i)$, $M_f = f_{\rm clm} M_{\rm nfw}(r_i) + M_{\rm cga}(r_f) + M_{\rm gas}(r_f)$, and default parameters are $a = 0.3$, $n = 2$.[^raw]
- **Limber weak-lensing shear power spectrum and correlation functions:**
  $$C(\ell) = \int_0^{\chi_H} g^2(\chi) P\!\left(\frac{\ell}{\chi}, z(\chi)\right) d\chi, \qquad \xi_{+/ -}(\theta) = \frac{1}{2\pi} \int_0^\infty d\ell\,\ell\, J_{0/4}(\ell\theta)\, C(\ell)$$
  where $\chi$ is comoving distance, $g(\chi)$ is the lensing weight, and $J_0, J_4$ are Bessel functions of the first kind.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $r_{200}$ | Halo virial radius enclosing $200\rho_{\rm crit}$ | $\mathrm{Mpc}/h$ |
| $M_{200}$ | Halo virial mass within $r_{200}$ | $M_\odot/h$ |
| $\theta_{\rm ej}$ | Maximum gas ejection radius in units of $r_{200}$ | dimensionless ($r_{\rm ej}/r_{200}$) |
| $\theta_{\rm co}$ | Gas core radius in units of $r_{200}$ | dimensionless ($r_{\rm co}/r_{200}$, fixed $0.1$) |
| $\beta$ | Power-law slope of the halo gas profile | dimensionless ($\beta \le 3$) |
| $M_c$ | Characteristic halo mass where $\beta$ becomes shallower than $3$ | $M_\odot/h$ |
| $\mu$ | Power-law index governing mass dependence of $\beta(M_{200})$ | dimensionless |
| $\eta_{\rm star}$ | Power-law slope of the total halo stellar mass fraction | dimensionless |
| $\eta_{\rm cga}$ | Power-law slope of the central galaxy stellar mass fraction | dimensionless |
| $R_h$ | Central galaxy stellar half-light radius | $\mathrm{Mpc}/h$ ($0.015\,r_{200}$) |
| $\varepsilon$ | NFW outer truncation radius in units of $r_{200}$ | dimensionless ($r_t/r_{200}$, fixed $4$) |
| $C(\ell)$ | Weak-lensing angular shear power spectrum | dimensionless |
| $\xi_+(\theta), \xi_-(\theta)$ | Real-space cosmic shear two-point correlation functions | dimensionless |

## Data, Mocks & Tools Used
- [XMM-Newton](../entities/xmm-newton.md) — X-ray surface brightness/density profiles of galaxy groups and clusters used to motivate $\theta_{\rm co} = 0.1$ and constrain $\theta_{\rm ej}$ and $\beta(M_{200})$.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray cluster observations used alongside XMM-Newton for gas profile and gas fraction constraints.[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — Measured cosmic shear correlations $\xi_\pm(\theta)$ and redshift distribution compared against BC model predictions.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Reference cosmological parameters used for theoretical weak-lensing shear correlation predictions.[^raw]
- [OWLS](../entities/owls.md) — Hydrodynamical simulation suite used to benchmark BC model power spectrum reproduction.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Upcoming/current Stage-III weak-lensing survey motivated in the introduction.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Stage-IV survey where baryonic effects will be a dominant systematic.
- [Euclid](../entities/euclid.md) — Stage-IV space-based weak-lensing survey.
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory providing stacked group/cluster gas profiles.
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray observatory providing cluster gas fraction and profile measurements.
- [Planck Collaboration / CMB](../entities/planck.md) — CMB cosmology baseline and tSZ/kSZ cross-correlation prospect.
- [CFHTLenS](../entities/cfhtlens.md) — Weak-lensing survey providing $\xi_\pm(\theta)$ measurements.
- [KiDS](../entities/kids.md) — Stage-II/III weak-lensing survey referenced for $n_s(z)$ and baryon systematics.
- [HSC survey](../entities/hsc.md) — Weak-lensing survey referenced regarding small-scale baryon effects.
- [OWLS](../entities/owls.md) — Hydrodynamical simulation suite compared against the BC model.
- [Horizon-AGN](../entities/horizon-agn.md) — Hydrodynamical simulation referenced in the acknowledgements.

## Concepts Covered
- [Halo Model](../concepts/halo-model.md) — Baseline 1-halo (truncated NFW) plus 2-halo decomposition modified by the BC model.
- [S_8 / sigma_8 Tension](../concepts/s8-tension.md) — Context for the clustering offset between CFHTLenS shear correlations and Planck cosmology.
- **Baryonic Correction (BC) Model** (`concepts/baryonic-correction-model`, candidate) — Particle-displacement framework on $N$-body outputs using calibrated gas, stellar, and relaxed dark matter profiles.
- **Baryonic Effects on Matter Power Spectrum** (`concepts/baryonic-suppression`, candidate) — Suppression of $P(k)$ at $k \gtrsim 0.2\,h\,\mathrm{Mpc}^{-1}$ driven by AGN gas ejection.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak-lensing angular power spectrum $C(\ell)$ and real-space correlation functions $\xi_\pm(\theta)$.
- **Adiabatic Relaxation** (`concepts/adiabatic-relaxation`, candidate) — Contraction and expansion of collisionless dark matter and satellite shells in response to central stars and ejected gas.
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Dominant $0\text{--}40\%$ systematic uncertainty in X-ray cluster mass and gas fraction calibration.

## Limitations & Caveats
- X-ray gas fraction observations suffer from a poorly constrained hydrostatic mass bias (conservatively varied between $0\%$ and $40\%$), which prevents tighter predictions for the baryonic suppression amplitude.[^raw]
- The core radius parameter ($\theta_{\rm co} = 0.1$), NFW truncation ($\varepsilon = 4$), central galaxy half-light radius ($R_h = 0.015\,r_{200}$), and adiabatic relaxation parameters ($a = 0.3, n = 2$) are fixed in the fiducial analysis, though systematics are explored in the appendices.[^raw]
- Exact shear suppression amplitudes depend on the specific survey galaxy redshift distribution $n_s(z)$.[^raw]

## Key Figures
- `Cofl.pdf` — Relative effect of baryons on the weak-lensing angular shear power spectrum $C(\ell)$ for benchmark models A, B, and C across minimum ($\theta_{\rm ej}=2$), best-guess ($\theta_{\rm ej}=4$), and maximum ($\theta_{\rm ej}=8$) gas ejection radii.[^raw]
- `BFig1.pdf`, `BFig2.pdf`, `BFig3.pdf` — Additional figures present in the raw directory (captions not included in the provided excerpt).[^raw]
- `Mcmu_thej2_mb1p0.pdf`, `Mcmu_thej2_mb1p2.pdf`, `Mcmu_thej2_mb1p4.pdf`, `Mcmu_thej4_mb1p0.pdf`, `Mcmu_thej4_mb1p2.pdf`, `Mcmu_thej4_mb1p4.pdf`, `Mcmu_thej8_mb1p0.pdf`, `Mcmu_thej8_mb1p2.pdf`, `Mcmu_thej8_mb1p4.pdf` — Parameter-space figures in the $(M_c, \mu)$ plane across $\theta_{\rm ej} \in \{2, 4, 8\}$ and hydrostatic mass bias levels (captions not included in the provided excerpt).[^raw]
- `PS_varMc.pdf`, `PS_varetacga.pdf` — Matter power spectrum ratio figures varying $M_c$ and $\eta_{\rm cga}$ (captions not included in the provided excerpt).[^raw]

[^raw]: Schneider, Aurel (2019). "Quantifying baryon effects on the matter power spectrum and the weak lensing shear correlation." 2019JCAP...03..020S.
