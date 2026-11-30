---
type: Source
title: "Ellipticity of dark matter haloes with galaxy-galaxy weak lensing"
description: "An attempt to detect the projected ellipticity of dark matter haloes using galaxy-galaxy weak lensing in SDSS data after removing systematic shear, intrinsic alignments, and anisotropic magnification bias."
tags: ["weak-lensing", "dark-matter-haloes", "galaxy-galaxy-lensing"]
aliases: ["2006MNRAS.370.1008M", "astro-ph/0507108"]
bibcode: "2006MNRAS.370.1008M"
arxiv: "astro-ph/0507108"
doi: ""
year: 2006
first_author: "Rachel Mandelbaum"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:58:09Z }
resource: "https://ui.adsabs.harvard.edu/abs/2006MNRAS.370.1008M"
sources:
  - id: "raw"
    resource: "../../raw/2006MNRAS.370.1008M"
    title: "Ellipticity of dark matter haloes with galaxy-galaxy weak lensing"
    author: "human:mandelbaum"
    last_modified: "2006-01-01T00:00:00Z"
---

# Rachel Mandelbaum (2006): Ellipticity of dark matter haloes with galaxy-galaxy weak lensing

## Summary

This paper searches for the projected ellipticity of dark matter haloes around galaxies using galaxy-galaxy weak gravitational lensing in the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md). Using $2\,020\,256$ lens galaxies brighter than $r=19$ with photometric redshifts and $31\,697\,869$ source galaxies, the authors model the differential surface mass density $\Delta\Sigma(r)$ as an isotropic component modulated by a $\cos(2\Delta\theta)$ azimuthal term proportional to the lens light ellipticity $e_g$ and the halo-to-light ellipticity ratio $f_h = e_h/e_g$.[^raw]

A central contribution of the work is identifying and removing three major signal contaminants that otherwise produce spurious detections: PSF-induced systematic shear aligning lens and source ellipticities, intrinsic alignments from physically-associated lens-source pairs, and anisotropic magnification bias. To cancel systematic shear, the authors measure $f - f_{45}$, where $f_{45}$ is the anisotropy measured when both lens and source ellipticities are rotated by $\pi/4$. They also derive theoretical predictions for $f/f_h$ and $f_{45}/f_h$ across power-law, Truncated Isothermal Sphere (TIS), and [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) haloes, demonstrating that realistic NFW and TIS profiles yield much smaller shear anisotropy beyond the scale radius $r_s$ than a singular isothermal sphere (SIS).[^raw]

Splitting lenses into red (elliptical) and blue (spiral) subsamples across luminosity bins (L3–L6) and transverse separations of $20$–$300\,h^{-1}\,\mathrm{kpc}$, the authors find no definitive overall detection of halo-light alignment. For spirals, the data suggest a $1$–$2\sigma$ anti-alignment when averaged over luminosity, while for ellipticals there is a suggestive progression with luminosity up to a $\sim 2\sigma$ positive alignment in the brightest lens bin (L6).[^raw]

## Key Claims & Measurements

- **Sample sizes and cosmology:** The analysis uses $2\,020\,256$ SDSS lens galaxies ($r < 19$) with photometric redshifts ($\sigma(z) \sim 0.04$) and $31\,697\,869$ source galaxies, assuming a flat $\Lambda$CDM cosmology ($\Omega_m = 0.3$, $\Omega_\Lambda = 0.7$) with comoving transverse separations in $h^{-1}\,\mathrm{kpc}$.[^raw]
- **Power-law + Gaussian-error constraints ($20$–$300\,h^{-1}\,\mathrm{kpc}$, luminosity-averaged):** Assuming Gaussian errors and a power-law profile yields $f_h = e_h/e_g = 0.1 \pm 0.06$ for red (elliptical) galaxies and $f_h = -0.8 \pm 0.4$ for blue (spiral) galaxies.[^raw]
- **NFW + non-Gaussian-error constraints:** Incorporating non-Gaussian error distributions and the NFW density profile yields $f_h = 0.60 \pm 0.38$ for ellipticals and $f_h = -1.4^{+1.7}_{-2.0}$ for spirals.[^raw]
- **Comparison with Hoekstra et al. (2004):** Averaging over luminosities L4–L6 and colour with non-Gaussian errors gives $f_h = 0.02 \pm 0.21$ (SIS), $f_h = 0.73 \pm 0.39$ (NFW), and $f_h = 0.86 \pm 0.43$ (TIS). Comparing the SIS value directly against Hoekstra et al. (2004) ($f_h = 0.77^{+0.18}_{-0.21}$, which assumed SIS anisotropy scaling) yields a $2.5\sigma$ discrepancy, whereas the NFW and TIS results are statistically consistent with the earlier measurement.[^raw]
- **Luminosity and large-scale trends:** Elliptical galaxies show a hint of $f_h$ increasing with luminosity up to a $\sim 2\sigma$ positive alignment in the brightest bin (L6, $-21 > M_r > -23$), potentially reflecting BCG alignment with host cluster major axes; constraints on light–LSS ellipticity correlations on $0.8$–$2\,h^{-1}\,\mathrm{Mpc}$ scales are also placed for ellipticals.[^raw]

