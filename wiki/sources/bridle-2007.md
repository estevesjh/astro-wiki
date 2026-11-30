---
type: Source
title: "Dark energy constraints from cosmic shear power spectra: impact of intrinsic alignments on photometric redshift requirements"
description: "Quantifies how intrinsic galaxy alignments (II and GI) bias dark energy constraints and tighten tomographic binning and photometric redshift requirements for future cosmic shear surveys."
tags: ["cosmology", "cosmic-shear", "intrinsic-alignments", "photometric-redshifts"]
aliases: ["2007NJPh....9..444B", "0705.0166"]
bibcode: "2007NJPh....9..444B"
arxiv: "0705.0166"
doi: "10.48550/arXiv.0705.0166"
year: 2007
first_author: "Bridle, Sarah"
journal: "NJPh"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:58:38Z }
resource: "https://ui.adsabs.harvard.edu/abs/2007NJPh....9..444B"
sources:
  - id: "raw"
    resource: "../../raw/2007NJPh....9..444B"
    title: "Dark energy constraints from cosmic shear power spectra: impact of intrinsic alignments on photometric redshift requirements"
    author: "human:bridle"
    last_modified: "2007-01-01T00:00:00Z"
---

# Bridle (2007): Dark energy constraints from cosmic shear power spectra: impact of intrinsic alignments on photometric redshift requirements

## Summary

This paper investigates how intrinsic galaxy alignments—both intrinsic-intrinsic (II) correlations between physically close galaxies and gravitational-intrinsic (GI) cross-correlations between foreground galaxy shapes and the density field lensing background galaxies—affect cosmological parameter estimation from tomographic [Cosmic Shear](../concepts/cosmic-shear.md) power spectra.[^raw] Using a "non-linear linear alignment" model (substituting the non-linear matter power spectrum into the linear alignment formalism) normalized to SuperCOSMOS and compared against [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) and COMBO-17 measurements, the authors jointly fit cosmological and flexible intrinsic alignment parameters in a Fisher matrix framework.[^raw]

The authors demonstrate that ignoring [Intrinsic Alignments](../concepts/intrinsic-alignments.md) biases the inferred [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) by $\sim 50\%$, while marginalizing over a realistic, flexible intrinsic alignment model degrades the dark energy figure of merit (FoM) by roughly $50\%$ relative to the lensing-only case.[^raw] Crucially, accounting for II and GI terms overturns earlier conclusions that lensing requires only modest [Photometric Redshifts](../concepts/photometric-redshifts.md): extracting $80\%$ of the available dark energy information requires at least twice as many tomographic redshift bins and photometric redshift scatter requirements that are a factor of $\sim 3$ tighter than for gravitational lensing alone.[^raw]

## Key Claims & Measurements

- **Dark energy bias if ignored:** Neglecting II and GI intrinsic alignment correlations biases the [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) by $\sim 50\%$.[^raw]
- **FoM degradation under flexible IA modeling:** Marginalizing over a baseline intrinsic alignment model with realistic scale and redshift freedom (7 parameters each for II and GI, including 5 scale parameters) degrades dark energy constraints by $\sim 50\%$ compared to the lensing-only (GG) case.[^raw]
- **Tomographic binning requirement:** When II and GI correlations are included, at least $2\times$ (two to three times) as many tomographic redshift bins are needed to capture $80\%$ of the available cosmological information compared to GG alone.[^raw]
- **Photometric redshift scatter requirement:** Including intrinsic alignments tightens the required [Photometric Redshifts](../concepts/photometric-redshifts.md) scatter $\delta_z$ by a factor of $\sim 3$ to retain the same fraction of the available dark energy FoM, with roughly equal contributions from the II and GI terms.[^raw]
- **Insensitivity to catastrophic outliers:** Provided the catastrophic outlier fraction $f_{\rm cat}$ is accurately known, the relative degradation in the dark energy FoM is largely insensitive to $f_{\rm cat}$.[^raw]
- **Intrinsic alignment priors:** Priors tighter than $10\%$ on the intrinsic alignment perturbation parameters ($\Delta B_{ij} < 0.1$) are required to improve cosmological constraints beyond the self-calibration regime.[^raw]
- **Photo-$z$ uncertainty priors:** In a 30-bin photometric redshift prior test ($0 < z < 3$), the absolute FoM requires tighter priors on redshift bias $\Delta z_{\rm bias}$ and scatter $\Delta \delta_z$ when IA are included; for very poor prior knowledge ($\Delta z_{\rm bias} = \Delta \delta_z > 0.03$, corresponding to fewer than $N^{\mu}_{\rm spec} \sim 10$ spectroscopic redshifts per bin), IA self-calibration yields a higher FoM than GG alone, though substantial FoM is already lost in that regime.[^raw]
- **Fiducial IA normalization:** Matching the linear alignment model to SuperCOSMOS yields $C_1 = 5 \times 10^{-14}\,(h^2 M_\odot / {\rm Mpc}^{-3})^{-2}$, and substituting the non-linear matter power spectrum improves agreement with the HRH* model fit ($A = 1.8$, $\gamma_{gg} = 1.8$, $B = 1\,h^{-1}\,{\rm Mpc}$, $r_0 = 5.25\,h^{-1}\,{\rm Mpc}$, ${\cal R} \sim 0.87$) to SDSS L3–L6 and SDSS GI measurements ($w_{g+}$ in L4 and L6).[^raw]

## Key Equations & Formalism

- **Lensing efficiency function** for a flat universe and normalized source comoving distance distribution $n_i(\chi_s)$ ($\int n_i(\chi)\,d\chi = 1$):
  $$q_i(\chi_d) = \frac{3}{2}\Omega_m \frac{H_0^2}{c^2}(1+z_d) \int_0^\infty n_i(\chi_s)\frac{(\chi_s - \chi_d)\chi_d}{\chi_s}\,d\chi_s$$
  where $\chi_d$ and $\chi_s$ are comoving distances to the deflector (at $z_d$) and source, $\Omega_m$ is the matter density parameter, $H_0$ is the Hubble constant, and $c$ is the speed of light.[^raw]

- **Total tomographic shear E-mode power spectrum** between redshift bins $i$ and $j$:
  $$C_{\ell(ij)} = C^{GG}_{\ell(ij)} + C^{II}_{\ell(ij)} + C^{GI}_{\ell(ij)}$$
  comprising gravitational lensing (GG), intrinsic-intrinsic (II), and gravitational-intrinsic (GI) terms.[^raw]

- **Limber-approximated angular power spectra** ($k = \ell/\chi$):
  $$C^{GG}_{\ell(ij)} = \int_0^\infty \frac{q_i(\chi) q_j(\chi)}{\chi^2} P_\delta(k;\chi)\,d\chi, \quad C^{GI}_{\ell(ij)} = \int_0^\infty \frac{q_i(\chi) n_j(\chi) + n_i(\chi) q_j(\chi)}{\chi^2} P_{\delta,\tilde\gamma^I}(k;\chi)\,d\chi, \quad C^{II}_{\ell(ij)} = \int_0^\infty \frac{n_i(\chi) n_j(\chi)}{\chi^2} P_{\tilde\gamma^I}(k;\chi)\,d\chi$$
  where $P_\delta(k;\chi)$ is the non-linear matter power spectrum.[^raw]

- **Non-linear linear alignment model** for the II and GI power spectra:
  $$P^{\rm nl}_{\tilde\gamma^I}(k) = \frac{C_1^2 \bar\rho^2}{\bar D^2} P_\delta(k), \qquad P^{\rm nl}_{\delta,\tilde\gamma^I}(k) = -\frac{C_1 \bar\rho}{\bar D} P_\delta(k)$$
  where $C_1$ is the alignment normalization constant, $\bar\rho$ is the mean matter density as a function of redshift, and $\bar D(z) \equiv (1+z)D(z)$ with $D(z)$ normalized to unity at $z=0$.[^raw]

- **Projected correlation functions** relating the II and GI power spectra to $w_{++}(r_p)$ and $w_{\delta+}(r_p)$:
  $$w_{++}(r_p) = \frac{1}{2\pi}\int P_{\tilde\gamma^I}(k) J_0(k r_p)\,k\,dk, \qquad w_{\delta+}(r_p) = -\frac{1}{2\pi}\int P_{\delta,\tilde\gamma^I}(k) J_2(k r_p)\,k\,dk$$
  where $r_p$ is the transverse separation on the sky and $J_n$ are Bessel functions of the first kind.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $C_{\ell(ij)}$ | Total tomographic shear E-mode power spectrum between bins $i,j$ | dimensionless |