## Key Equations & Formalism

- **Comoving critical surface density:**
  $$\Sigma_c = \frac{c^2}{4\pi G} \frac{D_s}{D_{ls}D_l(1+z_l)^2}$$
  where $D_l$, $D_s$, and $D_{ls}$ are the angular diameter distances to the lens, to the source, and between lens and source, and $z_l$ is the lens redshift.[^raw]
- **Weighted differential surface density estimator:**
  $$\Delta\Sigma = \frac{\sum_i w_i (e_t \Sigma_c)_i}{2\mathcal{R}\sum_i w_i}, \qquad w_i = \frac{\Sigma_{c,i}^{-2}}{\sigma_{e_t,i}^2+\sigma_{SN}^2}$$
  where $e_t$ is the tangential source ellipticity, $\mathcal{R}$ is the shear responsivity, $\sigma_{e_t,i}$ is measurement noise, and $\sigma_{SN}$ is shape noise (followed by random-catalog subtraction and boost-factor $B(r)$ multiplication).[^raw]
- **Azimuthal halo ellipticity model:**
  $$\Delta\Sigma_{\mathrm{model}}(r) = \Delta\Sigma_{\mathrm{iso}}(r)\left[ 1 + 2\,f\,e_g\,\cos{(2\Delta\theta)}\right]$$
  where $\Delta\Sigma_{\mathrm{iso}}(r)$ is the isotropic profile, $e_g$ is the observed lens light ellipticity, $\Delta\theta$ is the angle from the lens major axis, and $f$ is the lensing signal anisotropy parameter.[^raw]
- **Joint least-squares estimator for $f\Delta\Sigma_{\mathrm{iso}}(r)$:**
  $$f\Delta\Sigma_{\mathrm{iso}}(r) = \frac{\sum_i w_i \Delta\Sigma_i e_{g,i} \cos{(2\Delta\theta_i)}}{2\sum_i w_i e_{g,i}^2\cos^2{(2\Delta\theta_i)}}$$
  with an analogous estimator $f_{45}\Delta\Sigma_{\mathrm{iso}}(r)$ obtained by replacing $\Delta\Sigma_i \to \Delta\Sigma_{i,45}$ and $\Delta\theta_i \to \Delta\theta_i + \pi/4$.[^raw]