| $C^{GG}_{\ell(ij)}, C^{II}_{\ell(ij)}, C^{GI}_{\ell(ij)}$ | Gravitational lensing, intrinsic-intrinsic, and shear-intrinsic power spectra | dimensionless |
| $q_i(\chi_d)$ | Lensing efficiency kernel for source bin $i$ | ${\rm Mpc}^{-1}$ (or $h\,{\rm Mpc}^{-1}$) |
| $n_i(\chi)$ | Source galaxy distribution per unit comoving distance in bin $i$ | normalized $\int n_i(\chi)\,d\chi = 1$ |
| $P_\delta(k;\chi)$ | Non-linear matter power spectrum | $(h^{-1}\,{\rm Mpc})^3$ |
| $P_{\tilde\gamma^I}(k), P_{\delta,\tilde\gamma^I}(k)$ | Intrinsic-intrinsic and matter-intrinsic shear power spectra | $(h^{-1}\,{\rm Mpc})^3$ |
| $C_1$ | Linear alignment normalization constant | $5\times 10^{-14}\,(h^2 M_\odot/{\rm Mpc}^{-3})^{-2}$ |
| $\bar D(z)$ | Scaled linear growth factor, $\bar D(z) \equiv (1+z)D(z)$ | $D(0) = 1$ |
| $w_{++}(r_p), w_{g+}(r_p), w_{\delta+}(r_p)$ | Projected intrinsic-intrinsic, galaxy-shape, and mass-shape correlation functions | $h^{-1}\,{\rm Mpc}$ |
| $\delta_z$ | Photometric redshift scatter parameter, $\sigma_z = \delta_z(1+z)$ | dimensionless ($\delta_z = 0.05$ fiducial) |
| $f_{\rm cat}$ | Catastrophic photometric redshift outlier fraction | dimensionless ($f_{\rm cat} = 0$ fiducial) |
| $\Delta B_{ij}$ | Prior width on intrinsic alignment perturbation parameters | dimensionless |
| $\Delta z_{\rm bias}, \Delta \delta_z$ | Prior widths on per-bin photo-$z$ bias and scatter | dimensionless |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Used via published II ($w_{++}$ for L3–L6) and GI ($w_{g+}$ for L4 and L6) measurements to validate the fiducial non-linear linear alignment model.[^raw]
- **SuperCOSMOS** (`entities/supercosmos`, candidate) — Used via the literature normalization of the linear alignment constant $C_1$.[^raw]
- **COMBO-17** (`entities/combo-17`, candidate) — Referenced via prior HRH* model constraints on intrinsic alignments.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Source of spectroscopic galaxy-shape (GI) and shape-shape (II) correlation measurements used for model comparison.[^raw]
- **SuperCOSMOS** (`entities/supercosmos`, candidate) — Imaging survey providing the baseline $C_1$ normalization for the linear alignment model.[^raw]
- **COMBO-17** (`entities/combo-17`, candidate) — Multi-band survey with prior HRH* intrinsic alignment constraints.[^raw]

## Concepts Covered

- [Cosmic Shear](../concepts/cosmic-shear.md) — Tomographic E-mode shear power spectra $C_{\ell(ij)}$ as a probe of dark energy.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — II and GI contamination, non-linear linear alignment model, HRH* model comparison, and joint self-calibration.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Impact of scatter $\delta_z$, bias $z_{\rm bias}$, catastrophic outliers $f_{\rm cat}$, and spectroscopic calibration priors on dark energy FoM.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Parameter bias ($\sim 50\%$) and figure-of-merit degradation under intrinsic alignment marginalization.[^raw]
- [Covariance Estimation & Fisher Forecasts](../concepts/covariance-estimation.md) — Fisher matrix forecasting over tomographic shear power spectra, IA nuisance parameters, and 30 photo-$z$ prior bins.[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Dominant contributors to the observed GI signal (often selected as LRGs) that also carry small photo-$z$ errors useful for 3D lensing.[^raw]
- [PSF & Sensor Effects](../concepts/psf-and-sensor-effects.md) — Atmospheric and telescope optical distortions noted as systematic contaminants alongside B-mode diagnostics.[^raw]

## Limitations & Caveats

- The "non-linear linear alignment" model (inserting the non-linear $P_\delta(k)$ into the linear alignment formula) has no rigorous theoretical grounding on small scales, as non-linear interactions could either enhance or suppress alignments.[^raw]
- The analysis assumes a flat universe, considers only E-mode power spectra (neglecting B-mode IA and source-clustering contributions), and uses the Peacock & Dodds (1996) non-linear prescription applied to a Ma (1996) matter power spectrum without baryon wiggles.[^raw]
- Intrinsic alignment parameters are assumed independent of galaxy type (e.g., red LRGs/BCGs versus blue galaxies), and the II and GI perturbations about the fiducial model are treated as independent.[^raw]
- The Fisher matrix forecast assumes Gaussian priors on per-bin photometric redshift bias and scatter across 30 equal-number bins ($0 < z < 3$) around a fiducial $\delta_z = 0.05$, $f_{\rm cat} = 0$ model.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Bridle, Sarah (2007). "Dark energy constraints from cosmic shear power spectra: impact of intrinsic alignments on photometric redshift requirements." 2007NJPh....9..444B.