- **General power-law profile prediction ($\rho \propto r^{-(1+\alpha)}$) for systematic-corrected anisotropy:**
  $$f - f_{45} = \frac{(\alpha-2)(\alpha-4)}{\alpha^2-2\alpha+4}f = \frac{f_h}{4}\left[\frac{(\alpha-2)^2}{\alpha}\right]$$
  which reduces to $f = 0.25\,f_h$ and $f_{45} = 0$ in the SIS limit ($\alpha = 1$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta\Sigma(r)$ | Differential surface mass density, $\overline{\Sigma}(<r)-\Sigma(r)$ | $h\,M_\odot\,\mathrm{pc}^{-2}$ (comoving) |
| $\Delta\Sigma_{\mathrm{iso}}(r)$ | Isotropic component of the differential surface mass density | $h\,M_\odot\,\mathrm{pc}^{-2}$ (comoving) |
| $\Delta\Sigma_{45}(r)$ | Lensing signal with source ellipticities rotated by $\pi/4$ | $h\,M_\odot\,\mathrm{pc}^{-2}$ (comoving) |
| $\Sigma_c$ | Comoving critical surface mass density | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $\gamma_t, \gamma_{45}$ | Tangential and $45^\circ$-rotated gravitational shear | dimensionless |
| $e_g, e_h$ | Projected ellipticity of lens light and dark matter halo, $(a^2-b^2)/(a^2+b^2)$ | dimensionless |
| $f_h$ | Ratio of halo ellipticity to lens light ellipticity, $e_h/e_g$ | dimensionless |
| $f, f_{45}$ | Lensing anisotropy amplitude and its $\pi/4$-rotated counterpart | dimensionless |
| $\Delta\theta$ | Position angle of a source galaxy relative to the lens major axis | radians |
| $\mathcal{R}$ | Shear responsivity factor | dimensionless |
| $w_i$ | Inverse-variance weight for lens-source pair $i$ | $(h\,M_\odot\,\mathrm{pc}^{-2})^{-2}$ |
| $B(r)$ | Boost factor correcting dilution by physically-associated pairs | dimensionless |
| $r_s$ | Scale radius of the TIS or NFW density profile | $h^{-1}\,\mathrm{kpc}$ (comoving) |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — imaging and photometric redshift catalog providing $2\,020\,256$ lens galaxies ($r<19$) and $31\,697\,869$ source galaxies.[^raw]
- **gravlens** (`entities/gravlens`, candidate) — numerical lensing code used to compute convergence $\kappa$ and shear components ($\gamma_t, \gamma_{45}$) for elliptical TIS and NFW halo profiles.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — primary galaxy-galaxy weak lensing dataset ($2\,020\,256$ lenses, $31\,697\,869$ sources).[^raw]
- **Red-Sequence Cluster Survey (RCS)** (`entities/rcs`, candidate) — survey used in the prior Hoekstra et al. (2004) halo ellipticity study compared against SDSS results.[^raw]
- **gravlens** (`entities/gravlens`, candidate) — software used to evaluate elliptical TIS and NFW shear predictions.[^raw]

## Concepts Covered

- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — primary galaxy-galaxy lensing observable $\Delta\Sigma(r)$ decomposed into isotropic and $\cos(2\Delta\theta)$ azimuthal components.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — systematic contaminant from physically-associated lens-source pairs and intrinsic ellipticity-density correlations.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — lens redshift estimates ($\sigma(z) \sim 0.04$) enabling $2\,020\,256$ lenses without spectroscopy.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF-related systematic shear that induces spurious lens-source ellipticity alignment, removed via $f - f_{45}$.[^raw]
- [Halo Model](../concepts/halo-model.md) — framework used to interpret central NFW/TIS haloes versus satellite contributions across $20\,h^{-1}\,\mathrm{kpc}$ to $2\,h^{-1}\,\mathrm{Mpc}$.[^raw]
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — realistic dark matter density profile whose predicted shear anisotropy declines beyond $r_s$.[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — brightest red lens galaxies ($-21 > M_r > -23$) whose alignment with cluster major axes may explain the suggestive positive $f_h$ in L6.[^raw]

## Limitations & Caveats

- Weak lensing only measures $f_h = e_h/e_g$ weighted by light-halo alignment; if dark matter and light ellipticities are misaligned, intrinsic halo ellipticity is diluted or undetectable.[^raw]
- For realistic NFW and TIS profiles, the predicted shear anisotropy $(f - f_{45})/f_h$ decreases strongly beyond $r_s$, reducing sensitivity at large transverse separations ($r \sim 300\,h^{-1}\,\mathrm{kpc}$) and inflating uncertainties on $f_h$.[^raw]
- First-order $\cos(2\theta)$ expansions neglect higher-order terms that can reach $\sim 18\%$ at $e = 0.3$ for TIS profiles, though statistical errors in this dataset exceed that level.[^raw]
- Anisotropic magnification bias and residual intrinsic ellipticity-density alignments remain subtle systematics requiring higher-$S/N$ datasets and cleaner background selection to fully characterize.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Rachel Mandelbaum (2006). "Ellipticity of dark matter haloes with galaxy-galaxy weak lensing." 2006MNRAS.370.1008M.
